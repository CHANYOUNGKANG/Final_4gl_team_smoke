#!/usr/bin/env python3
"""Actual JSP release on the control host. Run under the shared deployment lock."""
import copy
from contextlib import contextmanager
import http.client
import json
import os
import re
import signal
import ssl
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

REGION = "ap-northeast-2"
SLOTS = ("blue", "green")
PUBLIC_HOST = "notice.smokess.men"
PUBLIC_PORT = 443

def require(ok, message):
    if not ok:
        raise ValueError(message)

def run(argv, label, timeout=45):
    try:
        p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout)
        require(p.returncode == 0, label + " failed (private details withheld)")
        return p.stdout
    except subprocess.TimeoutExpired:
        raise ValueError(label + " timeout") from None

def aws(*args):
    return json.loads(run(["aws", "--region", REGION, "--no-cli-pager", "--output", "json", *args], "AWS " + args[1]))

def kube(*args, timeout=45):
    return json.loads(run(["kubectl", "-n", "notice", *args, "-o", "json"], "Kubernetes " + args[0], timeout))


DESCHEDULER_MARKER = Path("/opt/devops/release-backups/descheduler-pending.json")

def descheduler_kube(*args):
    return json.loads(run(["kubectl","-n","kube-system",*args,"-o","json"],
                          "Descheduler Kubernetes "+args[0],30))

def descheduler_get():
    return descheduler_kube("get","cronjob","smoke-descheduler")

def descheduler_suspend(uid, before, after):
    # Conditional JSON Patch avoids editing a replacement CronJob or unexpected state.
    patch=[{"op":"test","path":"/metadata/uid","value":uid},
           {"op":"test","path":"/spec/suspend","value":before},
           {"op":"replace","path":"/spec/suspend","value":after}]
    result=descheduler_kube("patch","cronjob","smoke-descheduler","--type=json",
                           "-p",json.dumps(patch,separators=(",",":")))
    require(result["metadata"]["uid"]==uid and result["spec"]["suspend"] is after,
            "Descheduler patch not confirmed")

def unfinished_descheduler_jobs(items, uid):
    return [j for j in items
            if any(o.get("kind")=="CronJob" and o.get("uid")==uid
                   for o in j["metadata"].get("ownerReferences",[]))
            and not any(c.get("type") in ("Complete","Failed") and c.get("status")=="True"
                        for c in j.get("status",{}).get("conditions",[]))]

def wait_descheduler_idle(uid, timeout=120):
    deadline=time.monotonic()+timeout
    quiet_since=None
    while True:
        job=descheduler_get()
        require(job["metadata"]["uid"]==uid and job["spec"].get("suspend") is True,
                "Descheduler changed concurrently")
        items=descheduler_kube("get","jobs")["items"]
        busy=bool(job.get("status",{}).get("active") or unfinished_descheduler_jobs(items,uid))
        now=time.monotonic()
        # Allow controller reconciliation and in-flight Job creation to settle.
        if busy:
            quiet_since=None
        elif quiet_since is None:
            quiet_since=now
        elif now-quiet_since>=12:
            print("DESCHEDULER IDLE VERIFIED",flush=True)
            return
        require(now<deadline,"Descheduler idle timeout")
        time.sleep(3)

@contextmanager
def descheduler_guard():
    marker=DESCHEDULER_MARKER
    root=marker.parent
    root.mkdir(mode=0o700,exist_ok=True)
    require(not root.is_symlink() and root.stat().st_uid==os.getuid()
            and root.stat().st_mode & 0o077==0,"backup dir not private")
    require(not marker.exists() and not marker.is_symlink(),
            "DESCHEDULER RECOVERY REQUIRED: inspect private marker with AWS owner")
    job=descheduler_get()
    uid=job["metadata"]["uid"]
    original=job["spec"].get("suspend")
    require(isinstance(original,bool),"Descheduler suspend state missing")
    print("DESCHEDULER ORIGINAL suspend="+str(original).lower(),flush=True)
    if original:
        wait_descheduler_idle(uid)
        yield
        print("DESCHEDULER ORIGINAL SUSPENDED STATE PRESERVED",flush=True)
        return
    # Record intent before any mutation. A hard kill leaves evidence and blocks later releases.
    fd=os.open(marker,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,"w") as out:
        json.dump({"uid":uid,"originalSuspend":original},out)
        out.flush(); os.fsync(out.fileno())
    try:
        descheduler_suspend(uid,False,True)
        print("DESCHEDULER SUSPENDED",flush=True)
        wait_descheduler_idle(uid)
        yield
    finally:
        try:
            current=descheduler_get()
            require(current["metadata"]["uid"]==uid,"Descheduler UID changed")
            state=current["spec"].get("suspend")
            require(isinstance(state,bool),"Descheduler state unknown")
            if state:
                descheduler_suspend(uid,True,False)
            current=descheduler_get()
            require(current["metadata"]["uid"]==uid and current["spec"].get("suspend") is False,
                    "Descheduler restoration not confirmed")
            marker.unlink()
            print("DESCHEDULER RESTORED suspend=false",flush=True)
        except (Exception,KeyboardInterrupt):
            raise ValueError("DESCHEDULER RECOVERY REQUIRED: inspect private marker with AWS owner") from None

def canonical(actions):
    a = copy.deepcopy(actions)
    for item in a:
        if "ForwardConfig" in item:
            item["ForwardConfig"]["TargetGroups"].sort(key=lambda x:x["TargetGroupArn"])
    return a

def choose(actions, groups):
    require(len(actions) == 1 and actions[0]["Type"] == "forward" and not actions[0].get("TargetGroupArn"), "unexpected forwarding")
    fc = actions[0]["ForwardConfig"]
    require(not fc.get("TargetGroupStickinessConfig", {}).get("Enabled"), "stickiness enabled")
    ts = fc["TargetGroups"]
    require(len(ts) == 2 and {x["TargetGroupArn"] for x in ts} == set(groups.values()), "target group mismatch")
    weights = {s:next(x["Weight"] for x in ts if x["TargetGroupArn"] == groups[s]) for s in SLOTS}
    require(weights in ({"blue":100,"green":0},{"blue":0,"green":100}), "unexpected weights")
    return next(s for s in SLOTS if weights[s] == 100)

def switch_actions(actions, groups, candidate):
    result = copy.deepcopy(actions)
    for t in result[0]["ForwardConfig"]["TargetGroups"]:
        t["Weight"] = 100 if t["TargetGroupArn"] == groups[candidate] else 0
    return result

def spread(slot):
    return [{"maxSkew":1,"minDomains":1,"topologyKey":"topology.kubernetes.io/zone",
             "whenUnsatisfiable":"DoNotSchedule","nodeAffinityPolicy":"Honor",
             "nodeTaintsPolicy":"Honor","matchLabelKeys":["pod-template-hash"],
             "labelSelector":{"matchLabels":{"app":"notice","slot":slot}}}]

def ready_pods(items):
    # Old terminal/terminating Pods are not current endpoints; do not count them as Ready.
    return [p for p in items if not p["metadata"].get("deletionTimestamp")
            and p["status"].get("phase") not in ("Failed","Succeeded")]

def health_identity(data, expected):
    return (data.get("app") == "haedeun-notice" and
            all(data.get(k) == "UP" for k in ("status","db","storage")) and
            (data.get("color"),data.get("commit")) == expected)

def select_https_listener(listeners):
    require(len(listeners)==2, "expected HTTP redirect and HTTPS listeners")
    http=[l for l in listeners if l["Port"]==80 and l["Protocol"]=="HTTP"]
    https=[l for l in listeners if l["Port"]==443 and l["Protocol"]=="HTTPS"]
    require(len(http)==1 and len(https)==1, "listener protocol/port mismatch")
    actions=http[0]["DefaultActions"]
    require(len(actions)==1 and actions[0]["Type"]=="redirect", "HTTP must redirect")
    cfg=actions[0]["RedirectConfig"]
    require(cfg.get("Protocol")=="HTTPS" and cfg.get("Port")=="443" and
            cfg.get("StatusCode")=="HTTP_301" and cfg.get("Host")=="#{host}" and
            cfg.get("Path")=="/#{path}" and cfg.get("Query")=="#{query}", "HTTP redirect mismatch")
    return https[0]

def request(host, port, path):
    if port == PUBLIC_PORT:
        require(host == PUBLIC_HOST, "public HTTPS hostname mismatch")
        c = http.client.HTTPSConnection(host, port, timeout=5, context=ssl.create_default_context())
    else:
        require(host == "127.0.0.1", "plaintext only allowed for local pod probe")
        c = http.client.HTTPConnection(host, port, timeout=5)
    try:
        c.request("GET", path, headers={"Connection":"close"})
        res = c.getresponse()
        return res.status, res.read(2*1024*1024)
    finally:
        c.close()

def check_http(host, port, expected):
    status, body = request(host, port, "/health")
    require(status == 200 and health_identity(json.loads(body), expected), "health/commit mismatch")
    status, body = request(host, port, "/notices")
    require(status == 200 and b'class="db-alert"' not in body and len(body)>100, "notice list failed")

def check_pod(name, expected):
    with tempfile.TemporaryFile() as log:
        p = subprocess.Popen(["kubectl","-n","notice","port-forward","--address","127.0.0.1","pod/"+name,":8080"],stdout=log,stderr=subprocess.STDOUT)
        try:
            for _ in range(30):
                log.seek(0)
                m = re.search(rb"Forwarding from 127\.0\.0\.1:(\d+) ->", log.read())
                if m:
                    check_http("127.0.0.1", int(m.group(1)), expected)
                    return
                require(p.poll() is None,"port-forward exited")
                time.sleep(1)
            raise ValueError("port-forward timeout")
        finally:
            if p.poll() is None:
                p.terminate()
                try: p.wait(timeout=5)
                except subprocess.TimeoutExpired: p.kill(); p.wait()

class Environment:
    def __init__(self):
        self.account = aws("sts","get-caller-identity")["Account"]
        require(re.fullmatch(r"\d{12}",self.account),"account mismatch")
        require(run(["kubectl","config","current-context"],"context").strip()==f"arn:aws:eks:{REGION}:{self.account}:cluster/smoke-eks","context mismatch")
        self.repo=f"{self.account}.dkr.ecr.{REGION}.amazonaws.com/smoke-notice"
        lbs=aws("elbv2","describe-load-balancers","--names","smoke-alb")["LoadBalancers"]
        require(len(lbs)==1 and lbs[0]["Type"]=="application" and lbs[0]["State"]["Code"]=="active","ALB mismatch")
        lb=lbs[0]
        require(re.fullmatch(r"smoke-alb-[a-zA-Z0-9.-]+\.elb\.amazonaws\.com",lb["DNSName"]),"ALB DNS mismatch")
        self.host=PUBLIC_HOST
        ls=aws("elbv2","describe-listeners","--load-balancer-arn",lb["LoadBalancerArn"])["Listeners"]
        self.arn=select_https_listener(ls)["ListenerArn"]
        print("PUBLIC HTTPS endpoint="+self.host,flush=True)
        self.groups={}
        for s in SLOTS:
            ts=aws("elbv2","describe-target-groups","--names","smoke-"+s+"-tg")["TargetGroups"]
            require(len(ts)==1 and ts[0]["TargetType"]=="ip" and ts[0]["Port"]==8080 and ts[0]["HealthCheckPath"]=="/health" and lb["LoadBalancerArn"] in ts[0]["LoadBalancerArns"],s+" TG configuration mismatch")
            self.groups[s]=ts[0]["TargetGroupArn"]
        self.original=self.actions()
        self.active=choose(self.original,self.groups)
        self.candidate=next(s for s in SLOTS if s!=self.active)
        print("ACTIVE="+self.active+" CANDIDATE="+self.candidate,flush=True)

    def actions(self):
        ls=aws("elbv2","describe-listeners","--listener-arns",self.arn)["Listeners"]
        require(len(ls)==1 and ls[0]["Port"]==PUBLIC_PORT and ls[0]["Protocol"]=="HTTPS","listener mismatch")
        rules=aws("elbv2","describe-rules","--listener-arn",self.arn)["Rules"]
        require(len(rules)==1 and rules[0]["IsDefault"],"unexpected listener rules")
        return ls[0]["DefaultActions"]

    def guard(self):
        require(canonical(self.actions())==canonical(self.original),"routing changed concurrently")

    def deployment(self,s):
        return kube("get","deployment","notice-"+s)

    def slot(self,s,probe=False):
        dep=self.deployment(s)
        spec,st=dep["spec"],dep["status"]
        labels={"app":"notice","slot":s}
        require(spec["selector"]["matchLabels"]==labels and spec["replicas"]==2,"deployment contract mismatch")
        cs=spec["template"]["spec"]["containers"]
        require(len(cs)==1 and cs[0]["name"]=="notice","container mismatch")
        c=cs[0]
        require(re.fullmatch(re.escape(self.repo)+r"@sha256:[a-f0-9]{64}",c["image"]),"image not pinned")
        env={v["name"]:v for v in c["env"]}
        require(env["DEPLOY_COLOR"]["value"]==s and re.fullmatch(r"[a-f0-9]{40}",env["GIT_COMMIT"]["value"]),"app identity mismatch")
        require(all(env[k]["value"]==v for k,v in {"DB_NAME":"boarddb","DB_DDL":"validate","APP_SEED":"false","APP_STORAGE_DIR":"/var/smoke/attach"}.items()),"runtime contract mismatch")
        for k in ("DB_PASSWORD","CHECK_TOKEN","ADMIN_KEY"):
            require((lambda ref: ref.get("name")=="smoke-notice-secret" and ref.get("key")==k and not ref.get("optional",False))(env[k].get("valueFrom",{}).get("secretKeyRef",{})) and "value" not in env[k],"secret reference mismatch")
        require(not env.get("FILE_BASE_URL",{}).get("value"),"FILE_BASE_URL requires separate handoff")
        require(st.get("observedGeneration")==dep["metadata"]["generation"] and all(st.get(k)==2 for k in ("readyReplicas","updatedReplicas","availableReplicas")),"rollout not ready")
        pods=ready_pods(kube("get","pods","-l","app=notice,slot="+s)["items"])
        require(len(pods)==2,"current pod count mismatch")
        ips=set()
        names=[]
        for p in pods:
            ps=p["status"]
            require(ps["phase"]=="Running" and any(q["type"]=="Ready" and q["status"]=="True" for q in ps.get("conditions",[])) and p["spec"]["containers"][0]["image"]==c["image"],"Pod not ready")
            ips.add(ps["podIP"]); names.append(p["metadata"]["name"])
        targets=aws("elbv2","describe-target-health","--target-group-arn",self.groups[s])["TargetHealthDescriptions"]
        healthy={(x["Target"]["Id"],x["Target"]["Port"]) for x in targets if x["TargetHealth"]["State"]=="healthy"}
        require(len(targets)==2 and len(ips)==2 and healthy=={(ip,8080) for ip in ips},"TG mismatch or draining")
        expected=(s,env["GIT_COMMIT"]["value"][:7])
        if probe:
            for name in names: check_pod(name,expected)
        print(f"SLOT {s} READY=2 HEALTHY=2 COMMIT={expected[1]}"+(" POD_HTTP=PASS" if probe else ""),flush=True)
        return dep,expected

    def update_candidate(self,commit,tag,digest):
        require(re.fullmatch(r"[a-f0-9]{40}",commit) and re.fullmatch("notice-"+commit+r"-[0-9]+",tag) and re.fullmatch(r"sha256:[a-f0-9]{64}",digest),"invalid CI artifact")
        details=aws("ecr","describe-images","--repository-name","smoke-notice","--image-ids","imageTag="+tag)["imageDetails"]
        require(len(details)==1 and details[0]["imageDigest"]==digest,"ECR digest mismatch")
        active,_=self.slot(self.active)
        old,_=self.slot(self.candidate)
        image=self.repo+"@"+digest
        if active["spec"]["template"]["spec"]["containers"][0]["image"]==image:
            print("NOOP_ALREADY_ACTIVE",flush=True); return False
        t=copy.deepcopy(old["spec"]["template"])
        c=t["spec"]["containers"][0]
        c["image"]=image
        for v in c["env"]:
            if v["name"]=="GIT_COMMIT": v["value"]=commit
        t["spec"]["topologySpreadConstraints"]=spread(self.candidate)
        if t==old["spec"]["template"]:
            print("CANDIDATE ALREADY DEPLOYED",flush=True); return True
        patch=[{"op":"test","path":"/metadata/resourceVersion","value":old["metadata"]["resourceVersion"]},
               {"op":"replace","path":"/spec/template","value":t}]
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"patch.json"; path.write_text(json.dumps(patch))
            cmd=["patch","deployment","notice-"+self.candidate,"--type=json","--patch-file",str(path)]
            kube(*cmd,"--dry-run=server")
            self.guard()
            require(self.deployment(self.active)["spec"]==active["spec"],"active deployment changed")
            kube(*cmd)
            print("INACTIVE CANDIDATE PATCHED",flush=True)
        run(["kubectl","-n","notice","rollout","status","deployment/notice-"+self.candidate,"--timeout=600s"],"rollout",630)
        until=time.monotonic()+360
        while True:
            try:
                self.guard(); self.slot(self.candidate); break
            except ValueError:
                require(time.monotonic()<until,"candidate rollout/TG timeout")
                time.sleep(5)
        return True

    def modify(self,actions):
        aws("elbv2","modify-listener","--listener-arn",self.arn,"--default-actions",json.dumps(actions,separators=(",",":")))

    def confirm(self,actions,expected):
        deadline=time.monotonic()+90
        streak=0
        while time.monotonic()<deadline:
            try:
                require(canonical(self.actions())==canonical(actions),"route not confirmed")
                check_http(self.host,PUBLIC_PORT,expected)
                streak+=1
            except (ValueError,KeyError,OSError,http.client.HTTPException):
                streak=0
            if streak==3: return
            time.sleep(2)
        raise ValueError("route confirmation timeout")

def backup(e,changed):
    root=Path("/opt/devops/release-backups")
    root.mkdir(mode=0o700,exist_ok=True)
    require(not root.is_symlink() and root.stat().st_uid==os.getuid() and root.stat().st_mode & 0o077==0,"backup dir not private")
    fd,name=tempfile.mkstemp(prefix="jsp-listener-",suffix=".json",dir=root)
    with os.fdopen(fd,"w") as out:
        json.dump({"ListenerArn":e.arn,"DefaultActions":e.original,"AttemptedActions":changed},out)
        out.flush(); os.fsync(out.fileno())
    print("PRIVATE BACKUP SAVED: "+Path(name).name,flush=True)

class Samples:
    def __init__(self,host,expected):
        self.host=host; self.expected=expected; self.rows=[]; self.stop=threading.Event()
        self.start=time.monotonic(); self.phase="BASELINE"
        self.thread=threading.Thread(target=self.loop,daemon=True)
    def loop(self):
        while not self.stop.is_set():
            start=time.monotonic(); phase=self.phase
            for path in ("/health","/notices"):
                if self.stop.is_set(): break
                status=0; slot=""; commit=""; ok=False
                try:
                    status,body=request(self.host,PUBLIC_PORT,path)
                    if path=="/health":
                        d=json.loads(body); slot=d.get("color",""); commit=d.get("commit","")
                        ok=status==200 and any(health_identity(d,x) for x in self.expected)
                    else:
                        ok=status==200 and b'class="db-alert"' not in body and len(body)>100
                except Exception: pass
                # Only known non-sensitive identity values are emitted.
                if (slot,commit) not in self.expected: slot=commit=""
                row=(f"{time.monotonic()-self.start:.3f}",phase,path,status,slot,commit,"PASS" if ok else "FAIL")
                self.rows.append(row)
                print("SAMPLE,"+",".join(map(str,row)),flush=True)
            self.stop.wait(max(0,0.5-(time.monotonic()-start)))
    def begin(self):
        print("SAMPLE,elapsed_s,phase,path,http_status,slot,commit,result",flush=True); self.thread.start()
    def finish(self):
        self.stop.set(); self.thread.join(timeout=15)
        require(not self.thread.is_alive(),"sample worker did not finish")
        failed=sum(r[-1]!="PASS" for r in self.rows)
        print(f"HTTP TOTAL={len(self.rows)} SUCCESS={len(self.rows)-failed} FAILURE={failed}",flush=True)
        return failed

def release(e,mode,active,candidate):
    changed=switch_actions(e.original,e.groups,e.candidate)
    e.guard(); backup(e,changed)
    samples=Samples(e.host,{active,candidate})
    samples.begin()
    mutated=False; injected=False; restored=False; finished=False; failed=0
    try:
        time.sleep(5)
        require(samples.rows and all(r[-1]=="PASS" for r in samples.rows),"baseline sample failure")
        e.guard()
        samples.phase="SWITCH"
        started=time.monotonic(); mutated=True
        print("SWITCH REQUEST "+e.candidate,flush=True)
        e.modify(changed); e.confirm(changed,candidate)
        print(f"SWITCH VERIFIED elapsed_s={time.monotonic()-started:.2f}",flush=True)
        samples.phase="CANDIDATE"
        time.sleep(8)
        require(any(r[4:6]==candidate and r[-1]=="PASS" for r in samples.rows),"candidate sample missing")
        require(all(r[-1]=="PASS" for r in samples.rows),"continuity failure")
        if mode=="ROLLBACK_TEST":
            injected=True
            raise ValueError("synthetic post-switch assertion failure")
        # Stop sampling before declaring success; a late sample failure also triggers restoration.
        failed=samples.finish(); finished=True
        require(failed==0,"HTTP continuity failure")
        print("RELEASE SWITCH SUCCESS active="+e.candidate,flush=True)
    except (Exception,KeyboardInterrupt) as exc:
        print("RELEASE CHECK FAILED: "+(str(exc) if isinstance(exc,ValueError) else type(exc).__name__),flush=True)
        if mutated:
            samples.phase="ROLLBACK"
            started=time.monotonic()
            try:
                require(canonical(e.actions()) in (canonical(e.original),canonical(changed)),"external edit; use private backup")
                e.modify(e.original); e.confirm(e.original,active)
                restored=True
            except (Exception,KeyboardInterrupt):
                raise ValueError("ROLLBACK UNCONFIRMED: stop and contact AWS owner; inspect private backup") from None
            print(f"ROLLBACK VERIFIED active={e.active} elapsed_s={time.monotonic()-started:.2f}",flush=True)
            samples.phase="RESTORED"; time.sleep(5)
        if not (injected and restored): raise ValueError("release failed; inspect rollback log") from None
    finally:
        if not finished: failed=samples.finish()
    require(failed==0,"HTTP continuity failure")
    require(any(r[2]=="/health" and r[4:6]==active and r[-1]=="PASS" for r in samples.rows),"active sample missing")
    if mode=="ROLLBACK_TEST":
        require(injected and restored and any(r[1]=="RESTORED" and r[4:6]==active and r[-1]=="PASS" for r in samples.rows),"rollback not sampled")
        print("JSP ROLLBACK TEST SUCCESS (synthetic failure)",flush=True)

def main():
    require(len(sys.argv) in (2,5),"mode or artifact missing")
    mode=sys.argv[1]
    require(mode in ("VERIFY","ROLLBACK_TEST","SWITCH","DEPLOY_SWITCH"),"invalid mode")
    require((mode=="DEPLOY_SWITCH")== (len(sys.argv)==5),"artifact/mode mismatch")
    os.umask(0o077)
    e=Environment()
    if mode=="VERIFY":
        _,active=e.slot(e.active,True)
        e.slot(e.candidate,True)
        e.guard(); check_http(e.host,PUBLIC_PORT,active)
        print("HTTPS VERIFY SUCCESS: no deployment or routing mutation",flush=True)
        return
    with descheduler_guard():
        e.guard()
        if mode=="DEPLOY_SWITCH" and not e.update_candidate(*sys.argv[2:]): return
        _,active=e.slot(e.active,True)
        _,candidate=e.slot(e.candidate,True)
        e.guard(); check_http(e.host,PUBLIC_PORT,active)
        require(active[1]!=candidate[1],"distinct build commits required")
        release(e,mode,active,candidate)

def interrupt(signum,frame):
    raise ValueError("release interrupted")

if __name__=="__main__":
    signal.signal(signal.SIGTERM,interrupt)
    signal.signal(signal.SIGHUP,interrupt)
    try:
        main()
    except (Exception,KeyboardInterrupt) as exc:
        print("JSP RELEASE STOP: "+(str(exc) if isinstance(exc,ValueError) and not isinstance(exc,json.JSONDecodeError) else type(exc).__name__),flush=True)
        sys.exit(1)

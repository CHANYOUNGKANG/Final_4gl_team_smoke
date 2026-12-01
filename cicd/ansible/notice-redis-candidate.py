#!/usr/bin/env python3
"""Guarded candidate-only Redis validation. Never modifies ALB or active Deployment."""
import argparse
import copy
import fcntl
import http.client
import importlib.util
import json
import os
import re
import subprocess
import tempfile
import time
from pathlib import Path

spec = importlib.util.spec_from_file_location("release", Path(__file__).with_name("notice-jsp-release.py"))
release = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release)
require = release.require
MODES = ("baseline", "enabled", "fallback")
ENV = {"REDIS_ENABLED", "REDIS_HOST", "REDIS_PORT", "REDIS_PASSWORD"}

def valid_host(host):
    return bool(re.fullmatch(r"master\.smoke-redis\.[a-z0-9.-]+\.cache\.amazonaws\.com", host))

def template(old, slot, image, commit, mode, host):
    require(mode in MODES, "invalid mode")
    require(mode != "enabled" or valid_host(host), "invalid Redis primary hostname")
    t = copy.deepcopy(old["spec"]["template"])
    c = t["spec"]["containers"][0]
    c["image"] = image
    env = [v for v in c["env"] if v["name"] not in ENV]
    for v in env:
        if v["name"] == "GIT_COMMIT":
            v["value"] = commit
    env.append({"name":"REDIS_ENABLED","value":"false" if mode=="baseline" else "true"})
    if mode != "baseline":
        env.extend([
            {"name":"REDIS_HOST","value":host if mode=="enabled" else "smoke-cache-test.invalid"},
            {"name":"REDIS_PORT","value":"6379"},
            {"name":"REDIS_PASSWORD","valueFrom":{"secretKeyRef":{
                "name":"smoke-redis-secret","key":"REDIS_PASSWORD","optional":False}}}
        ])
    c["env"] = env
    t["spec"]["topologySpreadConstraints"] = release.spread(slot)
    return t

def probe_request(port, path):
    c = http.client.HTTPConnection("127.0.0.1",port,timeout=8)
    try:
        c.request("GET",path,headers={"Connection":"close"})
        res = c.getresponse()
        body = res.read(2*1024*1024)
        return res.status, res.getheader("X-Smoke-Cache",""), body
    finally:
        c.close()

def verify_page(port,mode):
    expected={"baseline":{"DISABLED"},"enabled":{"MISS","HIT"},"fallback":{"FALLBACK"}}[mode]
    hits=0
    for _ in range(4):
        start=time.monotonic()
        status,cache,body=probe_request(port,"/notices")
        require(status==200 and len(body)>100 and b'class="db-alert"' not in body,"notice HTTP/body failed")
        require(cache in expected,"unexpected cache status")
        hits += cache=="HIT"
        print(f"HTTP={status} CACHE={cache} elapsed_ms={(time.monotonic()-start)*1000:.2f}",flush=True)
    require(mode!="enabled" or hits>0,"cache HIT not observed")
    status,cache,body=probe_request(port,"/notices?page=2")
    require(status==200 and cache=="BYPASS" and b'class="db-alert"' not in body,"filter bypass failed")

def probe(name, expected, mode):
    with tempfile.TemporaryFile() as log:
        p=subprocess.Popen(["kubectl","-n","notice","port-forward","--address","127.0.0.1","pod/"+name,":8080"],stdout=log,stderr=subprocess.STDOUT)
        try:
            for _ in range(30):
                log.seek(0)
                m=re.search(rb"Forwarding from 127\.0\.0\.1:(\d+) ->",log.read())
                if m:
                    port=int(m.group(1))
                    release.check_http("127.0.0.1",port,expected)
                    verify_page(port,mode)
                    release.check_http("127.0.0.1",port,expected)
                    return
                require(p.poll() is None,"port-forward exited")
                time.sleep(1)
            raise ValueError("port-forward timeout")
        finally:
            if p.poll() is None:
                p.terminate()
                try: p.wait(timeout=5)
                except subprocess.TimeoutExpired: p.kill(); p.wait()

def main():
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=MODES)
    p.add_argument("--commit",required=True)
    p.add_argument("--tag",required=True)
    p.add_argument("--digest",required=True)
    p.add_argument("--apply",action="store_true",help="patch inactive candidate only")
    a=p.parse_args()
    require(re.fullmatch(r"[a-f0-9]{40}",a.commit) and re.fullmatch("notice-"+a.commit+r"-[0-9]+",a.tag) and re.fullmatch(r"sha256:[a-f0-9]{64}",a.digest),"invalid CI artifact")
    host=os.environ.get("REDIS_HOST","")
    os.umask(0o077)
    with open("/opt/devops/.notice-cd.lock","a") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        e=release.Environment()
        active,active_expected=e.slot(e.active,True)
        old,_=e.slot(e.candidate)
        details=release.aws("ecr","describe-images","--repository-name","smoke-notice","--image-ids","imageTag="+a.tag)["imageDetails"]
        require(len(details)==1 and details[0]["imageDigest"]==a.digest,"ECR digest mismatch")
        t=template(old,e.candidate,e.repo+"@"+a.digest,a.commit,a.mode,host)
        e.guard()
        require(e.deployment(e.active)["spec"]==active["spec"],"active changed")
        release.check_http(e.host,release.PUBLIC_PORT,active_expected)
        if not a.apply:
            print("PLAN ONLY: no deployment or ALB change"); return
        if t!=old["spec"]["template"]:
            patch=[{"op":"test","path":"/metadata/resourceVersion","value":old["metadata"]["resourceVersion"]},{"op":"replace","path":"/spec/template","value":t}]
            with tempfile.TemporaryDirectory() as d:
                path=Path(d)/"patch.json"; path.write_text(json.dumps(patch))
                cmd=["patch","deployment","notice-"+e.candidate,"--type=json","--patch-file",str(path)]
                release.kube(*cmd,"--dry-run=server")
                e.guard()
                require(e.deployment(e.active)["spec"]==active["spec"],"active changed")
                release.kube(*cmd)
                print("INACTIVE CANDIDATE PATCHED",flush=True)
            release.run(["kubectl","-n","notice","rollout","status","deployment/notice-"+e.candidate,"--timeout=600s"],"rollout",630)
        until=time.monotonic()+360
        while True:
            try:
                e.guard(); dep,expected=e.slot(e.candidate); break
            except ValueError:
                require(time.monotonic()<until,"candidate rollout/TG timeout"); time.sleep(5)
        require(expected==(e.candidate,a.commit[:7]),"candidate commit mismatch")
        require(dep["spec"]["template"]["spec"]["containers"][0]["image"]==e.repo+"@"+a.digest,"candidate digest mismatch")
        pods=release.ready_pods(release.kube("get","pods","-l","app=notice,slot="+e.candidate)["items"])
        for pod in pods:
            e.guard()
            probe(pod["metadata"]["name"],expected,a.mode)
        e.guard()
        require(e.deployment(e.active)["spec"]==active["spec"],"active changed")
        release.check_http(e.host,release.PUBLIC_PORT,active_expected)
        print("CANDIDATE ONLY PASS mode="+a.mode+" active="+e.active+" unchanged",flush=True)

if __name__=="__main__":
    try: main()
    except Exception as ex:
        print("CANDIDATE CHECK FAILED: "+(str(ex) if isinstance(ex,ValueError) else type(ex).__name__),flush=True)
        raise SystemExit(1)

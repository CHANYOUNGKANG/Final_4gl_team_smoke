#!/usr/bin/env python3
"""Read-only sequential benchmark, candidate slot only; no Redis writes except app cache fill."""
import argparse
import csv
import fcntl
import importlib.util
import math
import os
import re
import statistics
import subprocess
import tempfile
import time
from pathlib import Path

spec=importlib.util.spec_from_file_location("candidate",Path(__file__).with_name("notice-redis-candidate.py"))
candidate=importlib.util.module_from_spec(spec);spec.loader.exec_module(candidate)
release=candidate.release
require=release.require

def stats(values):
    require(bool(values),"no samples")
    ordered=sorted(values)
    return statistics.mean(ordered),ordered[math.ceil(.95*len(ordered))-1]

def summary(rows):
    for group in ("ALL","DISABLED","HIT","MISS","FALLBACK"):
        subset=[r for r in rows if group=="ALL" or r[2]==group]
        if not subset:continue
        avg,p95=stats([r[4] for r in subset])
        print(f"{group} N={len(subset)} FAIL={sum(not r[5] for r in subset)} AVG_MS={avg:.2f} P95_MS={p95:.2f}",flush=True)

def samples(port,index,count,mode,rows,guard):
    allowed={"baseline":{"DISABLED"},"enabled":{"HIT","MISS"},"fallback":{"FALLBACK"}}[mode]
    for i in range(count):
        if i%20==0:guard()
        start=time.monotonic()
        status=0;cache="ERROR";ok=False
        try:
            status,cache,body=candidate.probe_request(port,"/notices")
            ok=status==200 and cache in allowed and len(body)>100 and b'class="db-alert"' not in body
        except Exception:pass
        elapsed=(time.monotonic()-start)*1000
        rows.append((index,i+1,cache if cache in allowed else "ERROR",status,elapsed,ok))
        if not ok:raise ValueError("unexpected HTTP/cache/body; benchmark stopped")
        time.sleep(.10)

def probe(name,index,expected,count,mode,rows,guard):
    with tempfile.TemporaryFile() as log:
        p=subprocess.Popen(["kubectl","-n","notice","port-forward","--address","127.0.0.1","pod/"+name,":8080"],stdout=log,stderr=subprocess.STDOUT)
        try:
            for _ in range(30):
                log.seek(0);m=re.search(rb"Forwarding from 127\.0\.0\.1:(\d+) ->",log.read())
                if m:
                    port=int(m.group(1));release.check_http("127.0.0.1",port,expected)
                    samples(port,index,count,mode,rows,guard)
                    release.check_http("127.0.0.1",port,expected);return
                require(p.poll() is None,"port-forward exited");time.sleep(1)
            raise ValueError("port-forward timeout")
        finally:
            if p.poll() is None:
                p.terminate()
                try:p.wait(timeout=5)
                except subprocess.TimeoutExpired:p.kill();p.wait()

def main():
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=candidate.MODES);p.add_argument("--commit",required=True)
    p.add_argument("--per-pod",type=int,default=50)
    p.add_argument("--output",required=True,type=Path)
    a=p.parse_args()
    require(re.fullmatch(r"[a-f0-9]{40}",a.commit),"invalid commit")
    require(1<=a.per_pod<=500,"per-pod must be 1..500")
    os.umask(0o077);rows=[]
    with open("/opt/devops/.notice-cd.lock","a") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        e=release.Environment()
        active,active_expected=e.slot(e.active,True)
        dep,expected=e.slot(e.candidate)
        env={v["name"]:v for v in dep["spec"]["template"]["spec"]["containers"][0]["env"]}
        require(env["GIT_COMMIT"]["value"]==a.commit,"candidate commit mismatch")
        require(env["REDIS_ENABLED"]["value"]==("false" if a.mode=="baseline" else "true"),"mode mismatch")
        if a.mode=="enabled":require(candidate.valid_host(env["REDIS_HOST"]["value"]),"endpoint mismatch")
        if a.mode=="fallback":require(env["REDIS_HOST"]["value"]=="smoke-cache-test.invalid","fallback injection not configured")
        pods=release.ready_pods(release.kube("get","pods","-l","app=notice,slot="+e.candidate)["items"])
        require(len(pods)==2,"candidate count mismatch")
        release.check_http(e.host,release.PUBLIC_PORT,active_expected)
        def guard():
            e.guard()
            require(e.deployment(e.active)["spec"]==active["spec"],"active changed")
            require(e.deployment(e.candidate)["spec"]==dep["spec"],"candidate changed")
        guard()
        with a.output.open("x",newline="") as out:
            try:
                for i,pod in enumerate(sorted(pods,key=lambda x:x["metadata"]["name"]),1):
                    probe(pod["metadata"]["name"],i,expected,a.per_pod,a.mode,rows,guard)
                guard();release.check_http(e.host,release.PUBLIC_PORT,active_expected)
                require(a.mode!="enabled" or all(any(r[0]==i and r[2]=="HIT" for r in rows) for i in (1,2)),"HIT missing")
                print("BENCHMARK PASS mode="+a.mode+" active="+e.active+" unchanged")
            finally:
                w=csv.writer(out);w.writerow(["pod_index","request","cache","http","elapsed_ms","pass"])
                w.writerows([(i,n,c,h,f"{ms:.3f}",ok) for i,n,c,h,ms,ok in rows])
                summary(rows)

if __name__=="__main__":
    try:main()
    except Exception as ex:
        print("BENCHMARK FAILED: "+(str(ex) if isinstance(ex,ValueError) else type(ex).__name__))
        raise SystemExit(1)

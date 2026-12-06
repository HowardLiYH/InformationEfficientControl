"""Extract only audited job outcomes and planning-query summaries from private GitHub."""
import gzip, hashlib, json, subprocess, sys
from pathlib import Path
from collections import Counter
import numpy as np
import io, time, resource, base64

PIN = "8e098d4533722aacd49ffc5efee8d3240053a632"
BASE = "results/ColabProduction/"
REPO = "repos/HowardLiYH/InformationEfficientControl/"
def raw(path):
    if path.endswith(".npz"):
        item=json.loads(subprocess.check_output(["gh","api",REPO+"contents/"+path+"?ref="+PIN]))
        if item["encoding"]!="base64":
            item=json.loads(subprocess.check_output(["gh","api",REPO+"git/blobs/"+item["sha"]]))
        return base64.b64decode(item["content"])
    return subprocess.check_output(["gh","api","-H","Accept: application/vnd.github.raw+json", REPO+"contents/"+path+"?ref="+PIN])
def blobs(paths):
    for off in range(0,len(paths),18):
        batch=paths[off:off+18]
        fields=" ".join('b%d:object(expression:%s){... on Blob{text}}'%(i,json.dumps(PIN+":"+p)) for i,p in enumerate(batch))
        query='{repository(owner:"HowardLiYH",name:"InformationEfficientControl"){'+fields+'}}'
        for attempt in range(3):
            try:
                objs=json.loads(subprocess.check_output(["gh","api","graphql","-f","query="+query]))["data"]["repository"]
                break
            except subprocess.CalledProcessError:
                if attempt==2: raise
                time.sleep(3)
        for i,p in enumerate(batch):
            yield p,objs["b"+str(i)]["text"].encode()
def extract():
    state=json.loads(raw(BASE+"state.json"))
    amend=json.loads(raw(BASE+"focused-amendment.json"))
    manifest=json.loads(raw("research/IntegratedStudy/Campaign/JOB_MANIFEST.json"))
    lock=json.loads(raw("research/IntegratedStudy/Profiling/COHORT_LOCK.json"))
    meta={r["episode_id"]:r for role in ("development","evaluation") for r in lock["split"][role]}
    records={}; needed={}; pools={}; queries={}
    paths=[BASE+"tasks/"+k+"/DONE.json" for k in state["receipts"]]
    jobs={j["id"]:j for j in manifest["jobs"]}
    for path,content in blobs(paths):
        k=path.split("/")[-2]; assert hashlib.sha256(content).hexdigest()==state["receipts"][k]
        d=json.loads(content); j=d["job"]; assert j==jobs[k] and d["status"]=="complete" and not d["calibration_accessed"]
        records[k]=dict(job=j,result=d["result"],supplemental=k in amend["supplemental"],receipt=state["receipts"][k],body_cpu=d["worker_body_cpu"])
        if j["kind"]=="pool" and d["result"].get("active_context"):
            needed[k,"pool.json"]=d["sha256"]["pool.json"];needed[k,"candidate-pool.npz"]=d["sha256"]["candidate-pool.npz"]
        if j["kind"]=="episode" and "episode/queries.json" in d["sha256"]:
            needed[k,"episode/queries.json"]=d["sha256"]["episode/queries.json"]
    jp={BASE+"tasks/"+k+"/"+n:(k,n) for k,n in needed if n.endswith(".json")}
    for path,content in blobs(list(jp)):
        k,n=jp[path]; assert hashlib.sha256(content).hexdigest()==needed[k,n]
        v=json.loads(content)
        if n=="pool.json": pools[k]=dict(canonical=v["canonical"],choices=v["choices"],prefix_hashes=v["prefix_hashes"])
        else: queries[k]=v
    for (k,n),h in needed.items():
        if n.endswith(".npz"):
            content=raw(BASE+"tasks/"+k+"/"+n); assert hashlib.sha256(content).hexdigest()==h
            with np.load(io.BytesIO(content)) as z:
                pools[k].update({s:z[s].tolist() for s in ("predicted_scores","realized_ngc","native_terminal_margin")})
    assert len(records)==1661 and len(amend["supplemental"])==5
    assert set(jobs)-set(records)==set(amend["unstarted"])|set(amend["partial"])
    result=dict(pin=PIN,records=records,pools=pools,queries=queries,sources=meta,amendment=amend)
    with gzip.GzipFile("outcomes.json.gz","wb",mtime=0) as f:
        f.write(json.dumps(result,sort_keys=True,separators=(",",":")).encode())
    print("Verified",len(records),"receipts,",len(pools),"active pools,",len(queries),"episode query archives.")
if __name__=="__main__": extract()

"""Marginal FN/FE timing updates from pinned accounting only."""
import json
import math
import subprocess
from collections import Counter

def update(sample,snapshot,spec,gh,repo):
    state = snapshot["s"]
    completed = state["completed"]
    records = dict(sample.get("jobs",{}))
    for i,(job,group,_) in enumerate(spec["jobs"][:completed+1]):
        family = group.split()[0]
        if family not in ("FN","FE") or records.get(job,{}).get("done"):
            continue
        if i==completed and not snapshot["message"].endswith(" "+job):
            continue
        url = f"repos/{repo}/contents/results/ColabProduction/accounting/{job}.jsonl?ref="+snapshot["sha"]
        proc = subprocess.run([gh,"api","--hostname","github.com","-H","Accept: application/vnd.github.raw+json",url],capture_output=True,timeout=25,check=True)
        rows = [json.loads(row) for row in proc.stdout.splitlines()]
        if not rows:
            raise ValueError("Missing timing receipts")
        for row in rows:
            for v in (row["wall_seconds"],row["cpu_seconds"],row.get("physics_scored_sequences",0)):
                if not math.isfinite(v) or v<0:
                    raise ValueError("Invalid timing receipt")
        records[job] = dict(family=family,done=i<completed,queries=sum(r.get("physics_scored_sequences",0) for r in rows)/9001,
                            **{m:sum(r[m] for r in rows) for m in ("wall_seconds","cpu_seconds")})
    return dict(sha=snapshot["sha"], jobs=records)

def estimate(spec,sample,n,metric):
    remaining = spec["jobs"][n:]
    counts = Counter(j[1] for j in remaining)
    hours = 0.
    for group,count in counts.items():
        per_job=spec["hours_per_job"][group][metric]
        family=group.split()[0]
        records=[r for r in sample.get("jobs",{}).values() if r["family"]==family]
        queries=sum(r["queries"] for r in records)
        if queries:
            rate=sum(r[metric] for r in records)/queries
            per_job *= rate/spec["reference_s_per_query"][family][metric]
        hours+=count*per_job
        if remaining[0][1]==group:
            # Credit at most this job's expected duration, never a future job's.
            spent=sample.get("jobs",{}).get(remaining[0][0],{}).get(metric,0)/3600
            hours-=min(spent,per_job)
    return hours

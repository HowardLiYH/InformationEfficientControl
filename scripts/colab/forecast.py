"""Measured development rates, applied to existing platform-rebuild workload assumptions."""
import json
from pathlib import Path
from statistics import mean
from store import PREFIX

root=Path(__file__).resolve().parents[2]
def read(p):
    return json.loads((root/p).read_text())
state=read(PREFIX/"state.json")
if state["completed"]!=state["schedule"]:
    raise SystemExit("Awaiting all verified development receipts. No GPU forecast.")
profile=Path("results/IntegratedStudyProfile")
physical=Path("results/IntegratedStudyCampaign/04-complete-physical-continuations")
mac={}
for key,name in (("U-fresh","10-cadence-r25-U/episode"),("G","11-cadence-r25-G/episode"),
                 ("suffix-U","04-continuation-U-then-U/U-then-U-7442")):
    row=read(profile/name/"episode.json")
    mac[key]=row["cpu_seconds"]/row["queries"]
for key in ("H50","H75"):
    mac[key]=read(profile/"07-horizon-profile"/("initial-"+key)/"search.json")["cpu_seconds"]
for key in ("FN","FE"):
    mac[key]=read(physical/(key+"-full-continuation")/"q00/search.json")["cpu_seconds"]
costs={}
for key,ref in mac.items():
    rows=[r for r in state["costs"] if r.get("job")==key]
    if key in ("U-fresh","G","suffix-U"):
        n=read(PREFIX/"jobs"/key/"episode.json")["queries"]
        if not n: raise ValueError("Absorbed development episode cannot supply a per-query rate")
    else:
        n=1
    costs[key]={measure:sum(r[measure] for r in rows)/n/ref for measure in ("cpu_seconds","wall_seconds","gpu_stream_seconds")}
work=read("research/IntegratedStudy/Campaign/Migration/FULL_REMOTE_COSTS.json")["job_hours_mac"]
def ratios(k,field):
    if k.startswith(("FN ","FE ")): return costs[k[:2]][field]
    if k.startswith("G "): return costs["G"][field]
    if k.startswith(("U ","GW ")) or k=="assessment":return costs["suffix-U"][field]
    if k=="controls": return mean(costs[p][field] for p in ("U-fresh","H50","H75"))
    return mean(costs[p][field] for p in ("G","U-fresh"))
est={f:sum(v*ratios(k,f) for k,v in work.items()) for f in ("cpu_seconds","wall_seconds","gpu_stream_seconds")}
print(json.dumps(dict(estimate_hours_full_1704=est,prior_cpu_hours=state["prior_cpu_seconds"]/3600,
    billed_development_cpu_hours=state["billed_dev_cpu_seconds"]/3600,protected_audit_cpu_hours=10,
    calibration="D0 timed resource per executed query / Mac CPU per executed query",
    ratios=costs,limitations="Source workload, residual goals, GPU queues, VM recovery and changing hardware can alter rates. Physical timing uses a D0 history proxy. Controls and unmatched families use documented proxies. GPU stream intervals exclude idle allocation and may include host submission delays.",
    ),indent=2))

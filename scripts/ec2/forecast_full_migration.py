"""Administrative time forecast. Reads run accounting, schedules and development timings only."""
from collections import Counter, defaultdict
import json
from pathlib import Path
from statistics import mean

root = Path(__file__).resolve().parents[2]
def read(path):
    return json.loads((root/path).read_text())
campaign = Path("research/IntegratedStudy/Campaign")
base = Path("results/IntegratedStudyCampaign")
migration = Path("results/EC2Migration")
plan = read(campaign/"PREDECLARATION.json")
jobs = read(campaign/"JOB_MANIFEST.json")["jobs"]
done = set(read(migration/"mac-handoff.json")["completed"])
ledger = [json.loads(line) for line in (root/base/"runs.jsonl").read_text().splitlines()]
charged = sum(r["cpu_seconds"] for r in ledger if r["event"] in ("finished","allowance"))/3600
finished = {r["run"].split("-",1)[1]:r["cpu_seconds"] for r in ledger if r["event"]=="finished"}
dev = {r["episode_id"] for r in plan["continuation_development"]}
times = defaultdict(list)
def group(j):
    role = "dev" if j["episode"] in dev else "eval"
    if j["kind"]=="continuation":return j["policy"]+" suffix "+role
    if j["kind"]=="pool":return "pool "+role
    return j["kind"]
for j in jobs:
    if j["id"] in done:times[group(j)].append(finished[j["id"]])
counts = Counter(map(group,jobs))
rates = {k:mean(v) for k,v in times.items()}
blocks = {k["name"]:k["forecast_cpu_hours"] for k in plan["resource_blocks"]}
work = {k:counts[k]*v/3600 for k,v in rates.items() if k!="episode"}
work["main"]=480*rates["episode"]/3600
work["controls"]=sum(blocks[k] for k in ["cadence controls","horizon controls","UU/UG controls","repeated E/J selectors"])
# The original two-prefix fresh-stream cost; use the already reported aggregate
# of four absorbed Mac evaluations, explicitly a forecast assumption for Linux.
profile = read("results/IntegratedStudyProfile/23-prospective-cost-design/forecast.json")["measured_inputs"]
work["assessment"]=(64*profile["full_suffix_cpu"]["U"]+768*(20/24)*profile["estimated_later_suffix_cpu"]["U"])/3600
work["selection_and_startup"]= (28*4 + 416*4)/3600
def devtime(path):return read(path)["cpu_seconds"]
u = devtime(migration/"linux-trajectory/episode/episode.json")/devtime("results/IntegratedStudyProfile/10-cadence-r25-U/episode/episode.json")
fn = devtime(migration/"linux01/restart/fresh-episode/episode.json")/devtime(base/"08-final-code-restoration/fresh-episode/episode.json")
mac_work=sum(work.values())
def scale(k):
    return fn if k.startswith(("FN ","FE ")) else u
linux_work=sum(v*scale(k) for k,v in work.items())
rebuild={k:dict(n=len(v),mac=sum(v)/3600,linux=sum(v)*scale(k)/3600) for k,v in times.items()}
mac_done=sum(v["mac"] for v in rebuild.values())
shift=284*rates["episode"]/3600
audit=10
validation=1
est={"mac_only":charged+mac_work-mac_done+audit,
     "partial_with_13h_bridge":charged+mac_work-mac_done+13+(u-1)*shift+audit,
     "full_linux":charged+linux_work+validation+audit}
print(json.dumps(dict(charged=charged,job_hours_mac=work,redo=rebuild,redo_mac=mac_done,redo_linux=sum(v["linux"] for v in rebuild.values()),linux_u=u,linux_fn_proxy=fn,mac_full_work=mac_work,linux_full_work=linux_work,totals_with_audit_reserve=est,break_even_average_linux_multiplier=(180-charged-audit-validation)/mac_work,
  maximum_remote_production_hours=180-charged-audit-validation,partial_remote_hours_excluding_bridge=u*shift,
  full_sensitivity={str(s):charged+audit+validation+s*mac_work for s in (1.4,1.5,1.6,1.8,2.0)},
  completed=len(done),total_jobs=len(jobs)),indent=2))

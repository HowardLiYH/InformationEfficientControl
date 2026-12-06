"""Produce policy-specific seed intervals and prespecified paired control and breadth tables."""
import csv,gzip,json
from collections import defaultdict
import numpy as np
from analyse import cp,save_csv,boot
d=json.load(gzip.open("outcomes.json.gz","rt")); rec=d["records"]
group=defaultdict(list)
for row in csv.DictReader(open("policy_outcomes.csv")):group[(row["role"],row["source"],row["policy"],row["label"])].append(row)
cells=[]
for (role,ep,policy,label),v in group.items():
    hits=sum(int(x["hit"]) for x in v);n=len(v);lo,hi=cp(hits,n,.05)
    baseline=[int(rec[f"e{ep}-Q-U-{x['seed']}"]["result"]["outcomes"][label]["native_success"]) for x in v]
    cells.append(dict(role=role,source=ep,policy=policy,label=label,hits=hits,n=n,marginal_lo=lo,marginal_hi=hi,policy_only=sum(int(x["hit"])>b for x,b in zip(v,baseline)),U_only=sum(int(x["hit"])<b for x,b in zip(v,baseline))))
save_csv("policy_cells.csv",cells)
rows=list(csv.DictReader(open("episode_comparisons.csv")))
arm={(v["arm"],v["source"],v["seed"]):v for v in rows};res=[]
for a,b in (("UG","UU"),("UG","G"),("UU","U"),("H50","U"),("H75","U"),("H75-transition","U"),("r5-full","U"),("r5-capped","U"),("r5-full","r5-capped"),("E","U"),("J","U"),("E","J")):
    paired=[(v,arm[b,e,s]) for (name,e,s),v in arm.items() if name==a and (b,e,s) in arm];by=defaultdict(list)
    for x,y in paired:by[x["source"]].append(int(x["hit"])-int(y["hit"]))
    vals=[np.mean(arr) for arr in by.values()];ci=boot(vals)
    res.append(dict(arm=a,reference=b,sources=len(vals),n=len(paired),arm_hits=sum(int(x["hit"]) for x,y in paired),ref_hits=sum(int(y["hit"]) for x,y in paired),difference=np.mean(vals),conditional_source_lo=ci[0],conditional_source_hi=ci[1],degenerate=ci[0]==ci[1]))
save_csv("control_contrasts.csv",res)

ctx=list(csv.DictReader(open("contexts.csv")))
timing=[]
for x in ctx:
    if x["status"]!="active":continue
    ep=x["source"];n=int(x["n"])
    entry=dict(source=ep,role=x["role"],selected=x["selected"])
    for arm,lab in (("chosen",x["selected"]),("reference","U")):
        outcomes=[rec[f"e{ep}-assessment-{i}"]["result"]["outcomes"][lab] for i in range(10000,10000+n)]
        entry[arm+"_during_prefix"]=sum(q["native_success"] and q["queries"]==0 for q in outcomes)
        entry[arm+"_after_replan"]=sum(q["native_success"] and q["queries"]>0 for q in outcomes)
    timing.append(entry)
save_csv("fresh_hit_timing.csv",timing)
resource_rows=[]
for row in rec.values():
    j=row["job"];result=row["result"]
    if row["supplemental"] or j["kind"]!="continuation" or "outcomes" not in result:continue
    role=rec[f"e{j['episode']}-pool"]["job"]["role"]
    unique={q["canonical"]:q for q in result["outcomes"].values()}
    for a,q in unique.items():
        resource_rows.append(dict(role=role,source=j["episode"],policy=j["policy"],seed=j["seed"],prefix=a,queries=q["queries"],scores=q["sequence_scores"],native_candidate_actions=q["physics_candidate_actions"],latent_transitions=q["future_latent_transitions"],episode_cpu_seconds=q["cpu_seconds"]))
save_csv("continuation_costs.csv",resource_rows)

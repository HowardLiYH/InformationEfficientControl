"""Paired source sensitivities; every subset follows the frozen role assignments."""
import csv,gzip,json
from collections import Counter
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from analyse import boot
from pathlib import Path
d=json.load(gzip.open("outcomes.json.gz","rt"));r=d["records"];s=json.load(open("summary.json"))
e=list(csv.DictReader(open("episode_comparisons.csv")));c=[x for x in csv.DictReader(open("contexts.csv")) if x["role"]=="evaluation" and x["status"]=="active"]
b=list(csv.DictReader(open("broad_sources.csv")));z={}
rng=np.random.default_rng(20261203)
def bootstrap_strata(b):
    means=np.zeros(10000)
    for label in ("published","extended"):
        a=np.array([float(x["delta"]) for x in b if x["stratum"]==label]);idx=rng.integers(0,len(a),(10000,len(a)))
        means+=len(a)/len(b)*a[idx].mean(1)
    return np.quantile(means,[.025,.975]).tolist()
z["stratified_ci"]=bootstrap_strata(b)
z["source_signs"]={k:sum(np.sign(float(x["delta"]))==i for x in b) for k,i in (("G better",1),("U better",-1),("tied",0))}
z["physical"]={};z["controls"]={};z["alignment"]={}
for pol in ("G","GW","FN","FE"):
    ct=Counter();names=set();witness=set()
    for k,row in r.items():
        j=row["job"];v=row["result"]
        if row["supplemental"] or j["kind"]!="continuation" or j["policy"]!=pol or not "outcomes" in v:continue
        ep=j["episode"];pool=d["pools"][f"e{ep}-pool"]
        if not any(str(ep)==x["source"] for x in c):continue
        base=r[f"e{ep}-Q-U-{j['seed']}"]["result"]["outcomes"];seen=set()
        for a,out in v["outcomes"].items():
            canon=out["canonical"]
            if canon in seen: continue
            seen.add(canon);names.add(ep)
            x,y=out["native_success"],base[a]["native_success"]
            ct["both" if x and y else "policy_only" if x else "U_only" if y else "neither"]+=1
            if x and not y:witness.add(ep)
    z["physical"][pol]=dict(sources=len(names),**ct,rescue_sources=sorted(witness))
for k,rows in s["arms"].items():
    v=[x for x in e if x["arm"]==k]
    z["controls"][k]=dict(min_mean=float(np.mean([float(x["minimum"]) for x in v])),term_mean=float(np.mean([float(x["terminal"]) for x in v])),hits_by_50=sum(0<int(x["first"] or 201)<=50 for x in v),hits_by_100=sum(int(x["first"] or 201)<=100 for x in v))
pools=[d["pools"]["e"+x["source"]+"-pool"] for x in c]
for target in ("predicted_scores","realized_ngc","native_terminal_margin"):
    z["alignment"][target]=dict(U_global_min=sum(p[target][p["choices"]["U"]]==min(p[target]) for p in pools))
z["margin_under_one_pools"]=sum(min(p["native_terminal_margin"])<1 for p in pools)
z["all_zero_estimation_sources"]=sum(max(r["e"+x["source"]+"-selection"]["result"]["estimation_means"].values())==0 for x in c)
z["supplemental"]=[dict(job=k,absorbed=v["result"].get("absorbed_before_context",False),outcomes={a:q["native_success"] for a,q in v["result"].get("outcomes",{}).items()}) for k,v in r.items() if v["supplemental"]]
Path("diagnostics.json").write_text(json.dumps(z,indent=2,default=int)+"\n")
plt.rcParams.update({"font.size":9,"axes.spines.top":False,"axes.spines.right":False,"pdf.fonttype":42})
fig,ax=plt.subplots(figsize=(7,3.3),layout="constrained")
order=sorted(c,key=lambda x:(float(x["delta"]),int(x["source"])))
ix=np.arange(len(c));ax.axhline(0,color=".6",lw=.8);ax.plot(ix,[100*float(x["regret"]) for x in order],"s",markerfacecolor="white",markeredgecolor="#be6a27",label="Estimation-bank gain")
ax.plot(ix,[100*float(x["delta"]) for x in order],"o",color="#14647a",ms=4,label="Fresh-bank paired effect");ax.set_xticks(ix,[x["source"] for x in order],rotation=65,fontsize=7);ax.set_ylabel("Success difference (percentage points)");ax.set_xlabel("Active evaluation source (16 streams per bank)");ax.legend(frameon=False,loc="upper left");fig.savefig("source_effects.pdf");plt.close(fig)
fig,ax=plt.subplots(figsize=(6.3,3.4),layout="constrained")
for arm,color in (("G","#167b81"),("U","#8b4b39")):
    v=[int(x["first"] or 201) for x in e if x["arm"]==arm]
    t=np.arange(201);ax.step(t,[np.mean(np.array(v)<=i)*100 for i in t],where="post",label=arm,color=color,lw=2)
ax.set(xlim=(0,200),ylim=(0,36),xlabel="Native actions executed",ylabel="Cumulative native completion (%)");ax.legend(frameon=False);fig.savefig("first_hit.pdf");plt.close(fig)

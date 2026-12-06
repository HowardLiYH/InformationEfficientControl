"""Reconstruct source-paired effects and finite-cohort intervals from compact audited records."""
import csv, gzip, json, sys
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np
from scipy.stats import beta
from itertools import combinations
from statistics import median

def cp(k,n,alpha):
    return (0 if k==0 else beta.ppf(alpha/2,k,n-k+1),1 if k==n else beta.ppf(1-alpha/2,k+1,n-k))
def boot(values):
    a=np.asarray(values)
    idx=np.random.default_rng(20261203).integers(0,len(a),(10000,len(a)))
    return np.quantile(a[idx].mean(1),[.025,.975]).tolist()
def save_csv(name,rows):
    with open(name,"w") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(rows)
def hit(r): return int(r["native_success"])
def measure(v,key): return float(np.mean([x[key] for x in v]))
def main():
    d=json.load(gzip.open("outcomes.json.gz","rt")); src=d["sources"]; allrows=d["records"]
    rows={k:v for k,v in allrows.items() if not v["supplemental"]}
    assert len(rows)==1656
    ep_rows=[]; broad=[]; arms=defaultdict(list); sources=defaultdict(list)
    for k,v in rows.items():
        j=v["job"];r=v["result"]
        if j["kind"]!="episode":continue
        ep=j["episode"];name=k.split("-",1)[1].rsplit("-",1)[0];st="published" if src[str(ep)]["original_pair_id"] is not None else "extended"
        if r.get("structurally_ineligible"):continue
        base=rows[f"e{ep}-U-{j['seed']}"]["result"]
        entry=dict(source=ep,seed=j["seed"],stratum=st,arm=name,hit=hit(r),first=r["first_hit"],actions=r["actions"],U_hit=hit(base),cpu=r["cpu_seconds"],queries=r["queries"],scores=r["sequence_scores"],transitions=r["future_latent_transitions"],minimum=r["minimum_margin"],terminal=r["terminal_margin"])
        ep_rows.append(entry);arms[name].append(entry)
        if name=="G":sources[ep].append(entry)
    for ep,pair in sources.items():
        assert len(pair)==2
        broad.append(dict(source=ep,stratum=pair[0]["stratum"],U=measure(pair,"U_hit"),G=measure(pair,"hit"),delta=measure(pair,"hit")-measure(pair,"U_hit")))
    save_csv("episode_comparisons.csv",ep_rows);save_csv("broad_sources.csv",broad)
    def ab_summary(group):
        hits=[r for r in group if r["hit"]];deltas=defaultdict(list)
        for r in group:deltas[r["source"]].append(r["hit"]-r["U_hit"])
        vals=[np.mean(v) for v in deltas.values()]
        return dict(sources=len(vals),runs=len(group),hits=len(hits),U=sum(r["U_hit"] for r in group),won=sum(r["hit"]>r["U_hit"] for r in group),lost=sum(r["hit"]<r["U_hit"] for r in group),delta=np.mean(vals),ci=boot(vals),median_first=median([r["first"] for r in hits]) if hits else None,mean_actions=measure(group,"actions"),mean_cpu=measure(group,"cpu"),mean_scores=measure(group,"scores"),mean_transitions=measure(group,"transitions"),mean_queries=measure(group,"queries"))
    summary=dict(arms={n:ab_summary(v) for n,v in arms.items()},strata={},roles={},policies={},rank={},exposure={})
    for st in ("published","extended"):
        summary["strata"][st]={n:ab_summary([r for r in arms[n] if r["stratum"]==st]) for n in ("U","G")}
    for label in set(r["prior_recipe"] for r in src.values()):
        summary["exposure"][label]=sum(src[str(r["source"])]["prior_recipe"]==label for r in broad)
    contexts=[];values=[]; cont=[];ranks=[]
    for k,v in rows.items():
        j=v["job"];role=j.get("role");ep=j["episode"]
        if j["kind"]!="pool":continue
        pool=d["pools"].get(k)
        if pool is None:
            contexts.append(dict(source=ep,role=role,status="absorbed" if v["result"].get("absorbed_before_context") else "ineligible"));continue
        ordered=list(dict.fromkeys(pool["canonical"][x] for x in "UGEJ"))
        suffix=[r for r in rows.values() if r["job"]["episode"]==ep and r["job"]["kind"]=="continuation"]
        estimation=sorted([r for r in suffix if r["job"]["policy"]=="U"],key=lambda r:r["job"]["seed"])
        n=len(estimation);expected_n=16 if role=="evaluation" else 8
        assert n==expected_n and [r["job"]["seed"] for r in estimation]==list(range(9000,9000+n))
        def gethits(vs,label): return [hit(r["result"]["outcomes"][label]) for r in vs]
        counts={x:sum(gethits(estimation,x)) for x in ordered}
        sel=max(ordered,key=counts.get)
        assert rows[f"e{ep}-selection"]["result"]["canonical_selected"]==sel
        fresh=sorted([r for r in rows.values() if r["job"]["episode"]==ep and r["job"]["kind"]=="assessment"],key=lambda r:r["job"]["seed"])
        assert [r["job"]["seed"] for r in fresh]==list(range(10000,10000+n))
        c=np.array(gethits(fresh,sel));u=np.array(gethits(fresh,"U"))
        obs=dict(source=ep,role=role,status="active",unique=len(ordered),n=n,selected=sel,ties=sum(h==max(counts.values()) for h in counts.values()),chosen_hits=int(c.sum()),reference_hits=int(u.sum()),wins=int(sum(c>u)),losses=int(sum(c<u)),regret=(max(counts.values())-counts["U"])/n,delta=float((c-u).mean()))
        intervals={x:cp(t,n,.05/((24 if role=="evaluation" else 4)*4)) for x,t in counts.items()}
        lo,hi=intervals["U"];obs["regret_lo"]=max([0]+[a-hi for x,(a,b) in intervals.items() if x!="U"]);obs["regret_hi"]=max([0]+[b-lo for x,(a,b) in intervals.items() if x!="U"]);contexts.append(obs)
        for x,t in counts.items():
            idx=pool["choices"][x];ml,mh=cp(t,n,.05)
            values.append(dict(source=ep,role=role,label=x,hits=t,n=n,lo=ml,hi=mh,sim_lo=intervals[x][0],sim_hi=intervals[x][1],vsU_wins=sum(a>b for a,b in zip(gethits(estimation,x),gethits(estimation,"U"))),vsU_losses=sum(a<b for a,b in zip(gethits(estimation,x),gethits(estimation,"U"))),**{key:pool[key][idx] for key in ("predicted_scores","realized_ngc","native_terminal_margin")}))
        for key in ("predicted_scores","realized_ngc","native_terminal_margin"):
            pairs=Counter()
            for x,y in combinations(ordered,2):
                prod=(counts[x]-counts[y])*(pool[key][pool["choices"][y]]-pool[key][pool["choices"][x]])
                pairs["agree" if prod>0 else "reverse" if prod<0 else "tie"]+=1
            ranks.append(dict(source=ep,role=role,metric=key,**{z:pairs[z] for z in ("agree","reverse","tie")}))
        for row in suffix:
            policy=row["job"]["policy"];r=row["result"]
            for x in dict.fromkeys(pool["canonical"][a] for a in r["outcomes"]):
                ob=next(q for q in r["outcomes"].values() if q["canonical"]==x)
                cont.append(dict(source=ep,role=role,policy=policy,label=x,seed=row["job"]["seed"],hit=hit(ob),first=ob["first_hit"],queries=ob["queries"],native_min=ob["minimum_margin_after_prefix"]))
    save_csv("prefix_values.csv",values);save_csv("policy_outcomes.csv",cont);save_csv("pair_order.csv",ranks)
    with open("contexts.csv","w") as f:
        w=csv.DictWriter(f,fieldnames=list(next(x for x in contexts if x["status"]=="active")),lineterminator="\n");w.writeheader();w.writerows(contexts)
    for role in ("evaluation","development"):
        allc=[x for x in contexts if x["role"]==role];ac=[x for x in allc if x["status"]=="active"];N=len(ac)
        bounds=[]
        for x in ac:
            n=x["n"];l,h=cp(x["chosen_hits"],n,.05/(2*N));a,b=cp(x["reference_hits"],n,.05/(2*N))
            bounds.append([l-b,h-a] if x["selected"]!="U" else [0,0])
        summary["roles"][role]=dict(status=dict(Counter(x["status"] for x in allc)),N=N,unique=sum(x["unique"] for x in ac),chosen=dict(Counter(x["selected"] for x in ac)),tied=sum(x["ties"]>1 for x in ac),regret=measure(ac,"regret"),regret_ci=[measure(ac,s) for s in ("regret_lo","regret_hi")],delta=measure(ac,"delta"),fresh_ci=np.mean(bounds,0).tolist(),source_ci=boot([x["delta"] for x in ac]),positive=sum(x["delta"]>0 for x in ac),negative=sum(x["delta"]<0 for x in ac),counts={s:sum(x[s] for x in ac) for s in ("chosen_hits","reference_hits","wins","losses","n")})
        summary["rank"][role]={key:{s:sum(r[s] for r in ranks if r["metric"]==key and r["role"]==role) for s in ("agree","reverse","tie")} for key in ("predicted_scores","realized_ngc","native_terminal_margin")}
        for pol in ("U","G","FN","FE","GW"):
            runs=[x for x in cont if x["role"]==role and x["policy"]==pol]
            if not runs:continue
            summary["policies"][role+pol]=dict(sources=len(set(r["source"] for r in runs)),runs=len(runs),hits=sum(r["hit"] for r in runs),with_hit=len(set(r["source"] for r in runs if r["hit"])),suffix_hits=sum(r["hit"] and r["queries"]>0 for r in runs))
    Path("summary.json").write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n")
if __name__=="__main__": main()

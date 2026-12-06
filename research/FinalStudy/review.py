"""Independently check analytical tables via seed-keyed joins and exact tail inversion."""
from pathlib import Path
import json,gzip,csv,hashlib,math
from collections import defaultdict
from statistics import mean
from itertools import combinations
import numpy as np
from scipy.stats import beta
d=json.load(gzip.open("outcomes.json.gz","rt"));r=d["records"];s=json.load(open("summary.json"))
ctx=list(csv.DictReader(open("contexts.csv")))
def exact(k,n,a):
    def root(lo,hi,lower):
        for _ in range(80):
            p=(lo+hi)/2
            tail=sum(math.comb(n,i)*p**i*(1-p)**(n-i) for i in (range(k,n+1) if lower else range(k+1)))
            if (tail < a/2) if lower else (tail > a/2):lo=p
            else:hi=p
        return (lo+hi)/2
    return [root(0,1,True) if k else 0, root(0,1,False) if k<n else 1]
for role in ("evaluation","development"):
    active=[q for q in ctx if q["role"]==role and q["status"]=="active"]
    banks=[]; bounds=[]; empirical=[]; pair_gains=[]; qrows=[]
    for t in active:
        ep=int(t["source"]);n=int(t["n"]);pool=d["pools"][f"e{ep}-pool"]
        def get(k):return r[k]["result"]["outcomes"]
        chosen=max("UGEJ",key=lambda a:sum(get(f"e{ep}-Q-U-{i}")[a]["native_success"] for i in range(9000,9000+n)))
        assert chosen==t["selected"]
        h={a:sum(get(f"e{ep}-Q-U-{i}")[a]["native_success"] for i in range(9000,9000+n)) for a in "UGEJ"}
        empirical.append((h[chosen]-h["U"])/n)
        rows=[get(f"e{ep}-assessment-{i}") for i in range(10000,10000+n)]
        b=sum(x[chosen]["native_success"] for x in rows);u=sum(x["U"]["native_success"] for x in rows)
        assert (b,u)==(int(t["chosen_hits"]),int(t["reference_hits"]))
        for x in rows:
            assert x[chosen]["history_sha"]==x["U"]["history_sha"]
            assert x[chosen]["prefix_sha"]==pool["prefix_hashes"][chosen]
        lo,hi=exact(b,n,.05/(2*len(active)));l,h=exact(u,n,.05/(2*len(active)))
        bounds.append([0,0] if chosen=="U" else [lo-h,hi-l])
        pair_gains.append((b-u)/n)
    assert np.allclose(np.mean(bounds,axis=0),s["roles"][role]["fresh_ci"],atol=1e-11)
    assert np.isclose(mean(pair_gains),s["roles"][role]["delta"])
    assert np.isclose(mean(empirical),s["roles"][role]["regret"])
broad={j["job"]["episode"] for j in r.values() if j["job"]["kind"]=="episode" and j["job"]["mode"]=="U" and j["job"]["id"].endswith("-U-442")}
assert len(broad)==120
hits=defaultdict(int);dis=defaultdict(int)
for ep in broad:
    for seed in (442,443):
        u,g=[r[f"e{ep}-{a}-{seed}"]["result"] for a in "UG"]
        for label,res in zip("UG",(u,g)):
            assert res["native_success"]==(res["first_hit"] is not None)
            assert res["actions"]==(res["first_hit"] or 200)
            assert sum(x["sequence_scores"] for x in d["queries"][f"e{ep}-{label}-{seed}"])==res["sequence_scores"]
            hits[label]+=res["native_success"]
        dis[int(g["native_success"])-int(u["native_success"])]+=1
assert (hits["G"],hits["U"],dis[1],dis[-1])==(77,48,41,12)
assert len(r)==1661 and sum(x["supplemental"] for x in r.values())==5 and len(d["amendment"]["partial"])==1 and len(d["amendment"]["unstarted"])==42
print("Verified both seed-bank estimands and finite-cohort intervals, history/prefix identities, all 480 broad episodes, their query totals, 120 source pairs and manifest denominators.")

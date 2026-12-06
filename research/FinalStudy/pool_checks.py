"""Descriptive, equal-context comparisons of full replay pools at action 50."""
import json, gzip, csv
from itertools import combinations
import numpy as np
from scipy.stats import spearmanr
from analyse import save_csv
d=json.load(gzip.open("outcomes.json.gz","rt"))
rows=[]
for k,p in d["pools"].items():
    if d["records"][k]["job"]["role"]!="evaluation":continue
    P,E,J=map(np.array,(p["predicted_scores"],p["realized_ngc"],p["native_terminal_margin"]))
    rows.append(dict(source=k.split("-")[0][1:],n=len(J),score_mae=np.mean(abs(P-E)),rho_PE=spearmanr(P,E).statistic,rho_EJ=spearmanr(E,J).statistic,**{f"J_at_{a}":J[i] for a,i in p["choices"].items()},J_at_P=J[np.argmin(P)],minJ=min(J)))
save_csv("replay_pools.csv",rows)
for key in rows[0]:
    if key!="source":print(key,np.nanmedian([r[key] for r in rows]))

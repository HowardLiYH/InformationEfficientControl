"""Independent weighted point fit and loop-based selection verification."""
import json,os
from pathlib import Path
import numpy as np
from native_calibration import select
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_DAC3_RUN_DIR']);base=ROOT/'results/DAC3/01-grouped-native-fit'
a=dict(np.load(base/'calibrators.npz'));d=np.load(base/'development.npz');f,y,g=d['features'],d['terminal_margin'],d['pair'];train=np.isin(g,list(range(8))+[17,18]);x=(f[train]-a['mean'])/a['scale'];group=g[train]
w=np.repeat([1/np.sum(group==ep) for ep in group],16);X=np.c_[x.reshape(-1,28),np.ones(len(w))];Y=y[train].ravel()
# Independently solve augmented weighted least squares with explicit penalty rows.
pen=np.c_[np.eye(28),np.zeros(28)];reference=np.linalg.lstsq(np.r_[np.sqrt(w[:,None])*X,pen],np.r_[np.sqrt(w)*Y,np.zeros(28)],rcond=None)[0]
point_diff=float(np.max(abs(reference-np.r_[a['point'],a['intercept']])));assert point_diff<1e-8
max_bound_diff=0.;covered=0
for feature,truth in zip(f,y):
    chosen,s=select(a,feature,feature[:,0]);xx=(feature-a['mean'])/a['scale'];rel=np.array([sum(v*b for v,b in zip(row,a['relative'])) for row in xx]);U=[]
    for i in range(16):
        terms=[0.]
        for j in range(16):
            if i==j:continue
            delta=xx[i]-xx[j];terms.append(rel[i]-rel[j]+float(a['relative_q'])*np.sqrt(1+delta@a['relative_precision']@delta))
        U.append(max(terms))
    max_bound_diff=max(max_bound_diff,float(np.max(abs(np.array(U)-s['regret_bound']))))
    assert chosen['relative-native']==int(np.argmin(rel)) and chosen['relative-regret-native']==int(np.argmin(U))
    error=(truth[:,None]-truth[None,:])-(rel[:,None]-rel[None,:]);bounds=float(a['relative_q'])*s['pair_scale']
    if np.all(abs(error)<=bounds+1e-9):
        covered+=1;assert all(truth[i]-truth.min()<=U[i]+1e-8 for i in range(16))
assert max_bound_diff<1e-8
report=dict(all_checks_passed=True,point_augmented_least_squares_max_difference=point_diff,loop_regret_bound_max_difference=max_bound_diff,pools_checked=len(f),simultaneously_covered_pools_with_all_action_regret_checked=covered,evaluation_accessed=False,claim='Independent arithmetic on development evidence; not a generalization or originality certificate.')
(OUT/'audit.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))

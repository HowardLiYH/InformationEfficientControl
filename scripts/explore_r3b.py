#!/usr/bin/env python3
"""Fixed-seed rank-one antipodal-cost and C* local-curvature challenges."""
import os,json,time
from pathlib import Path
if 'IEC_R3B_RUN_DIR' not in os.environ:raise SystemExit('Use run_r3b.py')
import numpy as np
from scipy.linalg import solve_discrete_lyapunov
from scipy.optimize import minimize_scalar
from threadpoolctl import threadpool_limits,threadpool_info
from information_efficient_control.regret_geometry import lqr_reference
out=Path(os.environ['IEC_R3B_RUN_DIR'])

def costnum(f,s):
    tau=np.trace(f);delta=np.linalg.det(f)
    den=(1-delta)*((1+delta)**2-tau*tau)
    num=((1+delta)-(1-delta)*tau*tau)*np.trace(s)+(1+delta)*np.trace(s@f@f.T)-2*delta*tau*np.trace(s@f)
    return float(num),float(den)

with threadpool_limits(limits=1):
    (out/'runtime.json').write_text(json.dumps({'threadpools':threadpool_info(),'workers':1,'thread_environment':{x:os.environ[x] for x in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS']}},indent=2)+'\n')
    rng=np.random.default_rng(3022026);rows=[];negative=[];pairs=[];best=(0,None)
    for i in range(4000):
        a=rng.normal(size=(2,2));a*=rng.uniform(.05,.995)/max(abs(np.linalg.eigvals(a)))
        # Similarity shear explores large transient responses while preserving poles.
        shear=np.array([[1.,rng.uniform(-5,5)],[0,1.]])
        a=shear@a@np.linalg.inv(shear)
        p0=solve_discrete_lyapunov(a.T,np.eye(2));j0=float(np.trace(p0))
        b=rng.normal(size=(2,1));k=rng.normal(size=(1,2));e=b@k
        n0,d0=costnum(a,np.eye(2))
        selferr=abs(n0/d0-j0)/max(1,j0)
        if selferr>1e-7:raise ValueError(('cost identity',selferr,a))
        np_,dp=costnum(a+e,np.eye(2)+k.T@k)
        nm,dm=costnum(a-e,np.eye(2)+k.T@k)
        h=.5*((np_-j0*dp)+(nm-j0*dm))
        normalized=h/max(1,j0*np.linalg.norm(e)**2+np.linalg.norm(k)**2)
        rows.append({'index':i,'H':h,'H_normalized':normalized,'cost_identity_relative_error':selferr})
        if normalized<best[0]:best=(normalized,{'A':a.tolist(),'b':b.tolist(),'k':k.tolist(),'H':h})
        if normalized < -1e-8:negative.append(best[1])
        if max(abs(np.linalg.eigvals(a+e)))<1 and max(abs(np.linalg.eigvals(a-e)))<1:
            jp=np_/dp;jm=nm/dm
            if max(jp,jm)<j0-1e-8:pairs.append({'A':a.tolist(),'b':b.tolist(),'k':k.tolist(),'J0':j0,'Jplus':jp,'Jminus':jm})
    result={'trials':len(rows),'negative_H':negative[:20],'negative_H_count':len(negative),'pair_improvements':pairs[:10],'best_negative_normalized_H':best,'rows':rows,'interpretation':'Exploratory floating arithmetic only; H is numerator even coefficient, not yet proved nonnegative.'}
    (out/'rank_one_search.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps({key:result[key] for key in ['trials','negative_H_count','best_negative_normalized_H','pair_improvements']}))

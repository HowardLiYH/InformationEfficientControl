#!/usr/bin/env python3
"""Bounded search for a counterexample to the underactuated zero-gain conjecture.

Finite plant grids guide analysis only. They never certify a continuum guarantee.
"""
import json,os,time
from pathlib import Path
if 'IEC_R3A_RUN_DIR' not in os.environ: raise SystemExit('Use run_r3a.py.')
import numpy as np
from scipy.linalg import solve_discrete_are,solve_discrete_lyapunov
from scipy.optimize import minimize
from threadpoolctl import threadpool_limits,threadpool_info
from information_efficient_control.regret_geometry import lqr_reference

out=Path(os.environ['IEC_R3A_RUN_DIR'])
rows=[]
matrices=[('diagonal',[[.9,0],[0,.2]]),('triangular',[[.8,2.],[0,-.5]]),
 ('rotation',[[0,-.9],[.9,0]]),('sheared_rotation',[[1.6,-4.],[.8,-1.6]]),
 ('coupled',[[.8,2.],[-.3,.2]]),('near_boundary',[[.98,1.],[0,.4]])]
# The sheared rotation is S*(.8 J)*S^-1 for S=[[1,2],[0,1]].
with threadpool_limits(limits=1):
    (out/'runtime.json').write_text(json.dumps({'workers':1,'threadpools':threadpool_info(),
        'thread_environment':{k:os.environ[k] for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS']},
        'scope':'2x2 fixed-plant mathematical counterexample search, no learning or empirical performance claim'},indent=2)+'\n')
    angles=np.arange(96)*2*np.pi/96
    unit=np.stack((np.cos(angles),np.sin(angles)),axis=1)
    for name,aval in matrices:
      a=np.array(aval);p0=solve_discrete_lyapunov(a.T,np.eye(2));j0=float(np.trace(p0))
      for beta in [.2,1.,3.]:
        bs=np.concatenate([np.zeros((1,2)),.5*beta*unit,beta*unit])[:,:,None]
        optimum=np.array([lqr_reference(a,b,np.eye(2),np.eye(1),np.eye(2))[2] for b in bs])
        r0=j0-float(min(optimum))
        calls=[0]
        def objective(v):
          calls[0]+=1
          k=np.asarray(v).reshape(1,2);f=a[None,:,:]+bs@k
          radii=np.max(abs(np.linalg.eigvals(f)),axis=1)
          if max(radii)>=1: return 1e6+1e4*float(max(radii))
          kron=np.einsum('bij,bkl->bikjl',f,f).reshape(-1,4,4)
          w=np.linalg.solve(np.eye(4)[None,:,:]-kron,np.broadcast_to(np.eye(2).ravel(),(len(bs),4))[...,None])[...,0].reshape(-1,2,2)
          cost=np.einsum('ij,bji->b',np.eye(2)+k.T@k,w)
          return float(max(cost-optimum))
        starts=[np.zeros(2)]
        scale=min(.2,float(np.sqrt(max(r0,0)))/3)/(1+beta)
        starts += [scale*np.array(v) for v in [(1,0),(0,1),(1,1),(1,-1)]]
        attempts=[]
        best=(r0,np.zeros(2))
        for start in starts:
          sol=minimize(objective,start,method='Nelder-Mead',options={'maxiter':100,'xatol':1e-7,'fatol':1e-8})
          attempts.append({'start':start.tolist(),'K':sol.x.tolist(),'objective_grid':float(sol.fun),
             'success':bool(sol.success),'message':str(sol.message),'iterations':int(sol.nit)})
          if sol.fun<best[0]:best=(float(sol.fun),sol.x)
        row={'name':name,'A':a.tolist(),'beta':beta,'grid_plants':len(bs),
            'zero_cost':j0,'zero_regret_grid_lower_bound':r0,'best_grid_value':best[0],
            'best_K':best[1].tolist(),'apparent_improvement':r0-best[0],
            'evaluations':calls[0],'attempts':attempts,
            'reference':'Unbalanced DARE with independent residual and Lyapunov cost checks for every plant.',
            'interpretation':'Exploratory grid values only; absence of improvement is not proof, and improvement would require continuum validation.'}
        rows.append(row)
        (out/'search.json').write_text(json.dumps(rows,indent=2,allow_nan=False)+'\n')
        print(json.dumps({k:row[k] for k in ['name','beta','apparent_improvement','best_K','evaluations']}),flush=True)
    print(json.dumps({'completed_cases':len(rows),'max_apparent_improvement':max(r['apparent_improvement'] for r in rows)}))

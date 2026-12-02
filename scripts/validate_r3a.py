#!/usr/bin/env python3
"""Refine fixed apparent counterexamples; continuum claims require separate bounds."""
import json,os
from pathlib import Path
if 'IEC_R3A_RUN_DIR' not in os.environ: raise SystemExit('Use accounting wrapper.')
import numpy as np
from scipy.linalg import solve_discrete_are,solve_discrete_lyapunov
from scipy.optimize import minimize
from threadpoolctl import threadpool_limits
from information_efficient_control.regret_geometry import fixed_cost
out=Path(os.environ['IEC_R3A_RUN_DIR'])
a=np.array([[.8,2.],[0,-.5]])
rows=[]
with threadpool_limits(limits=1):
 p0=solve_discrete_lyapunov(a.T,np.eye(2));j0=float(np.trace(p0))
 for beta,kv in [(.2,[.035,.12]),(1.,[.008,-.011]),(3.,[.0008,-.0033])]:
  k=np.array([kv]);angles=np.arange(2048)*2*np.pi/2048
  def gap(theta,radius,k=k):
   b=beta*radius*np.array([[np.cos(theta)],[np.sin(theta)]])
   p=solve_discrete_are(a,b,np.eye(2),np.eye(1))
   return fixed_cost(a,b,k,np.eye(2),np.eye(1),np.eye(2))-np.trace(p)
  def zero(theta):
   b=beta*np.array([[np.cos(theta)],[np.sin(theta)]])
   return j0-float(np.trace(solve_discrete_are(a,b,np.eye(2),np.eye(1))))
  zg=np.array([zero(t) for t in angles]);zopt=minimize(lambda x:-zero(x[0]),[angles[zg.argmax()]],method='Nelder-Mead',options={'xatol':1e-12,'fatol':1e-12})
  coarse=[(gap(t,r),t,r) for r in [0,.25,.5,.75,1] for t in angles[::4]]
  best=max(coarse);attempts=[]
  for _,theta,radius in sorted(coarse,reverse=True)[:12]:
   res=minimize(lambda x:-gap(x[0],x[1]),[theta,radius],method='Nelder-Mead',bounds=[(-2*np.pi,4*np.pi),(0,1)],options={'maxiter':160,'xatol':1e-10,'fatol':1e-10})
   attempts.append({'theta':float(res.x[0]),'radial_fraction':float(res.x[1]),'gap':float(-res.fun),'success':bool(res.success)})
   if -res.fun>best[0]:best=(-res.fun,*res.x)
  theta=float(zopt.x[0]);s=np.tan(theta/2)
  rational_s=round(float(s)*10000)/10000
  b=beta*np.array([[(1-rational_s*rational_s)/(1+rational_s*rational_s)],[2*rational_s/(1+rational_s*rational_s)]])
  ps=solve_discrete_are(a,b,np.eye(2),np.eye(1));ks=-np.linalg.solve(np.eye(1)+b.T@ps@b,b.T@ps@a)
  row={'A':a.tolist(),'beta':beta,'K_rounded':k.tolist(),'zero_cost':j0,
       'zero_regret_numerical':float(-zopt.fun),'candidate_regret_numerical':float(best[0]),
       'apparent_improvement':float(-zopt.fun-best[0]),'candidate_worst_theta':float(best[1]),
       'candidate_worst_radius_fraction':float(best[2]),'zero_worst_theta':theta,
       'rational_circle_parameter':rational_s,'comparison_B':b.tolist(),'comparison_K':ks.tolist(),
       'attempts':attempts,'status':'Exploratory continuous optimization plus grid, not a universal certificate.'}
  rows.append(row);(out/'refinement.json').write_text(json.dumps(rows,indent=2)+'\n')
  print(json.dumps({key:row[key] for key in ['beta','K_rounded','zero_regret_numerical','candidate_regret_numerical','apparent_improvement','rational_circle_parameter','comparison_K']}),flush=True)

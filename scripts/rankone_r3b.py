#!/usr/bin/env python3
"""Test rank-one convexity and tangential curvature before using either as a proof premise."""
import os,json
from pathlib import Path
if 'IEC_R3B_RUN_DIR' not in os.environ:raise SystemExit('Use run_r3b.py')
import numpy as np
from scipy.linalg import solve_discrete_lyapunov
from threadpoolctl import threadpool_limits
out=Path(os.environ['IEC_R3B_RUN_DIR'])
with threadpool_limits(limits=1):
 rng=np.random.default_rng(902312);negative=[];tangent=[];minc=float('inf');mint=float('inf')
 for i in range(12000):
  a=rng.normal(size=(2,2));a*=rng.uniform(.1,.995)/max(abs(np.linalg.eigvals(a)))
  sh=np.array([[1.,rng.uniform(-4,4)],[0,1.]]);a=sh@a@np.linalg.inv(sh)
  b=rng.normal(size=(2,1));v=rng.normal(size=(1,2));v/=np.linalg.norm(v)
  p=solve_discrete_lyapunov(a.T,np.eye(2));w=solve_discrete_lyapunov(a,np.eye(2))
  g=(b.T@p@a@w).ravel();vt=np.array([[-g[1],g[0]]]);vt/=max(np.linalg.norm(vt),1e-100)
  def curvature(k):
   e=b@k;p1=solve_discrete_lyapunov(a.T,e.T@p@a+a.T@p@e)
   p2=solve_discrete_lyapunov(a.T,2*e.T@p@e+2*e.T@p1@a+2*a.T@p1@e)
   return float(np.trace(p2))
  c,ct=curvature(v),curvature(vt);minc=min(minc,c);mint=min(mint,ct)
  if c< -1e-7:negative.append({'i':i,'A':a.tolist(),'b':b.tolist(),'v':v.tolist(),'curvature':c,'gradient':float(2*g@v.ravel())})
  if ct< -1e-7:tangent.append({'i':i,'A':a.tolist(),'b':b.tolist(),'v':vt.tolist(),'curvature':ct,'gradient':float(2*g@vt.ravel())})
 (out/'curvature.json').write_text(json.dumps({'seed':902312,'trials':12000,'negative_rankone_curvature_count':len(negative),'negative_tangential_curvature_count':len(tangent),'min_curvature':minc,'min_tangential_curvature':mint,'negative_rankone_examples':negative,'negative_tangent_examples':tangent},indent=2)+'\n')
 print(json.dumps({'trials':12000,'negative_rankone':len(negative),'negative_tangent':len(tangent),'first_negative':negative[:1],'first_tangent':tangent[:1],'min_tangential':mint}))

"""Independent DARE/finite-horizon/reference checks for exploratory anomalies."""
import os,json
from pathlib import Path
if 'IEC_R3A_RUN_DIR' not in os.environ: raise SystemExit('Use wrapper.')
import numpy as np
from scipy.linalg import solve_discrete_are,solve_discrete_lyapunov
from threadpoolctl import threadpool_limits
from information_efficient_control.regret_geometry import fixed_cost
out=Path(os.environ['IEC_R3A_RUN_DIR']);rows=[]
with threadpool_limits(limits=1):
 a=np.array([[.8,2.],[0,-.5]]);k=np.array([[.035,.12]])
 for b in [np.array([[.2],[0.]]),np.array([[-.2],[0.]]),np.array([[-.2],[.2*np.sin(np.pi)]]),np.array([[-.05],[.05*np.sin(np.pi)]]),np.array([[.15],[.13]])]:
  f=a+b@k;w=solve_discrete_lyapunov(f,np.eye(2));pk=solve_discrete_lyapunov(f.T,np.eye(2)+k.T@k)
  kron=np.einsum('bij,bkl->bikjl',f[None],f[None]).reshape(1,4,4)
  wb=np.linalg.solve(np.eye(4)[None]-kron,np.eye(2).ravel()[None,:,None])[0,:,0].reshape(2,2)
  refs=[]
  for balanced in [True,False]:
   p=solve_discrete_are(a,b,np.eye(2),np.eye(1),balanced=balanced)
   kp=-np.linalg.solve(np.eye(1)+b.T@p@b,b.T@p@a)
   residual=p-np.eye(2)-a.T@p@a+a.T@p@b@np.linalg.solve(np.eye(1)+b.T@p@b,b.T@p@a)
   refs.append({'balanced':balanced,'P':p.tolist(),'trace':float(np.trace(p)),'residual':float(np.linalg.norm(residual)),
                'gain':kp.tolist(),'direct_cost':fixed_cost(a,b,kp,np.eye(2),np.eye(1),np.eye(2))})
  p=np.zeros((2,2))
  for j in range(200):p=np.eye(2)+a.T@p@a-a.T@p@b@np.linalg.solve(np.eye(1)+b.T@p@b,b.T@p@a)
  rows.append({'B':b.tolist(),'refs':refs,'finite_horizon_200_trace':float(np.trace(p)),
      'candidate_cost_Lyapunov':float(np.trace(pk)),'candidate_cost_covariance':float(np.trace((np.eye(2)+k.T@k)@w)),
      'candidate_cost_batched':float(np.trace((np.eye(2)+k.T@k)@wb))})
 (out/'diagnosis.json').write_text(json.dumps(rows,indent=2)+'\n')
 print(json.dumps(rows,indent=2))

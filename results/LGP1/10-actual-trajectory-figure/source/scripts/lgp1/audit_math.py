"""Independent oracle-form loss/subgradient and small primal-dual QP audit."""
import json,os
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from methods import spoplus,fit,preprocess,weights
OUT=Path(os.environ['IEC_LGP1_RUN_DIR']);rng=np.random.default_rng(73621)
max_loss=max_grad=0.;fixtures=0
for k in (2,3,16):
    for _ in range(40):
        c=rng.normal(size=k);s=rng.normal(size=k);i=int(np.argmin(c));j=int(np.argmin(2*s-c))
        # Original linear oracle on simplex vertices (author solver uses 2s-c).
        vertices=np.eye(k);oracle=lambda v:vertices[int(np.argmin(vertices@v))]
        reference=float(np.max(vertices@(c-2*s))+2*s@oracle(c)-c@oracle(c))
        actual=float(spoplus(s[None],c[None])[0]);max_loss=max(max_loss,abs(reference-actual))
        assert actual+1e-12>=c[np.argmin(s)]-c.min()
        grad=2*(oracle(c)-oracle(2*s-c));numeric=[];eps=1e-6
        for q in range(k):
            e=np.eye(k)[q]*eps;numeric.append((spoplus((s+e)[None],c[None])[0]-spoplus((s-e)[None],c[None])[0])/(2*eps))
        max_grad=max(max_grad,float(np.max(abs(grad-numeric))));fixtures+=1
        assert np.isclose(spoplus((s+5)[None],(c-7)[None])[0],actual)
f=rng.normal(size=(3,4,2));y=rng.normal(size=(3,4));g=np.arange(3);lam=.1
a,rec=fit(f,y,g,'SPO',lam);norm=preprocess(f,y,g);x=(f-norm['mean'])/norm['scale'];c=(y-norm['target_mean'])/norm['target_scale'];w=weights(g)
star=np.argmin(c,1);dx=2*(x-x[np.arange(3),star,None,:]);dc=c-c[np.arange(3),star,None]
D=dx.reshape(-1,2);v=dc.ravel();E=np.repeat(np.eye(3),4,axis=1)
def dual_obj(alpha): return .5/lam*np.sum((D.T@alpha)**2)-v@alpha
def dual_grad(alpha):return D@(D.T@alpha)/lam-v
sol=minimize(dual_obj,np.repeat(w/4,4),jac=dual_grad,method='SLSQP',bounds=[(0,None)]*12,constraints={'type':'eq','fun':lambda z:E@z-w,'jac':lambda z:E},options={'ftol':1e-12,'maxiter':500})
gap=rec['direct_objective']+float(sol.fun)
assert sol.success and -1e-8<=gap<1e-6 and max_loss<1e-10 and max_grad<1e-7
report=dict(all_checks_passed=True,random_fixtures=fixtures,max_oracle_loss_difference=max_loss,max_subgradient_finite_difference_error=max_grad,small_qp_primal_dual_gap=gap,reference='Elmachtoub-Grigas v5 Def3/Prop3; author solver/sgd.jl at4002e9fe94a539c95d1e7520afd4f84d3063adf8, lines110–140',original_julia_executed=False,reference_status='Independently implemented finite-simplex oracle arithmetic matching inspected author gradient; not execution of the Julia package.',claim='Established loss and standard convex duality, not new mathematics.')
(OUT/'audit.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))

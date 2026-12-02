#!/usr/bin/env python3
"""Challenge antipodal improvement on the exact stable ray and C* local curvature."""
import os,json
from pathlib import Path
if 'IEC_R3B_RUN_DIR' not in os.environ:raise SystemExit('Use run_r3b.py')
import numpy as np
from scipy.linalg import solve_discrete_lyapunov
from scipy.optimize import minimize_scalar
from threadpoolctl import threadpool_limits,threadpool_info
from information_efficient_control.regret_geometry import lqr_reference
out=Path(os.environ['IEC_R3B_RUN_DIR'])
def raw(f,s):
    t=np.trace(f);d=np.linalg.det(f);den=(1-d)*((1+d)**2-t*t)
    num=((1+d)-(1-d)*t*t)*np.trace(s)+(1+d)*np.trace(s@f@f.T)-2*d*t*np.trace(s@f)
    return float(num),float(den)
def exact_ray(a,b,k):
    tr=np.trace(a);d=np.linalg.det(a);adj=np.array([[a[1,1],-a[0,1]],[-a[1,0],a[0,0]]])
    constants=np.array([1-d,1-tr+d,1+tr+d]);coeff=np.array([float((k@adj@b)[0,0]),float((k@(adj-np.eye(2))@b)[0,0]),float((k@(adj+np.eye(2))@b)[0,0])])
    return float(min(constants/np.maximum(abs(coeff),1e-100)))
with threadpool_limits(limits=1):
    rng=np.random.default_rng(3322026);pairrows=[];pairs=[];localrows=[]
    for i in range(6000):
        a=rng.normal(size=(2,2));a*=rng.uniform(.1,.99)/max(abs(np.linalg.eigvals(a)))
        sh=np.array([[1.,rng.uniform(-3,3)],[0,1.]]);a=sh@a@np.linalg.inv(sh)
        b=rng.normal(size=(2,1));p0=solve_discrete_lyapunov(a.T,np.eye(2));w0=solve_discrete_lyapunov(a,np.eye(2));j0=float(np.trace(p0))
        gradient=(b.T@p0@a@w0).ravel()
        k=np.array([[-gradient[1],gradient[0]]]) if i%2 else rng.normal(size=(1,2))
        if np.linalg.norm(k)<1e-14:continue
        k/=np.linalg.norm(k);bound=exact_ray(a,b,k);k*=.8*bound
        def terms(t):
            f=a+t*b@k;n,d=raw(f,np.eye(2)+t*t*k.T@k)
            return n-j0*d
        # Cubic coefficients from symmetric points; exact polynomial degree is proved in analysis.
        plus,minus=terms(1),terms(-1);half,nhalf=terms(.5),terms(-.5)
        h=(plus+minus)/2;c=((plus-minus)/2-(half-nhalf))/0.75;l=(plus-minus)/2-c
        limit=1.25
        candidates=[.001,.1,.5,.9,1.0,1.2,1.249]
        if abs(c)>1e-16:
            candidates.append(min(1.249,np.sqrt(abs(l/c))))
        best=0.;bestt=0.
        for t in candidates:
            jp=raw(a+t*b@k,np.eye(2)+t*t*k.T@k);jm=raw(a-t*b@k,np.eye(2)+t*t*k.T@k)
            improve=j0-max(jp[0]/jp[1],jm[0]/jm[1])
            if improve>best:best,bestt=float(improve),float(t)
        if best>1e-7*max(1,j0):pairs.append({'i':i,'A':a.tolist(),'b':b.tolist(),'k':(bestt*k).tolist(),'J0':j0,'improvement':best})
        pairrows.append({'i':i,'gradient_orthogonal':bool(i%2),'best_improvement':best,'H':h,'L':l,'C':c,'J0':j0})
    (out/'pair_search.json').write_text(json.dumps({'trials':len(pairrows),'candidates':pairs,'rows':pairrows},indent=2)+'\n')
    print(json.dumps({'pair_trials':len(pairrows),'pair_candidate_count':len(pairs),'first_candidates':pairs[:3]}),flush=True)
    # Curvature of the active-boundary envelope at zero, not a global certificate.
    for i in range(90):
        a=rng.normal(size=(2,2));a*=rng.uniform(.2,.98)/max(abs(np.linalg.eigvals(a)))
        sh=np.array([[1.,rng.uniform(-3,3)],[0,1.]]);a=sh@a@np.linalg.inv(sh)
        p0=solve_discrete_lyapunov(a.T,np.eye(2));w0=solve_discrete_lyapunov(a,np.eye(2))
        for beta in [.1,1.,10.]:
            def oracle(angle):
                b=beta*np.array([[np.cos(angle)],[np.sin(angle)]])
                return lqr_reference(a,b,np.eye(2),np.eye(1),np.eye(2))[2]
            angles=np.arange(48)*np.pi/48;values=np.array([oracle(t) for t in angles]);idx=int(np.argmin(values));th=angles[idx]
            sol=minimize_scalar(oracle,bounds=(th-np.pi/48,th+np.pi/48),method='bounded',options={'xatol':1e-11})
            th=sol.x;b=beta*np.array([[np.cos(th)],[np.sin(th)]]);db=beta*np.array([[-np.sin(th)],[np.cos(th)]])
            g=(b.T@p0@a@w0).ravel();v=np.array([[-g[1],g[0]]]);v/=max(np.linalg.norm(v),1e-100)
            e=b@v;p1=solve_discrete_lyapunov(a.T,e.T@p0@a+a.T@p0@e)
            p2=solve_discrete_lyapunov(a.T,2*v.T@v+2*e.T@p0@e+2*e.T@p1@a+2*a.T@p1@e)
            cross=2*float((db.T@p0@a@w0@v.T)[0,0]);h=1e-4
            curv=(oracle(th+h)+oracle(th-h)-2*oracle(th))/(h*h)
            env=float(np.trace(p2)+cross*cross/curv) if curv>1e-8 else None
            row={'index':i,'A':a.tolist(),'beta':beta,'theta':float(th),'oracle':float(sol.fun),'oracle_angular_curvature':float(curv),'fixed_plant_curvature':float(np.trace(p2)),'mixed_derivative':cross,'envelope_curvature_estimate':env,'direction':v.tolist(),'scope':'Local floating diagnostic; active global optimality and curvature signs not rigorously certified.'}
            localrows.append(row)
            (out/'local_curvature.json').write_text(json.dumps(localrows,indent=2,allow_nan=False)+'\n')
    print(json.dumps({'local_cases':len(localrows),'negative_envelope':[r for r in localrows if r['envelope_curvature_estimate'] is not None and r['envelope_curvature_estimate']<0]}),flush=True)
    (out/'runtime.json').write_text(json.dumps({'workers':1,'threadpools':threadpool_info(),'seed':3322026,'configured_threads':1},indent=2)+'\n')

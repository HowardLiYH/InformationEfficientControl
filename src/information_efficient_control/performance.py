"""Established exact satisfactory-LQR and noisy common-storage H2 certificates.

Sources: book ed.1 Cor.7.15; arXiv:2006.00870v2 Thm17/Remark18.
S is a STATE storage matrix; Y=S^{-1}. Numerical candidates are not formal proofs.
"""
from __future__ import annotations
import cvxpy as cp
import numpy as np
from scipy.linalg import solve_discrete_lyapunov, solve_discrete_are
from .certificates import (data, matrix, symmetric, mineig, exact_consistency,
                           noisy_data_matrix, pi_audit, _solve)


def output_factors(q, r):
    q, r = symmetric(q), symmetric(r)
    ev, v = np.linalg.eigh(q)
    if ev.min() < -1e-12 or mineig(r) <= 0:
        raise ValueError('Require Q positive semidefinite and R positive definite.')
    qroot = (v*np.sqrt(np.maximum(ev,0)))@v.T
    er, vr = np.linalg.eigh(r)
    rroot = (vr*np.sqrt(er))@vr.T
    n, m = len(q), len(r)
    return np.vstack((qroot,np.zeros((m,n)))), np.vstack((np.zeros((n,m)),rroot))


def cost_evaluation(f, k, q, r, x0=None):
    f, k, q, r = matrix(f), matrix(k), symmetric(q), symmetric(r)
    n = len(q)
    if f.shape != (n,n) or k.shape != (len(r),n):
        raise ValueError('Cost dimensions disagree.')
    output_factors(q,r)
    radius = float(max(abs(np.linalg.eigvals(f))))
    if radius >= 1:
        raise ValueError('Stable infinite-horizon evaluation requires Schur F.')
    qk = q+k.T@r@k
    s = solve_discrete_lyapunov(f.T,qk)
    result = {'S_cost':s.tolist(),'spectral_radius':radius,
              'lyapunov_equation_residual':float(np.linalg.norm(s-f.T@s@f-qk)),
              'trace_cost':float(np.trace(s))}
    if x0 is not None:
        x = np.asarray(x0,dtype=float).reshape(n)
        result['initial_cost'] = float(x@s@x)
    return result


def known_plant_lqr(a,b,q,r,x0):
    a,b,q,r = matrix(a),matrix(b),symmetric(q),symmetric(r)
    output_factors(q,r)
    s = solve_discrete_are(a,b,q,r)
    k = -np.linalg.solve(r+b.T@s@b,b.T@s@a)
    result = cost_evaluation(a+b@k,k,q,r,x0)
    result.update({'K_opt':k.tolist(),'S_dare':s.tolist(),
        'DARE_residual':float(np.linalg.norm(s-q-a.T@s@a+a.T@s@b@np.linalg.solve(r+b.T@s@b,b.T@s@a)))})
    return result


def solve_exact_performance(xm,xp,u,q,r,x0,gamma,solver='CLARABEL',
                            tolerance=1e-9,margin=1e-6,max_iterations=200):
    xm,xp,u = data(xm,xp,u)
    exact_consistency(xm,xp,u)
    n,t = xm.shape
    q,r = symmetric(q),symmetric(r)
    if q.shape!=(n,n) or r.shape!=(len(u),len(u)) or gamma<=0 or margin<=0:
        raise ValueError('Invalid weights, threshold or margin.')
    x = np.asarray(x0,dtype=float).reshape(n,1)
    c,d = output_factors(q,r)
    z = c@xm+d@u
    p = len(c)
    y,theta,tau = cp.Variable((n,n),symmetric=True),cp.Variable((t,n)),cp.Variable()
    lmi = cp.bmat([[y,theta.T@xp.T,theta.T@z.T],
                   [xp@theta,y,np.zeros((n,p))],
                   [z@theta,np.zeros((p,n)),np.eye(p)]])
    initial = cp.bmat([[np.array([[gamma]]),x.T],[x,y]])
    problem = cp.Problem(cp.Maximize(tau),[xm@theta==y,y>>tau*np.eye(n),
        lmi>>tau*np.eye(2*n+p),initial>>tau*np.eye(n+1),tau>=margin,tau<=1])
    result = _solve(problem,solver,tolerance,max_iterations)
    result.update({'theorem':'Book ed.1 Corollary 7.15','gamma':gamma,'x0':x.ravel().tolist(),
        'requested_margin':margin,'stacked_rank':int(np.linalg.matrix_rank(np.vstack((xm,u)))),
        'classification':'indeterminate','formal_certificate':False})
    if result['raw_status']=='infeasible': result['classification']='infeasible_at_requested_margin'
    if y.value is None or theta.value is None: return result
    yv,tv = y.value,theta.value
    block=np.block([[yv,tv.T@xp.T,tv.T@z.T],[xp@tv,yv,np.zeros((n,p))],
                    [z@tv,np.zeros((p,n)),np.eye(p)]])
    initialv=np.block([[np.array([[gamma]]),x.T],[x,yv]])
    result.update({'Y':yv.tolist(),'Theta':tv.tolist(),'tau':float(tau.value),
        'Y_min_eigenvalue':mineig(yv),'Y_condition':float(np.linalg.cond(yv)),
        'LMI_min_eigenvalue':mineig(block),'initial_LMI_min_eigenvalue':mineig(initialv),
        'data_equality_residual':float(np.linalg.norm(xm@tv-yv))})
    if mineig(yv)<=0: return result
    s=np.linalg.solve(yv,np.eye(n)); g=np.linalg.solve(yv.T,tv.T).T
    k=u@g; f=xp@g
    storage=s-f.T@s@f-q-k.T@r@k
    initial_upper=float((x.T@s@x).item())
    result.update({'S_storage':s.tolist(),'G':g.tolist(),'K':k.tolist(),'F':f.tolist(),
        'right_inverse_residual':float(np.linalg.norm(xm@g-np.eye(n))),
        'gain_recovery_residual':float(np.linalg.norm(k@yv-u@tv)),
        'storage_min_eigenvalue':mineig(storage),'initial_cost_upper':initial_upper})
    try: result['direct_cost']=cost_evaluation(f,k,q,r,x)
    except ValueError as exc: result['cost_evaluation_error']=str(exc)
    tol=max(1e-8,20*tolerance)
    if (result['raw_status']=='optimal' and result['LMI_min_eigenvalue']>margin/2
        and result['initial_LMI_min_eigenvalue']>margin/2 and mineig(storage)>0
        and result['right_inverse_residual']<=tol and initial_upper<gamma
        and 'direct_cost' in result and result['direct_cost']['initial_cost']<gamma):
        result['classification']='numerically_accepted_candidate'
    return result


def h2_block(y,l,beta,alpha,ndata,c,d):
    """Independent NumPy assembly of the published five-block H2 LMI."""
    y,l = symmetric(y),matrix(l)
    n,m,p = len(y),len(l),len(c)
    o=c@y+d@l
    out=np.zeros((3*n+m+p,3*n+m+p))
    i,j,k,h,z=slice(0,n),slice(n,2*n),slice(2*n,2*n+m),slice(2*n+m,3*n+m),slice(3*n+m,3*n+m+p)
    out[i,i]=y-beta*np.eye(n)
    out[j,h]=y;out[h,j]=y
    out[k,h]=l;out[h,k]=l.T
    out[h,h]=y;out[h,z]=o.T;out[z,h]=o;out[z,z]=np.eye(p)
    out[:2*n+m,:2*n+m]-=alpha*ndata
    return out


def solve_noisy_h2(xm,xp,u,phi,c,d,gamma_squared,e=None,solver='CLARABEL',
                    tolerance=1e-9,margin=1e-6,max_iterations=200,fixed_zero_gain=False):
    xm,xp,u = data(xm,xp,u)
    n,m = len(xm),len(u)
    c,d = matrix(c),matrix(d)
    p=len(c)
    e=np.eye(n) if e is None else matrix(e)
    if c.shape[1]!=n or d.shape!=(p,m) or e.shape[0]!=n or gamma_squared<=0 or margin<=0:
        raise ValueError('Invalid performance dimensions or threshold.')
    phi=symmetric(phi)
    if phi.shape!=(n+xm.shape[1],n+xm.shape[1]) or mineig(-phi[n:,n:])<=0:
        raise ValueError('Original Theorem 17 requires negative definite Phi22 (Assumption 1).')
    ne=e.shape[1]
    ndata=noisy_data_matrix(xm,xp,u,phi)
    checks={'Phi':pi_audit(phi,n),'N':pi_audit(ndata,n)}
    if not all(v['valid_at_tolerance'] for v in checks.values()):
        raise ValueError('Numerical Pi/data-consistency check failed.')
    # Deliberately reproduce the original theorem's stated necessity contract.
    if not checks['N']['generalized_slater_at_tolerance']:
        raise ValueError('Outside selected original Theorem 17 generalized-Slater necessity contract.')
    y,l,z=cp.Variable((n,n),symmetric=True),cp.Variable((m,n)),cp.Variable((ne,ne),symmetric=True)
    alpha,beta,tau=cp.Variable(),cp.Variable(),cp.Variable()
    o=c@y+d@l
    nn,nm,np_=np.zeros((n,n)),np.zeros((n,m)),np.zeros((n,p))
    mn,mm,mp=np.zeros((m,n)),np.zeros((m,m)),np.zeros((m,p))
    block=cp.bmat([[y-beta*np.eye(n),nn,nm,nn,np_],
       [nn,nn,nm,y,np_],[mn,mn,mm,l,mp],
       [nn,y,l.T,y,o.T],[np_.T,np_.T,mp.T,o,np.eye(p)]])
    embed=np.zeros((3*n+m+p,3*n+m+p));embed[:2*n+m,:2*n+m]=ndata
    h=cp.bmat([[y,o.T],[o,np.eye(p)]])
    zblock=cp.bmat([[z,e.T],[e,y]])
    constraints=[y>>tau*np.eye(n),h>>tau*np.eye(n+p),block-alpha*embed>>0,
                 zblock>>0,cp.trace(z)<=gamma_squared-tau,
                 alpha>=0,beta>=tau,tau>=margin,tau<=1]
    if fixed_zero_gain: constraints.append(l==0)
    problem=cp.Problem(cp.Maximize(tau),constraints)
    result=_solve(problem,solver,tolerance,max_iterations)
    result.update({'theorem':'2006.00870v2 Theorem 17 and Remark 18',
        'gamma_squared':gamma_squared,'E':e.tolist(),'Pi_checks':checks,
        'requested_margin':margin,'fixed_zero_gain':fixed_zero_gain,
        'classification':'indeterminate','formal_certificate':False})
    if result['raw_status']=='infeasible': result['classification']='infeasible_at_requested_margin'
    if y.value is None or l.value is None or z.value is None: return result
    yv,lv,zv,av,bv=y.value,l.value,z.value,float(alpha.value),float(beta.value)
    ov=c@yv+d@lv
    blockv=h2_block(yv,lv,bv,av,ndata,c,d)
    hv=np.block([[yv,ov.T],[ov,np.eye(p)]])
    zbv=np.block([[zv,e.T],[e,yv]])
    scale=max(1.,float(np.linalg.norm(blockv,2)))
    result.update({'Y':yv.tolist(),'L':lv.tolist(),'Z':zv.tolist(),'alpha':av,'beta':bv,
        'tau':float(tau.value),'Y_min_eigenvalue':mineig(yv),'Y_condition':float(np.linalg.cond(yv)),
        'LMI_min_eigenvalue':mineig(blockv),'LMI_scale':scale,
        'output_block_min_eigenvalue':mineig(hv),'trace_block_min_eigenvalue':mineig(zbv),
        'trace_Z':float(np.trace(zv)),'trace_gap':float(gamma_squared-np.trace(zv))})
    if mineig(yv)<=0: return result
    s=np.linalg.solve(yv,np.eye(n)); k=np.linalg.solve(yv,lv.T).T
    g=yv-ov.T@ov
    result.update({'S_storage':s.tolist(),'K':k.tolist(),
        'gain_recovery_residual':float(np.linalg.norm(k@yv-lv)),
        'storage_performance_upper':float(np.trace(e.T@s@e)),
        'G_min_eigenvalue':mineig(g)})
    if mineig(g)<=0: return result
    hstack=np.vstack((yv,lv))
    bigm=np.zeros_like(ndata);bigm[:n,:n]=yv;bigm[n:,n:]=-hstack@np.linalg.solve(g,hstack.T)
    residual=bigm-av*ndata;residual[:n,:n]-=bv*np.eye(n)
    result['schur_min_eigenvalue']=mineig(residual)
    residualscale=max(1.,float(np.linalg.norm(residual,2)))
    tol=max(1e-8,20*tolerance)
    if (result['raw_status']=='optimal' and av>=-tol and bv>margin/2
        and mineig(hv)>margin/2 and mineig(yv)>margin/2
        and mineig(blockv)>=-tol*scale and mineig(zbv)>=-tol*max(1.,np.linalg.norm(zbv,2))
        and mineig(residual)>=-tol*residualscale and result['trace_gap']>margin/2
        and result['storage_performance_upper']<gamma_squared
        and result['gain_recovery_residual']<=tol):
        result['classification']='numerically_accepted_candidate'
    return result


def uniform_storage_bound(xm,xp,u,radius,s,k,q,r):
    """Independent sufficient bound for square invertible E_data and ||W||2<=radius."""
    xm,xp,u=data(xm,xp,u)
    s,k,q,r=symmetric(s),matrix(k),symmetric(q),symmetric(r)
    h=np.vstack((np.eye(len(xm)),k))
    eh=np.linalg.solve(np.vstack((xm,u)),h)
    f=xp@eh
    delta=float(radius*np.linalg.norm(eh,2))
    nominal=mineig(s-f.T@s@f-q-k.T@r@k)
    loss=float(2*np.linalg.norm(s@f,2)*delta+np.linalg.norm(s,2)*delta**2)
    return {'nominal_margin':nominal,'uncertainty_loss_upper':loss,
            'uniform_margin_lower':nominal-loss,'trace_storage':float(np.trace(s)),
            'strictly_positive':bool(nominal-loss>0)}

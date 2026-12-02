"""R3A analytical-example utilities, not a controller-learning algorithm.

Exact formulas are proved in mathematics/R3A; floating outputs are checks only.
"""
import numpy as np
from scipy.linalg import solve_discrete_are, solve_discrete_lyapunov


def scalar_value(a,b,q=1.,rho=1.):
    if q<=0 or rho<=0: raise ValueError('Positive weights required.')
    if b==0:
        if abs(a)>=1: raise ValueError('Unstabilizable scalar.')
        return q/(1-a*a)
    h=rho*(1-a*a)-q*b*b
    disc=np.sqrt(h*h+4*b*b*q*rho)
    return 2*q*rho/(h+disc) if h>=0 else (-h+disc)/(2*b*b)


def scalar_gain(a,b,q=1.,rho=1.):
    p=scalar_value(a,b,q,rho)
    return -a*b*p/(rho+b*b*p)


def isotropic_radius(n,m,a,beta,q=1.,rho=1.):
    if min(n,m)<1 or abs(a)>=1 or beta<0: raise ValueError('Invalid contract.')
    p0=q/(1-a*a)
    p=q if np.isinf(beta) else scalar_value(a,beta,q,rho)
    return {'radius':float(min(n,m)*(p0-p)),'zero_cost':float(n*p0),
            'optimistic_comparator':float(min(n,m)*p+(n-min(n,m))*p0),
            'controller':'zero','worst_plant_attained':bool(not np.isinf(beta) or a==0)}


def lqr_reference(a,b,q,r,m0):
    a,b,q,r,m0=map(lambda x:np.asarray(x,dtype=float),(a,b,q,r,m0))
    p=solve_discrete_are(a,b,q,r,balanced=False)
    k=-np.linalg.solve(r+b.T@p@b,b.T@p@a)
    residual=p-q-a.T@p@a+a.T@p@b@np.linalg.solve(r+b.T@p@b,b.T@p@a)
    value=float(np.trace(p@m0))
    direct=fixed_cost(a,b,k,q,r,m0)
    if (np.linalg.norm(residual)>1e-8*max(1.,np.linalg.norm(p))
        or not np.isfinite(direct) or abs(direct-value)>1e-8*max(1.,abs(value))):
        raise ValueError('DARE reference fails residual/direct-cost audit.')
    return p,k,value


def fixed_cost(a,b,k,q,r,m0):
    a,b,k,q,r,m0=map(lambda x:np.asarray(x,dtype=float),(a,b,k,q,r,m0))
    f=a+b@k
    if max(abs(np.linalg.eigvals(f)))>=1: return np.inf
    p=solve_discrete_lyapunov(f.T,q+k.T@r@k)
    return float(np.trace(p@m0))


def psd_sqrt(a):
    eig,v=np.linalg.eigh((a+a.T)/2)
    if eig.min() < -1e-9: raise ValueError('Expected positive semidefinite input.')
    return (v*np.sqrt(np.maximum(eig,0)))@v.T


def aligned_full_actuator(a,p0,k,beta):
    """Construct proof witness for invertible A and full-column-rank K, m>=n.

Singular extension is proved by compactness, not silently approximated here.
"""
    a,p0,k=map(lambda x:np.asarray(x,dtype=float),(a,p0,k))
    n=len(a)
    if k.shape[0]<n or np.linalg.matrix_rank(k)<n or np.linalg.matrix_rank(a)<n:
        raise ValueError('This numerical witness requires nonsingular A and full-column-rank K.')
    h=a.T@p0;g=k.T@k;gs=psd_sqrt(g);gis=np.linalg.solve(gs,np.eye(n))
    s=gs@psd_sqrt(gis@h@h.T@gis)@gs
    b=beta*np.linalg.solve(h,s)@np.linalg.solve(g,k.T)
    return b,s

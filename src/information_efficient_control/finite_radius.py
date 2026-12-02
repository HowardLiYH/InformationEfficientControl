"""R3B verification utilities for proved identities, not a learned controller."""
import numpy as np


def invariants(f):
    f=np.asarray(f,dtype=float)
    if f.shape!=(2,2):raise ValueError('Two real states required.')
    return float(np.trace(f)),float(np.linalg.det(f)),float(f[0,1]-f[1,0])


def state_cost(f):
    tau,delta,omega=invariants(f)
    h,s=1-delta,1+delta
    if min(h,s-tau,s+tau)<=0:return float('inf')
    return 1+(h+omega*omega/h)/(s-tau*tau/s)


def weighted_cost(f,s):
    tau,delta,_=invariants(f)
    if min(1-delta,1+delta-tau,1+delta+tau)<=0:return float('inf')
    f=np.asarray(f,dtype=float);s=np.asarray(s,dtype=float)
    den=(1-delta)*((1+delta)**2-tau*tau)
    num=((1+delta)-(1-delta)*tau*tau)*np.trace(s)+(1+delta)*np.trace(s@f@f.T)-2*delta*tau*np.trace(s@f)
    return float(num/den)


def robust_jury_slacks(a,k,beta):
    if beta<0:raise ValueError('Nonnegative radius required.')
    a=np.asarray(a,dtype=float);k=np.asarray(k,dtype=float).reshape(1,2)
    tau,delta,_=invariants(a)
    adj=np.array([[a[1,1],-a[0,1]],[-a[1,0],a[0,0]]])
    return np.array([1-delta,1-tau+delta,1+tau+delta])-beta*np.array([
        np.linalg.norm(k@adj),np.linalg.norm(k@(adj-np.eye(2))),np.linalg.norm(k@(adj+np.eye(2)))])


def polar_alignment(h,k):
    """Full-column-rank K; H may be singular. Deficient K uses the written compactness proof."""
    h=np.asarray(h,dtype=float);k=np.asarray(k,dtype=float);n=h.shape[0]
    if h.shape!=(n,n) or k.shape[1]!=n or k.shape[0]<n:raise ValueError('Incompatible dimensions.')
    val,vec=np.linalg.eigh(k.T@k)
    if val.min()<=1e-12:raise ValueError('This numerical construction requires full-column-rank K.')
    gs=(vec*np.sqrt(val))@vec.T;gi=(vec*(1/np.sqrt(val)))@vec.T
    u=k@gi;left,_,right=np.linalg.svd(h.T@gi);o=left@right
    return o@u.T

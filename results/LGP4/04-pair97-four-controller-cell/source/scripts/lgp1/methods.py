"""Attributed finite-set SPO+ and matched linear squared-error fitting.

Elmachtoub--Grigas arXiv:1710.08005v5 Definition3/Proposition3.
No original loss or guarantee; all deployed inputs are existing features.
"""
import numpy as np
from scipy.optimize import minimize
from scipy.stats import spearmanr

METHODS=('NGC-best','SE-rerank','SPO-rerank','SE-search','SPO-search')
LAMBDAS=(.01,.1,1.)

def weights(groups):
    groups=np.asarray(groups)
    return np.array([1/(len(np.unique(groups))*np.sum(groups==g)) for g in groups])

def preprocess(f,y,groups):
    w=weights(groups);mean=np.einsum('n,nkd->d',w,f)/f.shape[1]
    scale=np.sqrt(np.einsum('n,nkd->d',w,(f-mean)**2)/f.shape[1]);scale[scale<1e-10]=1
    ym=float(np.einsum('n,nk->',w,y)/y.shape[1]);ys=max(float(np.sqrt(np.einsum('n,nk->',w,(y-ym)**2)/y.shape[1])),1e-8)
    return dict(mean=mean,scale=scale,target_mean=ym,target_scale=ys)

def spoplus(s,c):
    i=np.argmin(c,axis=-1);r=np.arange(len(c))
    return (c-2*s).max(1)+2*s[r,i]-c[r,i]

def fit(f,y,g,loss,lam):
    norm=preprocess(f,y,g);x=(f-norm['mean'])/norm['scale'];c=(y-norm['target_mean'])/norm['target_scale'];w=weights(g)
    n,k,d=x.shape;xf=x.reshape(-1,d);wf=np.repeat(w/k,k)
    theta=np.linalg.solve(xf.T@(wf[:,None]*xf)+lam*np.eye(d),xf.T@(wf*c.ravel()))
    record={'loss':loss,'lambda':lam}
    if loss=='SPO':
        star=np.argmin(c,axis=1);dx=x-x[np.arange(n),star,None,:];dc=c-c[np.arange(n),star,None]
        # t_n >= c_nj-c_n* - 2 (x_nj-x_n*) theta.
        A=np.c_[2*dx.reshape(-1,d),np.repeat(np.eye(n),k,axis=0)];lower=dc.ravel()
        initial=np.r_[theta,np.maximum(0,(dc-2*dx@theta).max(1))+1e-8]
        fun=lambda v: .5*lam*np.dot(v[:d],v[:d])+np.dot(w,v[d:])
        jac=lambda v: np.r_[lam*v[:d],w]
        result=minimize(fun,initial,jac=jac,method='SLSQP',constraints={'type':'ineq','fun':lambda v:A@v-lower,'jac':lambda v:A},options={'ftol':1e-9,'maxiter':500})
        residual=float(np.min(A@result.x-lower));theta=result.x[:d]
        direct=float(np.dot(w,spoplus(x@theta,c))+.5*lam*np.dot(theta,theta))
        record.update(success=bool(result.success),message=result.message,iterations=int(result.nit),constraint_min=residual,epigraph_objective=float(result.fun),direct_objective=direct,objective_difference=abs(float(result.fun)-direct))
        assert result.success and residual>=-1e-6 and abs(float(result.fun)-direct)<1e-6,record
    elif loss=='SE':
        record.update(success=True,normal_equation_residual=float(np.max(abs((xf.T@(wf[:,None]*xf)+lam*np.eye(d))@theta-xf.T@(wf*c.ravel())))))
    else: raise ValueError(loss)
    intercept=float(np.einsum('n,nk->',w,c-x@theta)/k)
    artifact=dict(**norm,theta=theta,intercept=intercept,lambda_=lam)
    return artifact,record

def score(a,f):
    return float(a['target_mean'])+float(a['target_scale'])*(((f-a['mean'])/a['scale'])@a['theta']+float(a['intercept']))

def metrics(s,c,absolute=True):
    order=np.argsort(s,kind='stable');chosen=int(order[0]);ii,jj=np.triu_indices(len(c),1);valid=c[ii]!=c[jj]
    corr=float(spearmanr(s,c).statistic) if np.ptp(s)>0 and np.ptp(c)>0 else None
    return dict(selected_index=chosen,regret=float(c[chosen]-c.min()),sign_accuracy=float(np.mean(np.sign(s[ii]-s[jj])[valid]==np.sign(c[ii]-c[jj])[valid])) if valid.any() else None,spearman=corr,elite_top3_mean_regret=float(c[order[:3]].mean()-np.sort(c)[:3].mean()),elite_top3_best_regret=float(c[order[:3]].min()-c.min()),rmse=float(np.sqrt(np.mean((s-c)**2))) if absolute else None,pair_rmse=float(np.sqrt(np.mean(((s[ii]-s[jj])-(c[ii]-c[jj]))**2))) if absolute else None)

def unpack(a,loss):
    return {key[len(loss)+1:]:a[key] for key in a if key.startswith(loss+'_')}

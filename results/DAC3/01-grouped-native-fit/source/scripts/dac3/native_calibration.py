"""Established episode-weighted direct/centered ridge and finite-pool regret."""
import numpy as np

METHODS=('NGC-best','pointwise-native','relative-native','relative-regret-native')

def fit(features,targets,groups):
    f=np.asarray(features,dtype=float);y=np.asarray(targets,dtype=float);groups=np.asarray(groups)
    w=np.array([1/np.sum(groups==g) for g in groups])[:,None]*np.ones(y.shape)
    mean=np.einsum('nk,nkd->d',w,f)/w.sum()
    scale=np.sqrt(np.einsum('nk,nkd->d',w,(f-mean)**2)/w.sum());scale[scale<1e-10]=1
    x=(f-mean)/scale;xf=x.reshape(-1,x.shape[-1]);wf=w.ravel();yf=y.ravel();ym=np.dot(wf,yf)/wf.sum()
    V=np.eye(x.shape[-1])+xf.T@(wf[:,None]*xf)
    point=np.linalg.solve(V,xf.T@(wf*(yf-ym)))
    xc=(x-x.mean(1,keepdims=True)).reshape(xf.shape);yc=(y-y.mean(1,keepdims=True)).ravel()
    Vr=np.eye(x.shape[-1])+xc.T@(wf[:,None]*xc)
    relative=np.linalg.solve(Vr,xc.T@(wf*yc))
    return dict(mean=mean,scale=scale,point=point,intercept=ym,relative=relative,point_precision=np.linalg.inv(V),relative_precision=np.linalg.inv(Vr))

def scores(artifact,features):
    x=(features-artifact['mean'])/artifact['scale']
    point=x@artifact['point']+artifact['intercept'];relative=x@artifact['relative']
    ps=np.sqrt(1+np.einsum('ij,jk,ik->i',x,artifact['point_precision'],x))
    diff=x[:,None]-x[None,:];rs=np.sqrt(1+np.einsum('ijk,kl,ijl->ij',diff,artifact['relative_precision'],diff));np.fill_diagonal(rs,0)
    return point,relative,ps,rs

def select(artifact,features,predicted_ngc,best=None):
    point,relative,ps,rs=scores(artifact,features)
    bound=(relative[:,None]-relative[None,:]+float(artifact['relative_q'])*rs).max(1)
    indices={'NGC-best':int(np.argmin(predicted_ngc)) if best is None else int(best),'pointwise-native':int(np.argmin(point)),
             'relative-native':int(np.argmin(relative)),'relative-regret-native':int(np.argmin(bound))}
    return indices,dict(point=point,relative=relative,point_scale=ps,pair_scale=rs,regret_bound=bound)

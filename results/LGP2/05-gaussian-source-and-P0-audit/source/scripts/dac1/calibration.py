"""Standard ridge, centered pairwise regression and split max-score calibration."""
import numpy as np

def feature_map(pred,goal,initial,plans,scores):
    from pusht_runtime import inverse,commands
    u=commands(plans);delta=np.asarray(pred,dtype=np.float64)-goal
    projection=np.random.default_rng(0).normal(size=(192,16))/4
    return np.column_stack([scores,(delta**2).sum(1),np.linalg.norm(pred-initial,axis=1),u.mean(1),u.std(1),u.min(1),u.max(1),(abs(inverse(plans))>1).mean((1,2)),delta@projection])

def fit(feature_contexts,residual_contexts):
    f=np.asarray(feature_contexts);y=np.asarray(residual_contexts);mean=f.mean((0,1));scale=f.std((0,1));scale[scale<1e-10]=1
    x=(f-mean)/scale;flat=x.reshape(-1,x.shape[-1]);yf=y.ravel();ym=yf.mean();V=np.eye(x.shape[-1])+flat.T@flat
    point=np.linalg.solve(V,flat.T@(yf-ym));xc=x-x.mean(1,keepdims=True);yc=y-y.mean(1,keepdims=True);xc=xc.reshape(flat.shape);Vr=np.eye(x.shape[-1])+xc.T@xc
    relative=np.linalg.solve(Vr,xc.T@yc.ravel())
    return dict(mean=mean,scale=scale,point=point,intercept=ym,relative=relative,point_precision=np.linalg.inv(V),relative_precision=np.linalg.inv(Vr))

def scores_and_scales(artifact,features,predicted):
    x=(features-artifact['mean'])/artifact['scale'];point=predicted+x@artifact['point']+artifact['intercept'];relative=predicted+x@artifact['relative']
    scale=np.sqrt(1+np.einsum('ij,jk,ik->i',x,artifact['point_precision'],x));diff=x[:,None]-x[None,:];pair=np.sqrt(1+np.einsum('ijk,kl,ijl->ij',diff,artifact['relative_precision'],diff));np.fill_diagonal(pair,0)
    return point,relative,scale,pair

def select(artifact,features,predicted):
    point,relative,scale,pair=scores_and_scales(artifact,features,predicted)
    upper=point+float(artifact['point_q'])*scale;gap=relative[:,None]-relative[None,:]+float(artifact['relative_q'])*pair;np.fill_diagonal(gap,0);bound=gap.max(1)
    return {'NGC-best':int(np.argmin(predicted)),'pointwise':int(np.argmin(point)),'pointwise-upper':int(np.argmin(upper)),'relative-regret':int(np.argmin(bound))},dict(point=point,relative=relative,point_scale=scale,pair_scale=pair,upper=upper,regret_bound=bound)

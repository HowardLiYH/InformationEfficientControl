"""Source CEM recurrence with independent streams; allocation never scores actions."""
import json,time
from pathlib import Path
import numpy as np
import torch
from pusht_runtime import expand,commands

FEATURES=['predicted_best_G_minus_U','progress_G_minus_U','log_std_G_minus_U','elite_diversity_G_minus_U','prior_distance_G_minus_U']

class Stream:
    def __init__(self,cost,info,mean,seed=None,generator=None):
        self.cost=cost;self.info=info;self.gen=generator if generator is not None else torch.Generator().manual_seed(seed)
        self.mean=mean.clone();self.std=torch.ones_like(mean);self.records=[];self.means=[self.mean.clone()];self.stds=[self.std.clone()];self.rng=[self.gen.get_state().clone()];self.ends={};self.branches={};self.calls=0;self.expanded={}
    @torch.inference_mode()
    def step(self,n=300):
        if n not in self.expanded:self.expanded[n]=expand(self.info,n)
        a=torch.randn((1,n,5,10),generator=self.gen)*self.std[:,None]+self.mean[:,None];a[:,0]=self.mean
        s=self.cost.get_cost(self.expanded[n],a);z=self.cost.last.copy();self.calls+=n
        assert torch.isfinite(s).all()
        ix=torch.topk(s,30,dim=1,largest=False).indices;e=a[torch.arange(1)[:,None],ix]
        self.mean=e.mean(1);self.std=e.std(1)
        self.records.append((a[0].numpy().copy(),s[0].numpy().copy(),z));self.means.append(self.mean.clone());self.stds.append(self.std.clone());self.rng.append(self.gen.get_state().clone())
    def advance(self,depth,small_last=False):
        while len(self.records)<depth:self.step(299 if small_last and len(self.records)==depth-1 else 300)
    @torch.inference_mode()
    def endpoint(self,depth):
        if depth not in self.ends:
            m=self.means[depth];s=float(self.cost.get_cost(expand(self.info,1),m[:,None])[0,0]);self.calls+=1
            self.ends[depth]=(m[0].numpy().copy(),s,self.cost.last[0].copy())
        return self.ends[depth]
    def branch(self,depth):
        if depth not in self.branches:
            g=torch.Generator();g.set_state(self.rng[depth-1]);b=Stream(self.cost,self.info,self.means[depth-1],generator=g);b.std=self.stds[depth-1].clone();b.stds[0]=b.std.clone();b.step(299);b.endpoint(1);self.calls+=b.calls;self.branches[depth]=b
        return self.branches[depth]
    def pool(self,depth,branch=False,with_mean=True):
        records=self.records[:depth]
        if branch:
            b=self.branch(depth);records=self.records[:depth-1]+b.records;end=b.endpoint(1)
        else:end=self.endpoint(depth) if with_mean else None
        a=np.concatenate([r[0] for r in records]);s=np.concatenate([r[1] for r in records]);z=np.concatenate([r[2] for r in records]);m=[] if not with_mean else [end]
        return a,s,z,m
    def save(self,path):
        values=dict(actions=np.concatenate([r[0] for r in self.records]),scores=np.concatenate([r[1] for r in self.records]),sizes=[len(r[0]) for r in self.records],means=torch.cat(self.means).numpy(),stds=torch.cat(self.stds).numpy(),rng=np.asarray([x.numpy() for x in self.rng]))
        for d,e in self.ends.items():values.update({f'mean{d}':e[0],f'mean_score{d}':e[1]})
        for d,b in self.branches.items():
            values.update({f'branch{d}_actions':b.records[0][0],f'branch{d}_scores':b.records[0][1],f'branch{d}_mean':b.ends[1][0],f'branch{d}_mean_score':b.ends[1][1],f'branch{d}_std':b.std[0].numpy(),f'branch{d}_rng':b.gen.get_state().numpy()})
        np.savez_compressed(path,**values)


def combine(pools):
    a=np.concatenate([p[0] for p in pools]);s=np.concatenate([p[1] for p in pools]);z=np.concatenate([p[2] for p in pools]);means=sum([p[3] for p in pools],[])
    # Means precede samples for exact ties, matching historical retention.
    all_a=np.concatenate([np.asarray([m[0] for m in means]).reshape(-1,5,10),a]);all_s=np.r_[[m[1] for m in means],s];all_z=np.concatenate([np.asarray([m[2] for m in means]).reshape(-1,z.shape[-1]),z]);win=int(np.argmin(all_s))
    idx=[];seen=set()
    def add(j):
        k=commands(all_a[j]).tobytes()
        if k not in seen:idx.append(int(j));seen.add(k)
    for j in np.argsort(s,kind='stable'):
        add(len(means)+j)
        if len(idx)==8:break
    for j in range(len(means)):add(j)
    for j in range(len(means),len(all_a)):
        if len(idx)==16:break
        add(j)
    best=next(i for i,j in enumerate(idx) if np.array_equal(commands(all_a[j]),commands(all_a[win])))
    return dict(plans=all_a[idx],scores=all_s[idx],predicted=all_z[idx],best=best,indices=idx,budget=len(all_a),best_score=float(all_s[win]))


def features(u,g,mu):
    def f(s):
        scores=np.concatenate([r[1] for r in s.records[:5]]);a=np.concatenate([r[0] for r in s.records[:5]]);best=int(np.argmin(scores));last=s.records[4];elite=np.argsort(last[1],kind='stable')[:30]
        return np.array([scores.min(),s.records[0][1].min()-scores.min(),np.log(s.stds[5].numpy().clip(1e-12)).mean(),commands(last[0][elite]).std(0).mean(),np.sqrt(np.mean((commands(a[best])-commands(mu.numpy()))**2))],float)
    return f(g)-f(u)


def choose(x,artifact):
    standardized=(np.asarray(x)-np.asarray(artifact['mean']))/np.asarray(artifact['scale']);p=float(artifact['intercept']+standardized@np.asarray(artifact['coef']));tau=artifact['threshold']
    return ('UG' if abs(p)<=tau else 'AG' if p>0 else 'AU'),p


def search_online(cost,info,mu,generators,method,artifact,directory):
    began=time.process_time();d=Path(directory);d.mkdir(parents=True,exist_ok=False);cost.recording=False
    means=[torch.zeros(1,5,10),mu.clone() if method in ('UG','A') else torch.zeros(1,5,10)]
    if method in ('U','G'):
        s=Stream(cost,info,mu if method=='G' else means[0],generator=generators[1 if method=='G' else 0]);s.advance(30);out=combine([s.pool(30)]);streams=[s];decision=method;x=None;prediction=None;overhead=0.
    else:
        streams=[Stream(cost,info,m,generator=gen) for m,gen in zip(means,generators)]
        if method=='A':
            for s in streams:s.advance(5)
            t=time.process_time();x=features(*streams,mu);decision,prediction=choose(x,artifact);overhead=time.process_time()-t
            depths=(25,5) if decision=='AU' else (5,25) if decision=='AG' else (15,15)
        else:decision=method;depths=(15,15);x=None;prediction=None;overhead=0.
        small=0 if depths==(25,5) else 1
        for i,(s,depth) in enumerate(zip(streams,depths)):s.advance(depth,small_last=i==small)
        out=combine([s.pool(depth) for s,depth in zip(streams,depths)])
    assert sum(s.calls for s in streams)==out['budget']==9001
    for i,s in enumerate(streams):s.save(d/f'stream{i}.npz')
    np.savez_compressed(d/'shortlist.npz',**{k:v for k,v in out.items() if k not in ('budget','best_score')})
    report=dict(method=method,allocation=decision,features=None if x is None else x.tolist(),preference_prediction=prediction,allocation_cpu=overhead,model_scoring_sequences=9001,cpu_seconds=time.process_time()-began,optimization_residual=0.,best_score=out['best_score'],stream_iterations=[len(s.records) for s in streams],stream_calls=[s.calls for s in streams])
    (d/'search.json').write_text(json.dumps(report,indent=2)+'\n');return out,report

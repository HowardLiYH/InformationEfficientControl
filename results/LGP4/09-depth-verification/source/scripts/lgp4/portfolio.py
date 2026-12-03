"""Fixed independent-start CEM reference; no new optimization algorithm.

Full starts delegate to frozen LGP2/LGP3 code. Split recurrence specializes
stable-worldmodel CEM at the pinned source; each start has its own RNG/elites.
"""
import json,time
from pathlib import Path
import numpy as np
import torch
from pusht_runtime import search as original_search, expand, commands, input_hash
from prior import solver_for

METHODS=('U','G','UU','UG')

class Portfolio:
    def __init__(self,cost,method):
        assert method in METHODS
        self.method=method
        self.full=solver_for(cost,'P1' if method=='G' else 'P0') if method in ('U','G') else None
        self.generators=[torch.Generator().manual_seed(s) for s in (42,43)]
        self.prior_mean=None
    def set_prior(self,mu,sigma):
        self.prior_mean=mu.clone()
        if self.full is not None:self.full.set_prior(mu.clone(),sigma.clone())

@torch.inference_mode()
def search(cost,solver,info,directory):
    if solver.full is not None:
        out=original_search(cost,solver.full,info,directory)
        solver.initial_mean=solver.full.initial_mean.clone()
        solver.initial_std=solver.full.initial_std.clone()
        return out
    d=Path(directory);d.mkdir(parents=True,exist_ok=False);began=time.process_time()
    all_a=[];all_s=[];all_z=[];means=[];mean_scores=[];mean_z=[];offsets=[0];starts=[]
    initial_means=[];initial_stds=[];final_stds=[];rng=[]
    cost.recording=False
    for start,gen in enumerate(solver.generators):
        guided=solver.method=='UG' and start==1
        mean=solver.prior_mean.clone() if guided else torch.zeros(1,5,10)
        std=torch.ones_like(mean);initial_means.append(mean.clone());initial_stds.append(std.clone())
        schedule=[300]*15 if start==0 else [300]*14+[299]
        expanded=expand(info,300)
        for iteration,n in enumerate(schedule):
            if n!=300:expanded=expand(info,n)
            a=torch.randn((1,n,5,10),generator=gen)*std[:,None]+mean[:,None]
            a[:,0]=mean
            score=cost.get_cost(expanded,a)
            assert score.shape==(1,n) and torch.isfinite(score).all()
            all_a.append(a[0].numpy().copy());all_s.append(score[0].numpy().copy());all_z.append(cost.last.copy())
            offsets.append(offsets[-1]+n);starts.append(start)
            elite_idx=torch.topk(score,30,dim=1,largest=False).indices
            elite=a[torch.arange(1)[:,None],elite_idx]
            mean=elite.mean(1);std=elite.std(1)
        means.append(mean[0].numpy().copy());final_stds.append(std[0].numpy().copy())
        mean_scores.append(float(cost.get_cost(expand(info,1),mean[:,None])[0,0]));mean_z.append(cost.last[0].copy());rng.append(gen.get_state().numpy())
    flat=np.concatenate(all_a);sc=np.concatenate(all_s);z=np.concatenate(all_z)
    assert len(flat)==8999 and len(mean_scores)==2
    # Negative source IDs -1/-2 denote final means. Means win exact cost ties.
    candidates=np.concatenate([np.asarray(means),flat]);scores=np.r_[mean_scores,sc]
    winner=int(np.argmin(scores));winner_source=winner-2 if winner>=2 else -1-winner
    order=np.argsort(sc,kind='stable');idx=[];seen=set()
    def plan(j):return means[-1-j] if j<0 else flat[j]
    def add(j):
        key=commands(plan(j)).tobytes()
        if key not in seen:seen.add(key);idx.append(j)
    # Predicted-cost-only winner is always represented; coverage remains16.
    for j in order:
        add(int(j))
        if len(idx)==8:break
    add(-1);add(-2)
    for j in range(len(flat)):
        if len(idx)==16:break
        add(j)
    assert len(idx)==16
    plans=np.asarray([plan(j) for j in idx]);pred=np.asarray([mean_z[-1-j] if j<0 else z[j] for j in idx]);short_scores=np.asarray([mean_scores[-1-j] if j<0 else sc[j] for j in idx])
    best=next(k for k,x in enumerate(plans) if np.array_equal(commands(x),commands(plan(winner_source))))
    assert np.isclose(short_scores[best],scores.min(),rtol=1e-5,atol=1e-4)
    solver.initial_mean=torch.cat(initial_means);solver.initial_std=torch.cat(initial_stds)
    np.savez_compressed(d/'search.npz',actions=flat,scores=sc,means=means,mean_scores=mean_scores,final_stds=final_stds,offsets=offsets,iteration_start=starts,rng_states=np.asarray(rng),winner_source=winner_source)
    np.savez_compressed(d/'shortlist.npz',plans=plans,predicted=pred,scores=short_scores,source_indices=idx,best=best)
    winning_start=(-1-winner_source) if winner_source<0 else (0 if winner_source<4500 else 1)
    report=dict(cpu_seconds=time.process_time()-began,model_scoring_sequences=9001,ngc_or_l2_objective_scores=9001,start_scoring_budgets=[4501,4500],start_seeds=[42,43],start_mean_scores=mean_scores,winning_start=winning_start,winning_proposal='G' if solver.method=='UG' and winning_start==1 else 'U',best_score=float(short_scores[best]),best_index=best,optimization_residual=float(short_scores[best]-scores.min()),source_indices=idx,history_frames=int(info['pixels'].shape[1]),input_sha256=input_hash(info),independent_distributions=True)
    (d/'search.json').write_text(json.dumps(report,indent=2)+'\n')
    return plans,pred,short_scores,best,report

"""Fixed-scale linear scoring inside unchanged source CEM; not TRM reproduction."""
import json,time
from pathlib import Path
import numpy as np
import torch
from pusht_runtime import Cost,commands,expand,input_hash,encode
from calibration import feature_map
from methods import score

class PlanningCost(Cost):
    def __init__(self,model,ngc,heads,mode):
        super().__init__(model,ngc);self.heads=heads;self.mode=mode;self.bank=[];self.collect=False
        self.goal_z=None;self.current_z=None;self.feature_cpu=0.;self.head_cpu=0.
    def prepare(self,goal_z,current_z):
        self.goal_z=goal_z;self.current_z=current_z;self.bank=[];self.feature_cpu=0.;self.head_cpu=0.
    def get_cost(self,info,actions):
        ngc=super().get_cost(info,actions);a=actions[0].detach().numpy().copy();z=self.last.copy()
        began=time.process_time();f=feature_map(z,self.goal_z,self.current_z,a,ngc[0].numpy());self.feature_cpu+=time.process_time()-began
        if self.mode=='NGC':s=ngc[0].numpy().copy()
        else:
            began=time.process_time();s=score(self.heads[self.mode],f);self.head_cpu+=time.process_time()-began
        self.last_record=(a,np.asarray(s).copy(),z,ngc[0].numpy().copy(),f)
        if self.collect:self.bank.append(self.last_record)
        return ngc if self.mode=='NGC' else torch.from_numpy(np.asarray(s)[None])

@torch.inference_mode()
def search(cost,solver,info,directory):
    directory=Path(directory);directory.mkdir(parents=True,exist_ok=False);began=time.process_time()
    cost.bank=[];cost.collect=True;mean=solver(info)['actions'][0].numpy();cost.collect=False
    assert len(cost.bank)==30
    cost.get_cost(expand(info,1),torch.from_numpy(mean[None,None]));_,ms,mp,mn,mf=cost.last_record
    ms=float(ms[0]);mp=mp[0];mn=float(mn[0]);mf=mf[0]
    a=np.stack([r[0] for r in cost.bank]);s=np.stack([r[1] for r in cost.bank]);z=np.concatenate([r[2] for r in cost.bank]);ngc=np.stack([r[3] for r in cost.bank]);f=np.stack([r[4] for r in cost.bank])
    flat=a.reshape(-1,5,10);sc=s.ravel();order=np.argsort(sc,kind='stable');idx=[];seen={}
    def value(j):return ms if j==-1 else float(sc[j])
    def add(j):
        plan=mean if j==-1 else flat[j];key=commands(plan).tobytes()
        if key not in seen:seen[key]=len(idx);idx.append(j)
        elif value(j)<value(idx[seen[key]]):idx[seen[key]]=j
    for j in order:
        add(int(j))
        if len(idx)==8:break
    add(-1)
    for j in range(9000):
        if len(idx)==16:break
        add(j)
    assert len(idx)==16
    plans=np.array([mean if j==-1 else flat[j] for j in idx]);pred=np.array([mp if j==-1 else z[j] for j in idx]);scores=np.array([value(j) for j in idx])
    ngcs=np.array([mn if j==-1 else ngc.ravel()[j] for j in idx]);features=np.array([mf if j==-1 else f.reshape(-1,28)[j] for j in idx])
    winner=-1 if ms<=sc.min() else int(np.argmin(sc));winning_plan=mean if winner==-1 else flat[winner]
    best=idx.index(winner) if winner in idx else next(k for k,v in enumerate(plans) if np.array_equal(commands(v),commands(winning_plan)))
    assert np.isclose(scores[best],min(ms,sc.min()),rtol=1e-10,atol=1e-8)
    np.savez_compressed(directory/'search.npz',actions=a,scores=s,features=f,ngc_scores=ngc,mean=mean,mean_score=ms,mean_features=mf,mean_ngc=mn,rng_state=solver.torch_gen.get_state().numpy())
    np.savez_compressed(directory/'shortlist.npz',plans=plans,predicted=pred,scores=scores,ngc_scores=ngcs,features=features,source_indices=idx,best=best)
    report=dict(cpu_seconds=time.process_time()-began,model_scoring_sequences=9001,actual_new_model_scoring_sequences=9001,ngc_objective_scores=9001,head_search_scores=0 if cost.mode=='NGC' else 9001,feature_evaluations=9001,diagnostic_only_feature_evaluations=9001 if cost.mode=='NGC' else 0,feature_cpu_seconds=cost.feature_cpu,head_search_cpu_seconds=cost.head_cpu,mode=cost.mode,mean_score=ms,best_score=float(scores[best]),best_index=best,optimization_residual=float(scores[best]-min(ms,sc.min())),source_indices=idx,history_frames=int(info['pixels'].shape[1]),input_sha256=input_hash(info),per_iteration_minimum=s.min(1).tolist(),per_iteration_median=np.median(s,axis=1).tolist(),score_normalization='fixed training statistics; no candidate-pool zscore')
    (directory/'search.json').write_text(json.dumps(report,indent=2)+'\n');cost.bank=[]
    return plans,pred,ngcs,features,best,report

def reuse(source,solver,info,directory):
    import os
    source=Path(source);directory=Path(directory);directory.mkdir(parents=True,exist_ok=False)
    report=json.loads((source/'search.json').read_text());assert report['input_sha256']==input_hash(info) and report['mode']=='NGC'
    with np.load(source/'shortlist.npz') as q:data={k:q[k] for k in q.files}
    with np.load(source/'search.npz') as q:solver.torch_gen.set_state(torch.from_numpy(q['rng_state']))
    for name in ('search.npz','shortlist.npz'):os.link(source/name,directory/name)
    report.update(reused_from=str(source),actual_new_model_scoring_sequences=0,actual_new_search_cpu_seconds=0.)
    (directory/'search.json').write_text(json.dumps(report,indent=2)+'\n')
    return data['plans'],data['predicted'],data['ngc_scores'],data['features'],int(data['best']),report

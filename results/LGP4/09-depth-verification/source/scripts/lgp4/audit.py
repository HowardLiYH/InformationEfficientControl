"""Development-only regression against fixed prior evidence and source recurrence."""
import json,os
from pathlib import Path
import numpy as np
import torch
from pusht_runtime import ROOT,load_model,load_graph,Cost,new_env,info_for
from prior import FrozenPrior
from portfolio import Portfolio,search
OUT=Path(os.environ['IEC_LGP4_RUN_DIR']);model=load_model();graph=load_graph()
data=np.load(ROOT/'results/LGP3/01-prospective-source-inputs/pair-94.npz');env=new_env(data['state'][0],data['state'][1]);info=info_for([env.render()],[],data['pixels'][1]);mu,sg,_=FrozenPrior(model).predict(env.render(),data['pixels'][1]);before=mu.clone();checks=[]
for method,old in [('U','P0'),('G','P1'),('UU',None),('UG',None)]:
 cost=Cost(model,graph);solver=Portfolio(cost,method);solver.set_prior(mu.clone(),sg.clone());search(cost,solver,info,OUT/method);assert torch.equal(before,mu)
 b=np.load(OUT/method/'search.npz')
 if old:
  original=ROOT/f'results/LGP3/04-pair94-three-controller-cell/{old}/solve-0'
  for name,keys in [('search.npz',('actions','scores','mean','mean_score','rng_state')),('shortlist.npz',('plans','predicted','scores','best','source_indices'))]:
   x=np.load(OUT/method/name);y=np.load(original/name)
   for k in keys:assert np.array_equal(x[k],y[k]),(method,name,k)
 else:
  full=np.load(OUT/'U/search.npz');assert np.array_equal(b['actions'][:4500],full['actions'][:15].reshape(-1,5,10));assert np.array_equal(b['scores'][:4500],full['scores'][:15].ravel())
  assert len(b['scores'])+len(b['mean_scores'])==9001
  if method=='UG':
   other=np.load(OUT/'UU/search.npz');assert np.array_equal(b['actions'][:4500],other['actions'][:4500]);assert not np.array_equal(b['actions'][4500:],other['actions'][4500:]);assert np.array_equal(b['rng_states'],other['rng_states']);assert np.array_equal(b['actions'][4500],mu[0].numpy())
  for start,seed in enumerate((42,43)):
   gen=torch.Generator().manual_seed(seed);mean=mu.clone() if method=='UG' and start==1 else torch.zeros(1,5,10);std=torch.ones_like(mean)
   for it in range(15):
    i=start*15+it;lo,hi=b['offsets'][i:i+2];a=torch.randn((1,int(hi-lo),5,10),generator=gen)*std[:,None]+mean[:,None];a[:,0]=mean;assert np.array_equal(a[0].numpy(),b['actions'][lo:hi]);idx=torch.topk(torch.from_numpy(b['scores'][lo:hi])[None],30,dim=1,largest=False).indices;e=a[torch.arange(1)[:,None],idx];mean=e.mean(1);std=e.std(1)
   assert np.array_equal(mean[0].numpy(),b['means'][start]);assert np.array_equal(gen.get_state().numpy(),b['rng_states'][start])
 checks.append(dict(method=method,passed=True))
report=dict(all_checks_passed=True,development_context='LGP3 pair94 initial context only',full_U_G_samples_scores_means_shortlists_rng_bitwise_equal=True,split_first4500_samples_scores_equal_full_U=True,independent_recurrences_exact=True,independent_start_rng_states_exact=True,immutable_prior_exact=True,all_scores_per_query=9001,checks=checks)
(OUT/'audit.json').write_text(json.dumps(report,indent=2)+'\n');env.close();print(json.dumps(report,indent=2))

"""Unchanged attributed LGP4 independent-start reference, with query recovery."""
import hashlib,json,os,time
from pathlib import Path
import numpy as np
import torch
from pusht_runtime import module,input_hash
from engine import js,npz,pause_at_checkpoint
_source=module('campaign_lgp4_portfolio','scripts/lgp4/portfolio.py')

def search(h,info,generators,directory,mode,current,goal):
 d=Path(directory);d.mkdir(parents=True,exist_ok=True);identity=dict(method=mode,input_sha256=input_hash(info))
 mark=d/'portfolio-complete.json'
 if mark.exists():
  saved=json.loads(mark.read_text());assert saved['identity']==identity
  for name,sha in saved['sha256'].items():assert hashlib.sha256((d/name).read_bytes()).hexdigest()==sha
  data=np.load(d/'source/search.npz');short=np.load(d/'source/shortlist.npz')
  for gen,state in zip(generators,data['rng_states']):gen.set_state(torch.from_numpy(state.copy()))
  report=saved['record'];best=int(short['best']);plans,pred,scores=short['plans'],short['predicted'],short['scores']
 else:
  h.cost.objective=h.ngc;solver=_source.Portfolio(h.cost,mode);solver.generators=generators
  prior=None
  if mode=='UG':
   mu,sg,pr=h.prior.predict(current,goal);solver.set_prior(mu.detach().clone(),sg.detach().clone())
   npz(d/'prior.npz',mu=mu.numpy().copy(),sigma=sg.numpy().copy());prior={k:v for k,v in pr.items() if not isinstance(v,np.ndarray)}
  if (d/'source').exists():
   # A partially written source query is evidence, never silently overwritten.
   i=0
   while (d/f'interrupted-attempt-{i}').exists():i+=1
   os.rename(d/'source',d/f'interrupted-attempt-{i}')
  plans,pred,scores,best,old=_source.search(h.cost,solver,info,d/'source')
  report=dict(old,sequence_scores=9001,future_latent_transitions=45005,physics_candidate_actions=0,prior=prior,original_source_best_index=best,objective='P',start_seeds='persistent generator states; initial episode seed and seed+1',source_report_seed_annotation='Unmodified historical source labels seeds42/43; actual supplied generators and archived RNG states govern this wrapper.')
  js(mark,dict(identity=identity,record=report,sha256={name:hashlib.sha256((d/name).read_bytes()).hexdigest() for name in ('source/search.npz','source/shortlist.npz','source/search.json')}))
  pause_at_checkpoint(mark)
 order=[best]+[i for i in range(len(plans)) if i!=best]
 return plans[order],pred[order],scores[order],report

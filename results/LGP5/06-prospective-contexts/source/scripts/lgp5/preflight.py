"""Independent source-solver comparison and arithmetic checks on a synthetic cost."""
import json,os
from pathlib import Path
import numpy as np
import torch
from core import Stream,combine,search_online
from prior import solver_for
class Quadratic:
    def __init__(self):self.records=[];self.recording=False
    def get_cost(self,info,a):
        score=((a-.37)**2).sum((-1,-2));self.last=np.repeat(score[0].numpy()[:,None],192,axis=1);self.records.append(a[0].numpy().copy());return score
OUT=Path(os.environ['IEC_LGP5_RUN_DIR']);info={'dummy':torch.zeros(1,1)};checks=[]
for mode in ('U','G'):
 c=Quadratic();s=solver_for(c,'P1' if mode=='G' else 'P0');s.torch_gen.manual_seed(142);mu=torch.full((1,5,10),.2);s.set_prior(mu.clone(),torch.ones_like(mu));r=s(info);ref=c.records.copy();c2=Quadratic();stream=Stream(c2,info,mu if mode=='G' else torch.zeros_like(mu),seed=142);stream.advance(30)
 assert all(np.array_equal(a,b[0]) for a,b in zip(ref,stream.records));assert np.array_equal(r['actions'].numpy(),stream.mean.numpy());checks.append('exact_source_'+mode)
 for depth in (15,25):
  b=stream.branch(depth);gen=torch.Generator().manual_seed(142);manual=Stream(Quadratic(),info,mu if mode=='G' else torch.zeros_like(mu),generator=gen);manual.advance(depth,small_last=True)
  assert np.array_equal(b.records[0][0],manual.records[-1][0]);assert torch.equal(b.mean,manual.mean);checks.append('exact_branch_'+mode+str(depth))
 for i,rec in enumerate(stream.records):
  elite=rec[0][np.argsort(rec[1],kind='stable')[:30]]
  assert np.allclose(elite.mean(0),stream.means[i+1][0].numpy(),atol=2e-6)
  assert np.allclose(elite.std(0,ddof=1),stream.stds[i+1][0].numpy(),atol=2e-6)
artifact=dict(mean=[0]*5,scale=[1]*5,coef=[0]*5,intercept=0,threshold=0)
for method in ('U','G','UU','UG','A'):
 for prefer in ([0,-1,1] if method=='A' else [0]):
  artifact['intercept']=prefer;gens=[torch.Generator().manual_seed(s) for s in (142,143)];out,report=search_online(Quadratic(),info,mu,gens,method,artifact,OUT/(method+str(prefer)));assert out['budget']==9001
  checks.append(method+str(prefer)+'_budget')
(OUT/'audit.json').write_text(json.dumps(dict(passed=True,checks=checks,independent_numpy_elite_reductions=True),indent=2)+'\n');print('PREFLIGHT PASS',len(checks))

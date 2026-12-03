"""One predeclared scientific job. All outcomes are charged by campaign run.py."""
import argparse,hashlib,json,os,time,warnings
from pathlib import Path
import numpy as np
import torch
from engine import Engine,source,commands,js,npz
from inputs import extract
from pusht_runtime import ROOT,new_env,info_for,input_hash
warnings.filterwarnings('ignore',message='.*Casting input x to numpy array.*',category=UserWarning)
BASE=ROOT/'results/IntegratedStudyCampaign';TASKS=BASE/'tasks'
p=argparse.ArgumentParser();p.add_argument('job');a=p.parse_args()
manifest=json.loads((ROOT/'research/IntegratedStudy/Campaign/JOB_MANIFEST.json').read_text());job=next(x for x in manifest['jobs'] if x['id']==a.job)
d=TASKS/job['id'];d.mkdir(parents=True,exist_ok=True)
if (d/'DONE.json').exists():
 saved=json.loads((d/'DONE.json').read_text());assert saved['job']==job
 for name,sha in saved['sha256'].items():assert hashlib.sha256((d/name).read_bytes()).hexdigest()==sha
 print('ALREADY_COMPLETE',job['id'],flush=True);raise SystemExit(0)
meta=extract(job['episode']);ep=job['episode'];context=f'e{ep}';began=time.process_time()
def finish(result):
 hashes={str(p.relative_to(d)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(d.rglob('*')) if p.is_file() and p.suffix!='.tmp'}
 js(d/'DONE.json',dict(job=job,status='complete',result=result,worker_body_cpu=time.process_time()-began,inputs_sha256=meta.get('sha256'),calibration_accessed=False,sha256=hashes));print('JOB_DONE',job['id'],json.dumps(result)[:1200],flush=True)
if not meta.get('eligible',True):finish(dict(structurally_ineligible=True));raise SystemExit(0)
if job['kind']=='episode':
 h=Engine();r=h.episode(context,job['mode'],job['seed'],d/'episode',**job['params']);finish(r)
elif job['kind']=='pool':
 h=Engine();start,goal,_,gi=source(context);e=new_env(start,goal);frames=[e.render()];actions=[]
 if job['role']=='evaluation':
  base=TASKS/f'e{ep}-U-442/episode';r=json.loads((base/'episode.json').read_text())
  if r['native_success'] and r['first_hit']<=50:
   js(d/'pool.json',dict(status='absorbed_before_context',first_hit=r['first_hit'],context_action=50,role=job['role'],candidates=[]));e.close();finish(dict(absorbed_before_context=True));raise SystemExit(0)
  past=np.load(base/'trajectory.npz')['actions'][:50]
  for u in past:e.step(u);actions.append(u.copy());frames.append(e.render())
  info=info_for(frames,actions,gi);ud=base/'q02';ur=json.loads((ud/'search.json').read_text());assert ur['input_sha256']==input_hash(info)
  us=np.load(ud/'search.npz');uq=np.load(ud/'shortlist.npz');gen=torch.Generator();gen.set_state(torch.from_numpy(us['rng_start'].copy()))
  Uplans,Uz,Ucost=uq['plans'],uq['predicted'],uq['scores'];Ustart_state=us['rng_start']
 else:
  info=info_for(frames,actions,gi);gen=torch.Generator().manual_seed(442);Ustart_state=gen.get_state().numpy().copy()
  Uplans,Uz,Ucost,ur=h.search(info,gen,d/'U-search',current=frames[-1],goal=gi)
  gen.set_state(torch.from_numpy(Ustart_state.copy()))
 Gplans,Gz,Gcost,gr=h.search(info,gen,d/'G-search',mode='G',current=frames[-1],goal=gi)
 plans=[];pred=[];scores=[];origin=[];keys=set();mapping={}
 for name,pp,zz,cc in [('U',Uplans,Uz,Ucost),('G',Gplans,Gz,Gcost)]:
  for i,(x,z,c) in enumerate(zip(pp,zz,cc)):
   k=commands(x).tobytes()
   if k not in keys:keys.add(k);plans.append(x);pred.append(z);scores.append(c);origin.append([name,i])
   mapping[name,i]=next(j for j,y in enumerate(plans) if np.array_equal(commands(x),commands(y)))
 plans=np.asarray(plans);E,J,physical=h.physical_pool(e,plans,gi,d/'physical')
 choices=dict(U=mapping['U',0],G=mapping['G',0],E=int(np.argmin(E)),J=int(np.argmin(J)))
 prefixes={label:commands(plans[idx]) for label,idx in choices.items()};canonical={}
 for label,x in prefixes.items():canonical[label]=next(k for k,y in prefixes.items() if np.array_equal(x,y))
 npz(d/'prefixes.npz',history_actions=np.asarray(actions,dtype=np.float32).reshape(-1,2),**prefixes)
 npz(d/'candidate-pool.npz',plans=plans,predicted=pred,predicted_scores=scores,realized_ngc=E,native_terminal_margin=J)
 pool=dict(status='active',role=job['role'],context_action=len(actions),choices=choices,canonical=canonical,prefix_hashes={k:hashlib.sha256(v.tobytes()).hexdigest() for k,v in prefixes.items()},pool_origin=origin,U_search=ur,G_search=gr,physical=physical,selected_without_continuation_outcomes=True)
 js(d/'pool.json',pool);e.close();finish(dict(active_context=True,unique_Q_prefixes=len(set(canonical.values()))))
else:
 pooldir=TASKS/f'e{ep}-pool';pool=json.loads((pooldir/'pool.json').read_text())
 if pool['status']=='absorbed_before_context':finish(dict(absorbed_before_context=True,context_action=pool['context_action']));raise SystemExit(0)
 prefixes=np.load(pooldir/'prefixes.npz')
 if job['kind']=='selection':
  means={}
  for label in ('U','G','E','J'):
   vals=[]
   for seed in job['estimation_seeds']:
    r=json.loads((TASKS/f'e{ep}-Q-U-{seed}/DONE.json').read_text())['result'];vals.append(int(r['outcomes'][label]['native_success']))
   means[label]=float(np.mean(vals))
  chosen=max(('U','G','E','J'),key=lambda k:means[k])
  result=dict(selected=chosen,canonical_selected=pool['canonical'][chosen],estimation_means=means,seeds=job['estimation_seeds'],tie_rule='U,G,E,J',assessment_outcomes_accessed=False)
  js(d/'selection.json',result);finish(result)
 else:
  if job['kind']=='assessment':
   selection=json.loads((TASKS/f'e{ep}-selection/selection.json').read_text());labels=['U',selection['selected']]
  else:labels=job['labels']
  policy=job['policy'];mode='G' if policy=='G' else 'U';objective=policy if policy in ('FN','FE','GW') else 'P'
  h=Engine();outcomes={};paths={}
  for label in labels:
   canonical=pool['canonical'][label]
   if canonical not in paths:
    path=d/f'prefix-{canonical}';result=h.episode(context,mode,job['seed'],path,history_actions=prefixes['history_actions'],fixed_prefix=prefixes[canonical],objective=objective)
    paths[canonical]=dict(result,path=str(path.relative_to(ROOT)),canonical=canonical)
   outcomes[label]=paths[canonical]
  finish(dict(policy=policy,seed=job['seed'],outcomes=outcomes,source_replications=1,unique_executed_prefixes=len(paths)))

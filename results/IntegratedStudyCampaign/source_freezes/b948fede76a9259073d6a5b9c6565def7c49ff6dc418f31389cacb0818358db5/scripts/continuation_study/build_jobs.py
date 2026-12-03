"""Freeze a deterministic campaign job order from metadata only."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];p=ROOT/'research/IntegratedStudy/Campaign/PREDECLARATION.json';plan=json.loads(p.read_text());jobs=[];seen=set()
def add(j):
 if j['id'] not in seen:jobs.append(j);seen.add(j['id'])
def episode(ep,mode,seed,**kw):
 tag=kw.pop('tag',mode);add(dict(id=f'e{ep}-{tag}-{seed}',kind='episode',episode=ep,mode=mode,seed=seed,params=kw))
contexts=[dict(r,role='development') for r in plan['continuation_development']]+[dict(r,role='evaluation') for r in plan['continuation_evaluation']]
for r in contexts:
 ep=r['episode_id']
 if r['role']=='evaluation':episode(ep,'U',442)
 add(dict(id=f'e{ep}-pool',kind='pool',episode=ep,role=r['role']))
def has(block,role,ep):return ep in {x['episode_id'] for x in plan[block].get(role,[])}
# Breadth and policy coverage precede deeper repetition at any one context.
for k in range(16):
 for r in contexts:
  ep=r['episode_id'];role=r['role'];seed=9000+k
  if k<(8 if role=='development' else 16):add(dict(id=f'e{ep}-Q-U-{seed}',kind='continuation',episode=ep,policy='U',seed=seed,labels=plan['prefix_labels']))
  for name,policy,n,labels in [('guided_continuation','G',8,plan['prefix_labels']),('physics_native','FN',4,['U','G']),('physics_ngc','FE',2,['U','G']),('geometric_waypoint','GW',4,['U','G'])]:
   if k<n and has(name,role,ep):add(dict(id=f'e{ep}-Q-{policy}-{seed}',kind='continuation',episode=ep,policy=policy,seed=seed,labels=labels))
for r in contexts:
 ep=r['episode_id'];count=8 if r['role']=='development' else 16
 add(dict(id=f'e{ep}-selection',kind='selection',episode=ep,estimation_seeds=list(range(9000,9000+count))))
 for seed in range(10000,10000+count):add(dict(id=f'e{ep}-assessment-{seed}',kind='assessment',episode=ep,policy='U',seed=seed))
for r in plan['main_sources']:
 for seed in plan['main_seeds']:
  for mode in ('U','G'):episode(r['episode_id'],mode,seed)
for r in plan['horizon_cadence_privileged']['evaluation']:
 for seed in [442,443]:
  ep=r['episode_id']
  episode(ep,'U',seed,tag='r5-full',prefix=5)
  episode(ep,'U',seed,tag='r5-capped',prefix=5,budget_mode='episode')
  episode(ep,'U',seed,tag='H50',horizon=50)
  episode(ep,'U',seed,tag='H75',horizon=75)
  episode(ep,'U',seed,tag='H75-transition',horizon=75,budget_mode='transitions')
  for selector in ('E','J'):episode(ep,'U',seed,tag=selector,selector=selector)
for r in plan['restart_diversity']['evaluation']:
 for seed in [442,443]:
  for mode in ('UU','UG'):episode(r['episode_id'],mode,seed)
for j in jobs:
 if j['kind']=='episode':j['cpu_reservation']=1200 if j['params'].get('prefix')==5 and j['params'].get('budget_mode')!='episode' else 900
 elif j['kind']=='pool':j['cpu_reservation']=300
 elif j['kind']=='selection':j['cpu_reservation']=30
 elif j.get('policy')=='FE':j['cpu_reservation']=5400
 elif j.get('policy')=='FN':j['cpu_reservation']=2400
 else:j['cpu_reservation']=900
out=ROOT/'research/IntegratedStudy/Campaign/JOB_MANIFEST.json';assert not out.exists()
out.write_text(json.dumps(dict(predeclaration_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),jobs=jobs,outcomes_accessed_to_build=False),indent=2)+'\n')
print(json.dumps(dict(jobs=len(jobs),sha256=hashlib.sha256(out.read_bytes()).hexdigest()),indent=2))

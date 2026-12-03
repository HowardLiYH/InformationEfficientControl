"""Independent arithmetic audit: no import of the allocator/CEM implementation."""
import ast,hashlib,json,os
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import torch
torch.set_num_threads(1);torch.set_num_interop_threads(1)
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'results/LGP5';OUT=Path(os.environ['IEC_LGP5_RUN_DIR']);meta=np.load(ROOT/'results/DAC1/02-prospective-source-inputs/metadata.npz');counts=dict(streams=0,branches=0,iterations=0,native_states=0,contexts=0,closed_loop_queries=0)
tree=ast.parse((ROOT/'references/DAC1/runtime/stable_worldmodel/envs/pusht/env.py').read_text());cl=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='PushT');fn=next(n for n in cl.body if isinstance(n,ast.FunctionDef) and n.name=='eval_state');ns={'np':np};exec(compile(ast.Module(body=[fn],type_ignores=[]),'independent_native_source','exec'),ns);dummy=SimpleNamespace(shapes=['T'],variation_space={'block':{'shape':SimpleNamespace(value=0)}},shape_symmetry_angles={})
def commands(a):
 x=np.asarray(a,dtype=np.float32).reshape(-1,2).copy();x*=meta['action_scale'];x+=meta['action_mean'];return np.clip(x,-1,1).reshape(-1,25,2)
def native(states,goal):
 st=np.asarray(states);delta=st[...,:4]-goal[:4];position=np.sqrt(np.square(delta).sum(-1));theta=np.abs(np.arctan2(np.sin(st[...,4]-goal[4]),np.cos(st[...,4]-goal[4])));return np.maximum(position/20,theta/(np.pi/9))
def verify_stream(path):
 d=dict(np.load(path));a=d['actions'];s=d['scores'];lo=0
 for i,n in enumerate(d['sizes']):
  gen=torch.Generator();gen.set_state(torch.from_numpy(d['rng'][i]));m=torch.from_numpy(d['means'][i:i+1]);std=torch.from_numpy(d['stds'][i:i+1]);draw=torch.randn((1,int(n),5,10),generator=gen)*std[:,None]+m[:,None];draw[:,0]=m;assert np.array_equal(draw[0].numpy(),a[lo:lo+n]);assert np.array_equal(gen.get_state().numpy(),d['rng'][i+1]);scores=s[lo:lo+n];ix=torch.topk(torch.from_numpy(scores),30,largest=False).indices;elite=draw[0,ix];assert np.array_equal(elite.mean(0).numpy(),d['means'][i+1]);assert np.array_equal(elite.std(0).numpy(),d['stds'][i+1]);assert np.allclose(elite.numpy().std(0,ddof=1),d['stds'][i+1],atol=2e-6);lo+=n;counts['iterations']+=1
 assert lo==len(a)
 for dep in (5,10,15,20,25,30):
  if f'mean{dep}' in d:assert np.array_equal(d[f'mean{dep}'],d['means'][dep])
 for dep in (15,25):
  if f'branch{dep}_actions' not in d:continue
  gen=torch.Generator();gen.set_state(torch.from_numpy(d['rng'][dep-1]));m=torch.from_numpy(d['means'][dep-1:dep]);std=torch.from_numpy(d['stds'][dep-1:dep]);draw=torch.randn((1,299,5,10),generator=gen)*std[:,None]+m[:,None];draw[:,0]=m;assert np.array_equal(draw[0].numpy(),d[f'branch{dep}_actions']);ix=torch.topk(torch.from_numpy(d[f'branch{dep}_scores']),30,largest=False).indices;elite=draw[0,ix];assert np.array_equal(elite.mean(0).numpy(),d[f'branch{dep}_mean']);assert np.array_equal(elite.std(0).numpy(),d[f'branch{dep}_std']);assert np.array_equal(gen.get_state().numpy(),d[f'branch{dep}_rng']);counts['branches']+=1
 counts['streams']+=1;return d

def pool(d,depth,small=False,means=True):
 a=d['actions'][:depth*300];s=d['scores'][:depth*300]
 if small:a=np.concatenate([a[:(depth-1)*300],d[f'branch{depth}_actions']]);s=np.r_[s[:(depth-1)*300],d[f'branch{depth}_scores']]
 if means:
  m=d[f'branch{depth}_mean'] if small else d[f'mean{depth}'];v=d[f'branch{depth}_mean_score'] if small else d[f'mean_score{depth}'];return a,s,[m],[v]
 return a,s,[],[]
def winner(parts):
 a=np.concatenate(sum([p[2] for p in parts],[])).reshape(-1,5,10) if any(p[2] for p in parts) else np.zeros((0,5,10),np.float32);a=np.concatenate([a]+[p[0] for p in parts]);s=np.r_[sum([p[3] for p in parts],[]),np.concatenate([p[1] for p in parts])];return a[np.argmin(s)],float(s.min()),len(s)
context_index={}
for file in sorted(BASE.glob('*/pair-*/context.json')):
 d=json.loads(file.read_text());base=file.parent;plans=np.load(base/'plans.npz');st={}
 for mode in ('U','G'):
  for seed in (142,143):
   v=verify_stream(base/f'{mode}{seed}.npz');gen=torch.Generator().manual_seed(seed);assert np.array_equal(v['rng'][0],gen.get_state().numpy());assert np.array_equal(v['means'][0],np.zeros((5,10),np.float32) if mode=='U' else plans['prior_mean'][0]);st[mode,seed]=v
 traces=[];actual=[];goal=None
 for path in sorted(base.glob('replay-*/replays.npz')):
  r=np.load(path);goal=r['goal_state'];traces.extend(r['states']);actual.extend(r['actual']);M=native(r['states'],goal);assert np.array_equal(M[:,1:]<1,r['success']);counts['native_states']+=int(M.size)
  for trace in r['states']:
   flags=np.asarray([ns['eval_state'](dummy,goal,state)[0] for state in trace]);assert np.array_equal(flags,native(trace,goal)<1)
 traces=np.asarray(traces);M=native(traces,goal);assert len(traces)==len(plans['plans'])==d['physical_replay_candidates']
 for name,o in d['outputs'].items():
  ix=o['unique_indices'];truth=M[ix,-1];assert np.allclose(truth,o['terminal_margins'],atol=1e-10);assert np.isclose(truth[o['best']],o['selected_margin']);assert o['candidate_hits']==int((M[ix]<1).any(1).sum());assert np.isclose(o['selection_regret'],truth[o['best']]-truth.min())
 for cell in d['cells']:
  seed=cell['seeds'];u=st['U',seed['U']];g=st['G',seed['G']];u2=st['U',seed['second_U']]
  pools=dict(U=[pool(u,30)],G=[pool(g,30)],UU=[pool(u,15),pool(u2,15,True)],UG=[pool(u,15),pool(g,15,True)],AU=[pool(u,25,True),pool(g,5)],AG=[pool(u,5),pool(g,25,True)],probe=[pool(u,5,means=False),pool(g,5,means=False)])
  for method,pp in pools.items():
   a,s,n=winner(pp);o=d['outputs'][f'cell{cell["cell"]}/{method}'];assert n==o['budget'];assert np.array_equal(commands(a),commands(plans['plans'][o['unique_indices'][o['best']]]));assert np.isclose(s,o['selected_predicted_ngc'],atol=1e-4)
  def f(v):
   scores=v['scores'][:1500];a=v['actions'][:1500];idx=int(np.argmin(scores));elite=np.argsort(v['scores'][1200:1500],kind='stable')[:30];return np.array([scores.min(),scores[:300].min()-scores.min(),np.log(v['stds'][5].clip(1e-12)).mean(),commands(a[1200:1500][elite]).std(0).mean(),np.sqrt(np.mean((commands(a[idx])-commands(plans['prior_mean']))**2))],float)
  assert np.allclose(f(g)-f(u),cell['features'],atol=1e-6)
 assert d['streams_model_scoring_sequences']==38424;context_index[d['pair']]=(d,base);counts['contexts']+=1
freeze=json.loads((ROOT/'research/LGP5/ALLOCATOR_FREEZE.json').read_text());artifact=json.loads((ROOT/freeze['artifact']).read_text())
for path,h in freeze['files'].items():assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==h,path
# Closed-loop source recurrence, exact executed replay prefixes and stream continuity.
for file in BASE.glob('*/cell.json'):
 episodes=json.loads(file.read_text());assert [e['method'] for e in episodes]==['U','G','UU','UG','A']
 for e in episodes:
  base=file.parent/e['method'];ep=np.load(base/'episode.npz');margin=native(ep['states'],ep['goal']);assert np.allclose(margin,ep['native_margin']);hits=np.flatnonzero(margin<1);assert e['success']==bool(len(hits));assert e['first_hit_time']==(int(hits[0]) if len(hits) else None);states_rng={i:torch.Generator().manual_seed(seed).get_state().numpy() for i,seed in enumerate((142,143))}
  for q in e['solves']:
   p=base/f'solve-{q["replan"]}';short=np.load(p/'shortlist.npz');replays=np.load(p/'replays.npz');streams=[verify_stream(x) for x in sorted(p.glob('stream*.npz'))];values=[]
   for i,v in enumerate(streams):
    key=1 if e['method']=='G' else i;assert np.array_equal(v['rng'][0],states_rng[key]);states_rng[key]=v['rng'][-1];dep=len(v['sizes']);values+=v['scores'].tolist()+[float(v[f'mean_score{dep}'])]
   assert len(values)==9001;best=int(short['best']);assert np.isclose(short['scores'][best],min(values),atol=1e-4);assert np.array_equal(commands(short['plans']),replays['executed_commands']);begin=q['start_step'];n=q['executed_steps'];assert np.array_equal(ep['states'][begin:begin+n+1],replays['states'][best,:n+1]);assert np.array_equal(ep['actions'][begin:begin+n],replays['executed_commands'][best,:n]);M=native(replays['states'],ep['goal']);assert np.array_equal(M[:,1:]<1,replays['success']);counts['native_states']+=int(M.size);counts['closed_loop_queries']+=1
   if e['method']=='A':
    sr=q['search'];x=np.array(sr['features']);pred=artifact['intercept']+((x-artifact['mean'])/artifact['scale'])@artifact['coef'];choice='UG' if abs(pred)<=artifact['threshold'] else 'AG' if pred>0 else 'AU';assert np.isclose(pred,sr['preference_prediction']) and choice==sr['allocation'];assert sr['stream_iterations']==({'UG':[15,15],'AU':[25,5],'AG':[5,25]}[choice])
   if q['replan']==0:
    d,contextbase=context_index[98];choice=q['search']['allocation'] if e['method']=='A' else e['method'];ref=d['outputs']['cell0/'+choice];refplans=np.load(contextbase/'plans.npz')['plans'];assert np.array_equal(commands(short['plans'][best]),commands(refplans[ref['unique_indices'][ref['best']]]));assert np.isclose(q['selected_terminal_margin'],ref['selected_margin'])
report=dict(passed=True,counts=counts,all_search_samples_reconstructed=True,numpy_elite_std_checked=True,counterfactual_endpoints_verified=True,exact9001_scores=True,initial_closed_loop_actions_match_frozen_counterfactuals=True,native_source_flags_and_trigonometric_margin_verified=True,all_execution_prefixes_exact=True,independent_external_replication=False)
(OUT/'audit.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))

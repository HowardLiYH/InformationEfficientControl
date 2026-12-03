"""Campaign implementation checks on existing development inputs only."""
import argparse,hashlib,json,os,shutil,signal,sys,time,warnings
from pathlib import Path
import numpy as np
import torch
from engine import Engine,PlannedInterruption,source,commands,js,restore,continuing_input_hash
from pusht_runtime import ROOT,new_env,info_for
OUT=Path(os.environ['IEC_PROFILE_RUN_DIR']);p=argparse.ArgumentParser();p.add_argument('task',choices=['interrupt','verify','physical','full','graph','final']);a=p.parse_args()
warnings.filterwarnings('ignore',message='.*Casting input x to numpy array.*',category=UserWarning)
h=Engine();start,goal,_,gi=source('D0')
def context(past=None):
 e=new_env(start,goal);frames=[e.render()];actions=[]
 for u in [] if past is None else past:
  e.step(u);frames.append(e.render());actions.append(u)
 return e,frames,actions,info_for(frames,actions,gi)
def compare(path1,path2):
 a=np.load(path1);b=np.load(path2)
 for k in ('scores','means','stds','mean','mean_score','selected','rng_end'):
  assert np.array_equal(a[k],b[k]),k
if a.task=='interrupt':
 e,fr,acts,info=context()
 try:h.search(info,torch.Generator().manual_seed(712),OUT/'interrupted-search',horizon=10,budget=601,interrupt_after=7)
 except PlannedInterruption:pass
 else:raise AssertionError('missing search interruption')
 e.close()
 try:h.episode('D0','U',712,OUT/'interrupted-episode',objective='FN',budget_override=61,interrupt_query=1)
 except PlannedInterruption:pass
 else:raise AssertionError('missing episode interruption')
 js(OUT/'planned-interruption.json',dict(search_completed_iterations=7,episode_completed_queries=1,reason='deliberate process SIGTERM after durable checkpoints; not an efficacy failure'))
 os.kill(os.getpid(),signal.SIGTERM)
elif a.task=='verify':
 old=sorted((ROOT/'results/IntegratedStudyCampaign').glob('*/planned-interruption.json'))[-1].parent
 shutil.copytree(old/'interrupted-search',OUT/'resumed-search');shutil.copytree(old/'interrupted-episode',OUT/'resumed-episode')
 e,fr,acts,info=context()
 h.search(info,torch.Generator().manual_seed(999),OUT/'resumed-search',horizon=10,budget=601)
 h.search(info,torch.Generator().manual_seed(712),OUT/'fresh-search',horizon=10,budget=601)
 compare(OUT/'resumed-search/search.npz',OUT/'fresh-search/search.npz')
 rr=h.episode('D0','U',712,OUT/'resumed-episode',objective='FN',budget_override=61)
 ff=h.episode('D0','U',712,OUT/'fresh-episode',objective='FN',budget_override=61)
 x=np.load(OUT/'resumed-episode/trajectory.npz');y=np.load(OUT/'fresh-episode/trajectory.npz')
 for k in x.files:assert np.array_equal(x[k],y[k]),k
 for mode in ('U','G'):
  h.search(info,torch.Generator().manual_seed(442),OUT/f'regression-{mode}',mode=mode,current=fr[-1],goal=gi)
  orig=ROOT/f'results/IntegratedStudyProfile/03-fixed-prefixes/{mode}/search.npz';compare(orig,OUT/f'regression-{mode}/search.npz')
  print('REGRESSION',mode,'exact',flush=True)
 boundary=[]
 for H in (5,10,15,20):
  plans,z,sc,rec=h.search(info,torch.Generator().manual_seed(442),OUT/f'H{H}',horizon=H,budget=61)
  assert commands(plans[0]).shape==(H,2);assert rec['future_latent_transitions']==61*(H//5)
  assert np.isfinite(sc).all();boundary.append(rec)
 e.close()
 js(OUT/'audit.json',dict(search_resume_exact=True,episode_resume_exact=True,process_level_interruption_preserved=True,original_U_G_regression_exact=True,boundaries=boundary,evaluation_accessed=False))
 print('READINESS',json.dumps(dict(resume=True,regression=True,boundaries=[5,10,15,20])),flush=True)
elif a.task=='final':
 # Pure terminal bookkeeping must not ask a controller for an off-grid history.
 assert continuing_input_hash(None,None,None,3) is None
 e,fr,acts,info=context();rows=[]
 from portfolio_reference import search as portfolio_search,_source
 for mode in ('UU','UG'):
  gens=[torch.Generator().manual_seed(s) for s in (442,443)]
  pp,zz,cc,rec=portfolio_search(h,info,gens,OUT/mode,mode,fr[-1],gi)
  direct=_source.Portfolio(h.cost,mode);direct.generators=[torch.Generator().manual_seed(s) for s in (442,443)]
  if mode=='UG':
   mu,sg,_=h.prior.predict(fr[-1],gi);direct.set_prior(mu,sg)
  p2,z2,c2,b2,r2=_source.search(h.cost,direct,info,OUT/f'{mode}-reference')
  assert np.array_equal(pp[0],p2[b2]) and np.array_equal(zz[0],z2[b2]) and cc[0]==c2[b2]
  for g1,g2 in zip(gens,direct.generators):assert torch.equal(g1.get_state(),g2.get_state())
  fresh=[torch.Generator().manual_seed(999),torch.Generator().manual_seed(998)]
  p3,z3,c3,r3=portfolio_search(h,info,fresh,OUT/mode,mode,fr[-1],gi)
  assert np.array_equal(pp,p3) and np.array_equal(zz,z3) and np.array_equal(cc,c3)
  for g1,g2 in zip(gens,fresh):assert torch.equal(g1.get_state(),g2.get_state())
  assert rec['sequence_scores']==9001 and rec['start_scoring_budgets']==[4501,4500]
  rows.append(dict(mode=mode,source_equivalence=True,complete_query_reuse=True,budget=9001))
 # Recovery of completed evaluator replays must not rerun a completed pool.
 E,J,pr=h.physical_pool(e,pp[:2],gi,OUT/'physical-pool')
 E2,J2,pr2=h.physical_pool(e,pp[:2],gi,OUT/'physical-pool')
 assert np.array_equal(E,E2) and np.array_equal(J,J2) and pr==pr2
 # Exercise the real cooperative-pause hook without leaving a user pause active.
 request=ROOT/'results/IntegratedStudyCampaign/PAUSE_REQUEST.json'
 assert not request.exists();js(request,dict(reason='readiness fixture; not a user pause'))
 try:
  h.search(info,torch.Generator().manual_seed(773),OUT/'pause-hook',budget=61)
 except SystemExit as ex:assert ex.code==75
 else:raise AssertionError('pause hook did not stop at saved iteration')
 finally:os.replace(request,OUT/'pause-fixture-request.json')
 saved=restore(OUT/'pause-hook/journal.pkl');assert saved['next_iteration']==1
 h.search(info,torch.Generator().manual_seed(0),OUT/'pause-hook',budget=61)
 h.search(info,torch.Generator().manual_seed(773),OUT/'pause-hook-fresh',budget=61)
 compare(OUT/'pause-hook/search.npz',OUT/'pause-hook-fresh/search.npz')
 e.close()
 from planning_contract import schedule
 totals=[]
 for H,r,b in [(25,25,'per_query'),(50,25,'per_query'),(75,25,'per_query'),(75,25,'transition_cap'),(25,5,'per_query'),(25,5,'episode_cap')]:
  q=schedule(H,r,b);n=sum(x['sequence_scores'] for x in q)
  assert all(x['horizon']<=200-x['at_action'] for x in q)
  if b=='episode_cap':assert n==72008
  totals.append(dict(H=H,r=r,budget=b,queries=len(q),scores=n,transitions=sum(x['future_latent_transitions'] for x in q)))
 lock=json.loads((ROOT/'research/IntegratedStudy/Profiling/COHORT_LOCK.json').read_text())
 plan=json.loads((ROOT/'research/IntegratedStudy/Campaign/PREDECLARATION.json').read_text())
 graph=json.loads((ROOT/'results/DAC1/10-source-graph-storage-resumed/graph.json').read_text())
 eval_ids={r['episode_id'] for r in lock['split']['evaluation']};dev_ids={r['episode_id'] for r in lock['split']['development']}
 assert {r['episode_id'] for r in plan['main_sources']}==eval_ids
 assert {r['episode_id'] for r in plan['continuation_development']}<=dev_ids
 assert eval_ids|{r['episode_id'] for r in plan['continuation_development']}<=set(graph['excluded_source_episodes'])
 free=shutil.disk_usage(ROOT).free;size=16*1024**2;assert free-size>5*1024**3+64*1024**2
 probe=OUT/'storage-probe.tmp';block=os.urandom(1024**2);digest=hashlib.sha256()
 with probe.open('wb') as f:
  for _ in range(16):f.write(block);digest.update(block)
  f.flush();os.fsync(f.fileno())
 assert hashlib.sha256(probe.read_bytes()).hexdigest()==digest.hexdigest();probe.unlink()
 files=set((ROOT/'scripts/continuation_study').glob('*.py'))
 for mod in list(sys.modules.values()):
  name=getattr(mod,'__file__',None)
  if name:
   path=Path(name).resolve()
   if path.is_relative_to(ROOT) and path.is_file() and path.suffix=='.py':files.add(path)
 files.update(ROOT/name for name in ['scripts/integrated/runtime.py','scripts/integrated/planning_contract.py','scripts/lgp4/portfolio.py','scripts/ab3/fast_ranges.py','references/ApplicationBridge/ngc/ngc/graph.py','cache/DAC1/pusht-official/weights.pt','cache/DAC1/pusht-official/config.json','cache/DAC1/ngc-graph.npz','references/LGP2/prior_head_pusht.pt','research/IntegratedStudy/Campaign/PREDECLARATION.json','research/IntegratedStudy/Campaign/JOB_MANIFEST.json','research/IntegratedStudy/Profiling/COHORT_LOCK.json'])
 js(OUT/'implementation-files.json',{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(files)})
 js(OUT/'final-audit.json',dict(portfolios=rows,physical_pool_reuse=True,cooperative_pause_resume_exact=True,terminal_non_grid_bookkeeping=True,schedules=totals,source_roles_and_graph_exclusions=True,storage_probe_bytes=size,storage_probe_sha256=digest.hexdigest(),raw_free_before=free,raw_free_after=shutil.disk_usage(ROOT).free,evaluation_accessed=False))
elif a.task=='physical':
 past=np.load(ROOT/'results/IntegratedStudyProfile/10-cadence-r25-U/episode/trajectory.npz')['actions'][:50]
 e,fr,acts,info=context(past)
 rows=[]
 for obj,budget in [('FN',9001),('FE',61)]:
  t=time.process_time();plans,z,sc,rec=h.search(info,torch.Generator().manual_seed(442),OUT/obj,horizon=25,budget=budget,current=fr[-1],goal=gi,env=e,objective=obj)
  assert rec['sequence_scores']==budget and rec['physics_candidate_actions']==25*budget
  # Independent direct physical replay of the selected sequence.
  from pusht_runtime import ReplayPushT,encode,ngc_scores
  from engine import margins
  copy=ReplayPushT(reset_seed=0);copy.restore_replay(e.replay_state());trace=[]
  for u in commands(plans[0]):copy.step(u);trace.append(copy._get_obs())
  if obj=='FN':expected=float(margins(np.asarray(trace),goal)[0].min())
  else:expected=float(ngc_scores(h.ngc,encode(h.model,[copy.render()]),encode(h.model,[gi])[0])[0])
  assert abs(expected-float(sc[0]))<2e-4,(obj,expected,sc[0]);copy.close()
  rec['worker_block_cpu']=time.process_time()-t;rec['independent_selected_replay_score']=expected;rows.append(rec)
  print('PHYSICAL',obj,json.dumps(rec),flush=True)
 e.close()
 # A complete FE trajectory verifies repeated execution, not a success claim.
 full=h.episode('D0','U',712,OUT/'FE-complete-controller',objective='FE',budget_override=61)
 js(OUT/'physical-readiness.json',dict(full_budget_FN_query=rows[0],FE_query=rows[1],FE_complete_trajectory=full,reference_budget_qualification='61-score FE controller is an execution audit, not the planned9001-score comparison',evaluation_accessed=False))

elif a.task=='full':
 past=np.load(ROOT/'results/IntegratedStudyProfile/10-cadence-r25-U/episode/trajectory.npz')['actions'][:75]
 rows=[]
 for obj in ('FN','FE'):
  result=h.episode('D0','U',9000,OUT/f'{obj}-full-continuation',history_actions=past,objective=obj)
  rows.append(result);print('FULL_PHYSICAL',obj,json.dumps(result),flush=True)
 js(OUT/'full-physical.json',dict(development_only=True,source_episode=8830,starting_action=75,controllers=rows,not_evaluation_evidence=True))
elif a.task=='graph':
 from waypoint import Waypoints
 from scipy.sparse.csgraph import dijkstra
 from pusht_runtime import encode,ngc_scores
 w=Waypoints(h.ngc);errs=[]
 for target in (0,1253,4286,4999):
  ds,parent=w.tree(target);reference=dijkstra(w.edges,directed=False,indices=target)
  errs.append(float(np.max(np.abs(ds-reference))));assert np.allclose(ds,reference,atol=1e-10)
  assert np.allclose(ds,h.ngc.graph_distance[:,target].numpy(),atol=2e-4)
 h.waypoints=w;e,fr,acts,info=context();target,record=w.choose(encode(h.model,[fr[-1]])[0],encode(h.model,[gi])[0])
 plans,z,sc,rec=h.search(info,torch.Generator().manual_seed(442),OUT/'GW-search',budget=61,current=fr[-1],goal=gi,objective='GW')
 direct=ngc_scores(h.ngc,z,target);assert np.allclose(sc,direct,atol=2e-4)
 e.close();episode=h.episode('D0','U',712,OUT/'GW-controller',objective='GW',budget_override=61)
 js(OUT/'graph-audit.json',dict(bridges=w.bridges,independent_shortest_path_max_errors=errs,target_record=record,selected_score_reference_max_error=float(np.max(np.abs(sc-direct))),complete_controller=episode,faithful_SoRB_reproduction=False,evaluation_accessed=False))

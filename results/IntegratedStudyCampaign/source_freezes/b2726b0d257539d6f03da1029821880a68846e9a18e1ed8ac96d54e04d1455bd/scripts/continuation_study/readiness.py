"""Campaign implementation checks on existing development inputs only."""
import argparse,json,os,shutil,signal,time,warnings
from pathlib import Path
import numpy as np
import torch
from engine import Engine,PlannedInterruption,source,commands,js,restore
from pusht_runtime import ROOT,new_env,info_for
OUT=Path(os.environ['IEC_PROFILE_RUN_DIR']);p=argparse.ArgumentParser();p.add_argument('task',choices=['interrupt','verify','physical','full','graph']);a=p.parse_args()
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
 old=next((ROOT/'results/IntegratedStudyCampaign').glob('*/planned-interruption.json')).parent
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

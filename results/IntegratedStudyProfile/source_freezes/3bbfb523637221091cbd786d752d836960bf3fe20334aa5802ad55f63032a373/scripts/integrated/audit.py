"""Independent reconstruction from compact scientific records, no model rerun."""
import json,os,hashlib,subprocess,math
from pathlib import Path
import numpy as np
import torch
from pusht_runtime import ROOT,MEAN,SCALE,ReplayPushT,new_env,transform
OUT=Path(os.environ['IEC_PROFILE_RUN_DIR']);BASE=ROOT/'results/IntegratedStudyProfile'
def command(a):
    v=np.asarray(a,dtype=np.float32).reshape(-1,2).copy();v*=SCALE;v+=MEAN;np.clip(v,-1,1,out=v)
    return v.reshape(-1,2)
def native(states,goal):
    d=np.linalg.norm(np.asarray(states)[...,:4]-goal[:4],axis=-1)
    a=np.abs(np.asarray(states)[...,4]-goal[4])%(2*np.pi);a=np.minimum(a,2*np.pi-a)
    return np.maximum(d/20,a/(np.pi/9))
searches=0;recurrences=0;episodes=0;queries=0;histories=0;max_numpy_error=0.
for path in BASE.glob('**/search.npz'):
    if 'source_freezes' in path.parts:continue
    z=np.load(path)
    if 'rng_start' not in z.files:continue # old source regression has its separate exact audit
    gen=torch.Generator();gen.set_state(torch.from_numpy(z['rng_start']));flat=[];offset=0
    for i,(n,k) in enumerate(zip(z['populations'],z['elite_counts'])):
        mean=torch.from_numpy(z['means'][i])[None];std=torch.from_numpy(z['stds'][i])[None]
        x=torch.randn(1,int(n),*mean.shape[1:],generator=gen)*std[:,None]+mean[:,None];x[:,0]=mean
        costs=torch.from_numpy(z['scores'][offset:offset+n])[None];ix=torch.topk(costs,int(k),dim=1,largest=False).indices
        elite=x[torch.arange(1)[:,None].expand(-1,int(k)),ix]
        nm=elite.mean(1)[0].numpy();ns=elite.std(1)[0].numpy()
        independent_elite=elite[0].numpy().astype(np.float64)
        independent_mean=independent_elite.sum(axis=0)/int(k)
        independent_std=np.sqrt(((independent_elite-independent_mean)**2).sum(axis=0)/(int(k)-1))
        err=max(float(np.max(np.abs(independent_mean-nm))),float(np.max(np.abs(independent_std-ns))));max_numpy_error=max(max_numpy_error,err)
        assert np.allclose(independent_mean,nm,rtol=2e-6,atol=2e-6) and np.allclose(independent_std,ns,rtol=2e-6,atol=2e-6)
        assert np.array_equal(nm,z['means'][i+1] if i+1<len(z['means']) else z['mean'])
        if i+1<len(z['means']):assert np.array_equal(ns,z['stds'][i+1])
        flat.append(x[0].numpy());offset+=int(n);recurrences+=1
    assert np.array_equal(gen.get_state().numpy(),z['rng_end'])
    flat=np.concatenate(flat);win=-1 if z['mean_score']<=z['scores'].min() else int(z['scores'].argmin())
    plan=z['mean'] if win==-1 else flat[win];assert np.array_equal(plan,z['selected'])
    short=np.load(path.parent/'shortlist.npz')
    for j,p in zip(short['source_indices'],short['plans']):assert np.array_equal(p,z['mean'] if j==-1 else flat[j])
    assert np.array_equal(command(short['plans'][0]),command(plan))
    r=json.loads((path.parent/'search.json').read_text());assert offset+1==r['sequence_scores'];assert r['future_latent_transitions']==(offset+1)*plan.shape[-2]
    searches+=1
prefix_file=next(BASE.glob('*/prefixes.npz'));prefixes=np.load(prefix_file);prefix_state_reference={}
for path in BASE.glob('**/episode.json'):
    if 'source_freezes' in path.parts:continue
    report=json.loads(path.read_text());tr=np.load(path.parent/'trajectory.npz');states=tr['states'];actions=tr['actions'];goal=tr['goal_state']
    m=native(states,goal);flags=m[1:]<1;assert np.array_equal(flags,tr['success']);assert bool(flags.any())==report['native_success']
    hit=int(np.flatnonzero(flags)[0]+1) if flags.any() else None;assert hit==report['first_hit'];assert report['actions']==len(actions)
    assert np.isclose(m[-1],report['terminal_margin'],rtol=0,atol=1e-12)
    assert np.isclose(m.min(),report['minimum_margin'],rtol=0,atol=1e-12)
    if report['fixed_prefix_actions']:
        name=path.parent.name.split('-then-')[0];assert np.array_equal(actions[:min(25,len(actions))],prefixes[name][:min(25,len(actions))])
        fixed_states=states[:min(25,len(actions))+1]
        if name in prefix_state_reference:assert np.array_equal(fixed_states,prefix_state_reference[name])
        else:prefix_state_reference[name]=fixed_states.copy()
    qs=json.loads((path.parent/'queries.json').read_text()) if (path.parent/'queries.json').exists() else []
    count=0
    for q in qs:
        d=path.parent/f'q{q["query"]:02d}';sh=np.load(d/'shortlist.npz');chosen=q['chosen_shortlist_index'];t=q['at_action'];used=q['executed']
        if q['selector']=='P':assert chosen==0
        else:
            ph=np.load(d/'physical/pool.npz');assert chosen==int(ph[q['selector']].argmin())
        assert np.array_equal(actions[t:t+used],command(sh['plans'][chosen])[:used]);count+=q['sequence_scores'];queries+=1
        ids=list(range(max(0,t-10),t+1,5));frames=tr['history_frames'][np.asarray(ids)//5]
        inp={'pixels':transform(frames)[None], 'goal':transform(np.load(next(BASE.glob('*/'+report['context']+'.npz')))['pixels'][1:2])[:,None], 'action':torch.zeros(1,1,10)}
        if len(ids)>1:
            a=actions[ids[0]:t].astype(np.float32).copy();a-=MEAN;a/=SCALE;inp['history_action']=torch.from_numpy(a.reshape(1,len(ids)-1,10))
        digest=hashlib.sha256(b''.join(k.encode()+v.numpy().tobytes() for k,v in sorted(inp.items()))).hexdigest();assert digest==q['input_sha256'];histories+=1
    assert count==report['sequence_scores']
    if report['budget_mode']=='episode':assert count<=72008
    episodes+=1
for path in BASE.glob('**/pool.npz'):
    p=np.load(path);assert np.allclose(native(p['states'][:,-1],p['goal_state']),p['J'],rtol=0,atol=1e-12)
    assert np.array_equal(native(p['states'][:,1:],p['goal_state'])<1,p['success'])
# Matched first-query equality is checked separately from later, deliberately
# policy-dependent trajectories. Changing execution cadence or an evaluator
# selector must not change the initial P search at a fixed seed/information set.
def first_search(label):
    return np.load(next(BASE.glob('*'+label+'/episode/q00/search.npz')))
a=first_search('cadence-r25-U');b=first_search('cadence-r5-full')
for field in ('scores','mean','mean_score','selected','rng_start','rng_end'):
    assert np.array_equal(a[field],b[field]),('cadence initial mismatch',field)
assert np.array_equal(command(a['selected']),prefixes['U'])
assert np.array_equal(command(first_search('cadence-r25-G')['selected']),prefixes['G'])
a=first_search('privileged-P')
for label in ('privileged-E','privileged-J'):
    b=first_search(label)
    for field in ('scores','mean','mean_score','selected','rng_start','rng_end'):
        assert np.array_equal(a[field],b[field]),('selector initial mismatch',label,field)
# Independent native-physics execution of one complete continuation and a
# restored mid-trajectory suffix; action/state evidence, not a planner rerun.
paths=list(BASE.glob('*continuation-U-then-U/U-then-U-7442/trajectory.npz'));assert len(paths)==1
tr=np.load(paths[0]);inp=np.load(next(BASE.glob('*/D0.npz')));e=new_env(inp['state'][0],inp['state'][1]);trace=[e._get_obs()];snap=None
for i,u in enumerate(tr['actions']):
    e.step(u);trace.append(e._get_obs())
    if i==24:snap=e.replay_state()
assert np.array_equal(trace,tr['states']);e.restore_replay(snap);suffix=[]
for u in tr['actions'][25:]:e.step(u);suffix.append(e._get_obs())
assert np.array_equal(suffix,tr['states'][26:]);e.close()
# Finite-horizon Bellman/telescoping check by exact enumeration on a two-state
# absorbing-success chain. This checks our specialization, not originality.
P0=np.array([[.9,.1],[0,1.]]);P1=np.array([[.4,.6],[0,1.]]);terminal=np.array([0.,1.])
V2=terminal;V1=P0@V2;V0=P0@V1;mu=P1@P1@terminal
tel=(P1@V1-V0)[0]+(P1@(P1@V2-V1))[0]
assert abs(mu[0]-V0[0]-tel)<1e-14
mean_A=20.;mean_B=.9*5+.1*200;deadline_Q_A=0.;deadline_Q_B=.9
assert mean_A<mean_B and deadline_Q_A<deadline_Q_B
from planning_contract import schedule
prospective_schedules={}
for H,r,b,expected_scores,expected_transitions in [(25,25,'per_query',72008,360040),(50,25,'per_query',72008,675075),(75,25,'per_query',72008,945105),(75,25,'transition_cap',31501,360005),(25,5,'per_query',360040,1710190),(25,5,'episode_cap',72008,342040)]:
    rows=schedule(H,r,b)
    assert sum(x['sequence_scores'] for x in rows)==expected_scores
    assert sum(x['future_latent_transitions'] for x in rows)==expected_transitions
    assert all(x['at_action']+x['horizon']<=200 and x['samples']+x['final_mean_scores']==x['sequence_scores'] for x in rows)
    prospective_schedules[f'H{H}-r{r}-{b}']=dict(sequence_scores=expected_scores,future_latent_transitions=expected_transitions,queries=len(rows),horizons=[x['horizon'] for x in rows],controller_execution_tested=False)
lock=json.loads((ROOT/'research/IntegratedStudy/Profiling/COHORT_LOCK.json').read_text());access=json.loads(next(BASE.glob('*/inputs.json')).read_text())
assert [x['episode_id'] for x in access['pairs']]==[x['episode_id'] for x in lock['access_this_cycle']]
assert not access['evaluation_accessed'] and not access['calibration_accessed']
old_changed=subprocess.check_output(['git','diff','--name-only','--diff-filter=MDR','bd1ebddb20346c1027d28f56463e58e0cf26dd42','--','results','scripts','references','research/IntegratedStudy'],cwd=ROOT,text=True).splitlines()
assert not old_changed,old_changed
result=dict(searches=searches,exact_recurrences=recurrences,complete_episodes=episodes,executed_queries=queries,independent_history_hashes=histories,full_physics_reexecution_exact=True,midprefix_restoration_exact=True,bellman_telescoping_error=float(mu[0]-V0[0]-tel),zero_of_eight_one_sided95_upper=1-.05**(1/8),historical_scientific_modifications=old_changed,locked_evaluation_untouched=True,native_threshold_source='references/DAC1/runtime/stable_worldmodel/envs/pusht/env.py',correction='Run02 audit metadata named pusht.py; actual imported/source-inspected module is env.py. Numerical audit unaffected.')
result['independent_float64_mean_and_sample_std_max_error']=max_numpy_error
result['matched_initial_searches_exact']={'cadence':True,'privileged_selectors':True}
result['fixed_prefix_physics_identical_across_continuation_streams']=True
result['standard_hitting_time_counterexample']={'means':[mean_A,mean_B],'deadline':10,'success_probabilities':[deadline_Q_A,deadline_Q_B],'originality_claim':False}
result['prospective_finite_task_budget_arithmetic']=prospective_schedules
dependencies=['cache/DAC1/pusht-official/weights.pt','cache/DAC1/pusht-official/config.json','cache/DAC1/ngc-graph.npz','references/LGP2/prior_head_pusht.pt','scripts/dac1/pusht_runtime.py','scripts/dac1/pusht_model.py','scripts/lgp2/prior.py','references/DAC1/pusht_replay.py','references/DAC1/runtime/stable_worldmodel/envs/pusht/env.py','references/AB4/ngc/history.py','references/ApplicationBridge/ngc/ngc/cost.py','cache/AB1/swm/stable_worldmodel/wm/lewm/lewm.py','cache/AB1/swm/stable_worldmodel/planning/solver/cem.py']
result['dependency_sha256']={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in dependencies}
assert result['dependency_sha256']['cache/DAC1/pusht-official/weights.pt']==json.loads((ROOT/'results/DAC1/01-source-access/access.json').read_text())['checkpoint_sha256']
assert result['dependency_sha256']['references/LGP2/prior_head_pusht.pt']=='e4dae35d16ada9768e7371e368508c3927ba1487fe10bd5402ff7869f1972191'
assert result['dependency_sha256']['cache/DAC1/ngc-graph.npz']=='0c5edbbe51e4e0a8c5eb502ae0d7d3f4160cd50bfa4a4366a3074518262c47b2'
blobs={}
for name in ('sample_pairs.py','pairs.py'):
    b=(ROOT/'references/IntegratedStudy'/name).read_bytes();blobs[name]=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
result['local_source_git_blobs']=blobs
assert blobs=={'sample_pairs.py':'d4d5ec405e833fd82b33ad5f11a358e8ec8bd4b2','pairs.py':'e89197d99161ad1f714e0b7d816d04b2f0af081c'}
(OUT/'audit.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)

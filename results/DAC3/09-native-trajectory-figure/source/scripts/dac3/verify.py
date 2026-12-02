"""Independent selection/native-source checks on completed DAC3 evidence."""
import ast,hashlib,json,os
from pathlib import Path
from types import SimpleNamespace
import numpy as np
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'results/DAC3';OUT=Path(os.environ['IEC_DAC3_RUN_DIR'])
fr=json.loads((ROOT/'research/DAC3/FITTED_ARTIFACT_FREEZE.json').read_text());assert hashlib.sha256((ROOT/fr['artifact']).read_bytes()).hexdigest()==fr['sha256'];a=dict(np.load(ROOT/fr['artifact']))
for name,h in fr['frozen_sources'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h,name
src=ROOT/'references/DAC1/runtime/stable_worldmodel/envs/pusht/env.py';tree=ast.parse(src.read_text());cls=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='PushT');fn=next(n for n in cls.body if isinstance(n,ast.FunctionDef) and n.name=='eval_state');ns={'np':np};exec(compile(ast.fix_missing_locations(ast.Module(body=[fn],type_ignores=[])),str(src),'exec'),ns);dummy=SimpleNamespace(shapes=['T'],variation_space={'block':{'shape':SimpleNamespace(value=0)}},shape_symmetry_angles={})

def reference(features,pred):
    x=(features-a['mean'])/a['scale'];point=np.array([a['intercept']+sum(v*w for v,w in zip(row,a['point'])) for row in x]);rel=x@a['relative'];point_r=np.array([float(a['point_q'])*np.sqrt(1+row@a['point_precision']@row) for row in x]);U=[]
    for i in range(len(x)):
        candidates=[0.]
        for j in range(len(x)):
            if i==j:continue
            diff=x[i]-x[j];candidates.append(rel[i]-rel[j]+float(a['relative_q'])*np.sqrt(1+diff@a['relative_precision']@diff))
        U.append(max(candidates))
    return {'pointwise-native':int(np.argmin(point)),'relative-native':int(np.argmin(rel)),'relative-regret-native':int(np.argmin(U))},point,rel,np.asarray(U)
checks=[];native_count=0;episodes=[];max_score_diff=0
for p in sorted(BASE.glob('*/cell.json')):
    for episode in json.loads(p.read_text()):
        base=p.parent/episode['method'];data=np.load(base/'episode.npz');goal=data['goal'];states=data['states'];source_flags=np.array([ns['eval_state'](dummy,goal,s)[0] for s in states]);assert np.array_equal(source_flags,data['native_margin']<1);native_count+=len(states);hits=np.flatnonzero(source_flags);assert episode['success']==bool(len(hits));assert episode['first_hit_time']==(int(hits[0]) if len(hits) else None);assert len(data['actions'])==episode['steps']<=200
        assert np.isclose(episode['terminal_margin'],data['native_margin'][-1]) and np.isclose(episode['minimum_margin'],data['native_margin'].min())
        for row in episode['solves']:
            d=base/f'solve-{row["replan"]}';short=np.load(d/'shortlist.npz');arr=np.load(d/'diagnostics.npz');rep=np.load(d/'replays.npz');selected=json.loads((d/'deployed-index.json').read_text())['index']
            predicted=arr['features'][:,0]
            assert np.array_equal(predicted,short['scores'])
            ref,point,rel,U=reference(arr['features'],predicted)
            # NGC uses source scores; learned models use direct native scores, without NGC added back.
            if episode['method'] in ref:assert selected==ref[episode['method']],(base,row['replan'],selected,ref)
            if episode['method']=='NGC-best':assert selected==int(short['best'])
            max_score_diff=max(max_score_diff,float(abs(point-arr['point']).max()),float(abs(rel-arr['relative']).max()),float(abs(U-arr['regret_bound']).max()))
            assert np.allclose(U,arr['regret_bound'],rtol=1e-10,atol=1e-9)
            truth=arr['native_margin'][:,-1];mask=~np.eye(16,dtype=bool)
            actual_difference=truth[:,None]-truth[None,:];pred_difference=rel[:,None]-rel[None,:]
            covered=bool(np.all(abs(actual_difference-pred_difference)[mask]<=float(a['relative_q'])*arr['pair_scale'][mask]+1e-9))
            assert covered==row['coverage']['relative_context']
            for method,detail in row['methods'].items():
                idx=detail['index'];assert np.isclose(detail['physical_candidate_regret'],truth[idx]-truth.min())
                assert detail['bound_covers']==bool(truth[idx]-truth.min()<=U[idx]+1e-9)
            for i,trace in enumerate(rep['states']):
                flags=np.array([ns['eval_state'](dummy,rep['goal_state'],s)[0] for s in trace]);assert np.array_equal(flags,arr['native_margin'][i]<1);assert np.array_equal(flags[1:],rep['success'][i]);native_count+=len(trace)
            lo=row['start_step'];n=row['executed_steps'];assert np.array_equal(states[lo:lo+n+1],rep['states'][selected,:n+1]);assert np.array_equal(data['actions'][lo:lo+n],rep['executed_commands'][selected,:n])
            assert row['search']['history_frames']==(1 if row['replan']==0 else 3)
            if row['replan']==0:
                source=ROOT/row['search']['reused_from'];assert (source/'search.npz').read_bytes()==(d/'search.npz').read_bytes();assert row['search']['actual_new_model_scoring_sequences']==0
            checks.append(dict(pair=episode['pair'],method=episode['method'],replan=row['replan'],selection_reference_agrees=True,native_source_agrees=True,executed_contact_prefix_exact=True))
        episodes.append(dict(pair=episode['pair'],method=episode['method'],success=episode['success'],steps=episode['steps']))
assert {(r['pair'],r['method']) for r in episodes}=={(p,m) for p in (19,20) for m in ('NGC-best','pointwise-native','relative-native','relative-regret-native')}
report=dict(all_checks_passed=True,episodes=episodes,solves_checked=len(checks),native_state_checks=native_count,max_independent_selector_score_difference=max_score_diff,frozen_coefficients_and_sources_unchanged=True,checks=checks,claim='Independent arithmetic/source-conformance checks, not independent experimental replication or theorem-originality certification.')
(OUT/'verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='checks'},indent=2))

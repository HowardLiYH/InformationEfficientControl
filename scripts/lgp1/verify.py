"""Independent saved-score, native-source, execution-prefix and freeze audit."""
import ast,hashlib,json,os
from pathlib import Path
from types import SimpleNamespace
import numpy as np
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'results/LGP1';OUT=Path(os.environ['IEC_LGP1_RUN_DIR'])
freeze=json.loads((ROOT/'research/LGP1/FITTED_FREEZE.json').read_text())
for name,h in freeze['frozen_files'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h,name
with np.load(ROOT/freeze['artifact']) as q:heads={name:{k[len(name)+1:]:q[k] for k in q.files if k.startswith(name+'_')} for name in ('SE','SPO')}
def reference(h,features):
    # Explicit component sum, independent of the deployed dot-product helper.
    return float(h['target_mean'])+float(h['target_scale'])*(np.sum((features-h['mean'])/h['scale']*h['theta'],axis=-1)+float(h['intercept']))
tree=ast.parse((ROOT/'references/DAC1/runtime/stable_worldmodel/envs/pusht/env.py').read_text());cls=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='PushT');fn=next(n for n in cls.body if isinstance(n,ast.FunctionDef) and n.name=='eval_state');ns={'np':np};exec(compile(ast.fix_missing_locations(ast.Module(body=[fn],type_ignores=[])),'pinned_native_eval','exec'),ns)
dummy=SimpleNamespace(shapes=['T'],variation_space={'block':{'shape':SimpleNamespace(value=0)}},shape_symmetry_angles={})
meta=np.load(ROOT/'results/DAC1/02-prospective-source-inputs/metadata.npz');checks=[];episodes=[];count=0;maxerr=0.;reuse_count=0
for path in sorted(BASE.glob('*/cell.json')):
    for ep in json.loads(path.read_text()):
        base=path.parent/ep['method'];e=np.load(base/'episode.npz');goal=e['goal'];states=e['states'];flags=np.array([ns['eval_state'](dummy,goal,s)[0] for s in states]);count+=len(states)
        assert np.array_equal(flags,e['native_margin']<1);hits=np.flatnonzero(flags);assert ep['success']==bool(len(hits)) and ep['first_hit_time']==(int(hits[0]) if len(hits) else None)
        assert len(e['actions'])==ep['steps']<=200 and np.isclose(ep['terminal_margin'],e['native_margin'][-1]) and np.isclose(ep['minimum_margin'],e['native_margin'].min())
        for row in ep['solves']:
            d=base/f'solve-{row["replan"]}';short=np.load(d/'shortlist.npz');arr=np.load(d/'diagnostics.npz');rep=np.load(d/'replays.npz');bank=np.load(d/'search.npz');selected=json.loads((d/'deployed-index.json').read_text())['index'];mode=row['search']['mode']
            refs={m:reference(h,short['features']) for m,h in heads.items()}
            for m in heads:
                error=float(abs(refs[m]-arr[m]).max());maxerr=max(maxerr,error);assert error<1e-10
            if mode=='NGC':assert np.array_equal(bank['scores'],bank['ngc_scores'])
            else:
                ref=reference(heads[mode],bank['features']);err=float(abs(ref-bank['scores']).max());maxerr=max(maxerr,err);assert err<1e-10
                assert np.isclose(float(bank['mean_score']),float(reference(heads[mode],bank['mean_features'])),rtol=1e-12,atol=1e-10)
            optimum=min(float(bank['scores'].min()),float(bank['mean_score']));assert np.isclose(float(short['scores'][int(short['best'])]),optimum,atol=1e-8,rtol=1e-10)
            expected=int(np.argmin(refs[ep['method'].split('-')[0]])) if ep['method'].endswith('-rerank') else int(short['best']);assert selected==expected
            truth=arr['native_margin'][:,-1];assert np.isclose(row['selected_physical_regret'],truth[selected]-truth.min())
            for trace,margin,success in zip(rep['states'],arr['native_margin'],rep['success']):
                flags=np.array([ns['eval_state'](dummy,goal,s)[0] for s in trace]);assert np.array_equal(flags,margin<1) and np.array_equal(flags[1:],success);count+=len(trace)
            raw=short['plans'].reshape(-1,2).copy();physical=(raw*meta['action_scale']).astype(np.float32);physical=(physical+meta['action_mean']).astype(np.float32);physical=np.clip(physical,-1,1).reshape(16,25,2)
            assert np.array_equal(physical,rep['executed_commands'])
            start=row['start_step'];n=row['executed_steps'];assert np.array_equal(states[start:start+n+1],rep['states'][selected,:n+1]);assert np.array_equal(e['actions'][start:start+n],physical[selected,:n])
            assert row['search']['history_frames']==(1 if row['replan']==0 else 3)
            if 'reused_from' in row['search']:
                source=Path(row['search']['reused_from']);assert (source/'search.npz').read_bytes()==(d/'search.npz').read_bytes();assert row['search']['actual_new_model_scoring_sequences']==0;reuse_count+=1
            checks.append(dict(pair=ep['pair'],method=ep['method'],replan=row['replan'],all_checks_passed=True))
        episodes.append(dict(pair=ep['pair'],method=ep['method'],success=ep['success']))
expected={(p,m) for p in (21,22) for m in ('NGC-best','SE-rerank','SPO-rerank','SE-search','SPO-search')};assert {(e['pair'],e['method']) for e in episodes}==expected
report=dict(all_checks_passed=True,episodes=episodes,solves=len(checks),source_native_state_checks=count,max_independent_head_error=maxerr,reused_initial_ngc_searches=reuse_count,all_frozen_files_unchanged=True,checks=checks,claim='Independent arithmetic and source-conformance checks, not an external replication.')
(OUT/'verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='checks'},indent=2))

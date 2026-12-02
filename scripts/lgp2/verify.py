"""Independent source-native, action, head, initialization and CEM recurrence audit."""
import ast,hashlib,json,os
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import torch
import torch.nn.functional as F
torch.set_num_threads(1);torch.set_num_interop_threads(1)
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'results/LGP2';OUT=Path(os.environ['IEC_LGP2_RUN_DIR'])
freeze=json.loads((ROOT/'research/LGP2/DEPLOYMENT_FREEZE.json').read_text())
for n,h in freeze['files'].items():assert hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==h,n
ckpt=torch.load(ROOT/'references/LGP2/prior_head_pusht.pt',map_location='cpu',weights_only=True);w=ckpt['state_dict'];meta=np.load(ROOT/'results/DAC1/02-prospective-source-inputs/metadata.npz')
tree=ast.parse((ROOT/'references/DAC1/runtime/stable_worldmodel/envs/pusht/env.py').read_text());cls=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='PushT');fn=next(n for n in cls.body if isinstance(n,ast.FunctionDef) and n.name=='eval_state');ns={'np':np};exec(compile(ast.Module(body=[fn],type_ignores=[]),'native_source','exec'),ns);dummy=SimpleNamespace(shapes=['T'],variation_space={'block':{'shape':SimpleNamespace(value=0)}},shape_symmetry_angles={})
checks=[];episodes=[];state_count=0;max_head_error=0.;max_init_error=0.;prior_batch_score_differences=[];initial_contexts={}
with torch.inference_mode():
    for file in sorted(BASE.glob('*/cell.json')):
        for e in json.loads(file.read_text()):
            base=file.parent/e['method'];episode=np.load(base/'episode.npz');states=episode['states'];goal=episode['goal'];flags=np.array([ns['eval_state'](dummy,goal,s)[0] for s in states]);state_count+=len(states)
            context=(states[0].copy(),goal.copy(),episode['pixels'][0].copy())
            if e['pair'] in initial_contexts:
                assert all(np.array_equal(a,b) for a,b in zip(context,initial_contexts[e['pair']]))
            else:initial_contexts[e['pair']]=context
            assert np.array_equal(flags,episode['native_margin']<1);hits=np.flatnonzero(flags);assert bool(len(hits))==e['success'] and e['first_hit_time']==(int(hits[0]) if len(hits) else None)
            assert len(episode['actions'])==e['steps']<=200 and np.isclose(e['terminal_margin'],episode['native_margin'][-1]) and np.isclose(e['minimum_margin'],episode['native_margin'].min())
            generator=torch.Generator().manual_seed(42)
            for q in e['solves']:
                d=base/f'solve-{q["replan"]}';b=dict(np.load(d/'search.npz'));short=np.load(d/'shortlist.npz');pr=np.load(d/'prior.npz');diag=np.load(d/'diagnostics.npz');replay=np.load(d/'replays.npz');index=json.loads((d/'deployed-index.json').read_text())['index']
                x=torch.from_numpy(np.concatenate([pr['current_latent'],pr['goal_latent']],axis=-1))
                x=F.gelu(F.linear(x,w['mlp.0.weight'],w['mlp.0.bias']));x=F.gelu(F.linear(x,w['mlp.2.weight'],w['mlp.2.bias']));x=F.linear(x,w['mlp.4.weight'],w['mlp.4.bias']);mu,raw=x.chunk(2,dim=-1);mu=mu.reshape(1,5,10);sg=(F.softplus(raw)+.05).reshape(1,5,10)
                original_mu=pr['initial_mean'] if e['method']=='P1' else pr['mean']
                err=max(float(abs(mu-torch.from_numpy(original_mu)).max()),float(abs(sg-torch.from_numpy(pr['sigma'])).max()));max_head_error=max(max_head_error,err);assert err<1e-6
                if e['method']=='P0':ref_mean=np.zeros_like(pr['mean']);ref_std=np.ones_like(pr['sigma'])
                elif e['method']=='P1':ref_mean=mu.numpy();ref_std=np.ones_like(pr['sigma'])
                else:
                    vp=pr['sigma'].astype(np.float64)**2+1e-8;v0=1+1e-8;ref_mean=v0*pr['mean']/(vp+v0);ref_std=np.maximum(np.sqrt(vp*v0/(vp+v0)),.05)
                err=max(float(abs(ref_mean-pr['initial_mean']).max()),float(abs(ref_std-pr['initial_std']).max()));max_init_error=max(max_init_error,err);assert err<1e-6
                mean=torch.from_numpy(pr['initial_mean']).clone();std=torch.from_numpy(pr['initial_std']).clone()
                for iteration in range(30):
                    candidates=torch.randn((1,300,5,10),generator=generator)*std[:,None]+mean[:,None];candidates[:,0]=mean
                    assert np.array_equal(candidates[0].numpy(),b['actions'][iteration])
                    idx=torch.topk(torch.from_numpy(b['scores'][iteration])[None],30,dim=1,largest=False).indices;elite=candidates[torch.arange(1)[:,None],idx];mean=elite.mean(1);std=elite.std(1)
                assert np.array_equal(mean[0].numpy(),b['mean']) and np.array_equal(generator.get_state().numpy(),b['rng_state'])
                assert index==int(short['best']) and np.isclose(short['scores'][index],min(float(b['scores'].min()),float(b['mean_score'])),rtol=1e-5,atol=1e-4)
                plans=np.concatenate([short['plans'],pr['mean']]);physical=(plans.reshape(-1,2)*meta['action_scale']).astype(np.float32);physical=(physical+meta['action_mean']).astype(np.float32);physical=np.clip(physical,-1,1).reshape(17,25,2);assert np.array_equal(physical,replay['executed_commands'])
                for st,margin,flag in zip(replay['states'],diag['native_margin'],replay['success']):
                    native=np.array([ns['eval_state'](dummy,goal,s)[0] for s in st]);state_count+=len(st);assert np.array_equal(native,margin<1) and np.array_equal(native[1:],flag)
                start=q['start_step'];n=q['executed_steps'];assert np.array_equal(states[start:start+n+1],replay['states'][index,:n+1]) and np.array_equal(episode['actions'][start:start+n],physical[index,:n])
                truth=diag['native_margin'][:16,-1];assert np.isclose(q['selected_physical_regret'],truth[index]-truth.min())
                assert q['candidate_native_hits']==int((diag['native_margin'][:16]<1).any(1).sum()) and q['prior_mean_native_hit']==bool((diag['native_margin'][16]<1).any())
                assert q['search']['history_frames']==(1 if q['replan']==0 else 3)
                if e['method']=='P1':
                    assert np.array_equal(pr['initial_mean'][0],b['actions'][0,0])
                    assert np.array_equal(pr['mean'][0],b['mean']) # preserved alias defect in original evaluator record
                checks.append(dict(pair=e['pair'],method=e['method'],replan=q['replan'],passed=True))
            episodes.append(dict(pair=e['pair'],method=e['method'],success=e['success']))
assert {(e['pair'],e['method']) for e in episodes}=={(p,m) for p in (23,24,25) for m in ('P0','P1','P2')}
assert len(episodes)==9
resume_path=next(BASE.glob('*/resume-verification.json'));resume=json.loads(resume_path.read_text());assert resume['all_checks_passed']
for name,digest in resume['source_files_sha256'].items():
    assert hashlib.sha256((ROOT/resume['original_complete_query']/name).read_bytes()).hexdigest()==digest
    assert hashlib.sha256((resume_path.parent/'P1/solve-0'/name).read_bytes()).hexdigest()==digest
corrections=json.loads(next(BASE.glob('*/prior-diagnostic-corrections.json')).read_text());assert corrections['all_checks_passed'] and len(corrections['rows'])==22
for c in corrections['rows']:
    d=ROOT/c['corrected_directory'];a=np.load(d/'corrected-prior.npz');r=np.load(d/'replays.npz');old=np.load(ROOT/c['original_query']/'prior.npz')
    assert np.array_equal(a['mean'],old['initial_mean']) and np.array_equal(a['sigma'],old['sigma'])
    physical=(a['mean'].reshape(-1,2)*meta['action_scale']).astype(np.float32);physical=(physical+meta['action_mean']).astype(np.float32);physical=np.clip(physical,-1,1).reshape(1,25,2)
    assert np.array_equal(physical,r['executed_commands'])
    flags=np.array([ns['eval_state'](dummy,r['goal_state'],s)[0] for s in r['states'][0]]);state_count+=len(flags)
    assert np.array_equal(flags,a['native_margin'][0]<1) and np.array_equal(flags[1:],r['success'][0])
    assert np.isclose(c['updates']['prior_mean_terminal_margin'],a['native_margin'][0,-1]) and bool(flags.any())==c['updates']['prior_mean_native_hit']
    prior_batch_score_differences.append(c['single_vs_first_batch_score_difference'])
report=dict(all_checks_passed=True,episodes=episodes,solves=len(checks),source_native_state_checks=state_count,all_search_candidates_reconstructed_exactly=True,all_execution_prefixes_exact=True,matched_initial_states_images_goals_exact=True,resume_saved_query_files_exact=True,resumed_search_recurrence_verified_from_seed=True,max_independent_head_error=max_head_error,max_independent_initialization_error=max_init_error,prior_single_vs_batch_NGC_score_differences=prior_batch_score_differences,all_frozen_files_unchanged=True,checks=checks,claim='Independent arithmetic/source-conformance audit, not external replication;prior batch-size differences retained.')
report.update(corrected_prior_diagnostics_checked=22,original_P1_alias_defect_preserved_and_accounted=True)
(OUT/'verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k not in ('checks','prior_single_vs_batch_NGC_score_differences')},indent=2))

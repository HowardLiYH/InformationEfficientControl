"""Independent source-native, action, head, initialization and CEM recurrence audit."""
import ast,hashlib,json,os
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import torch
import torch.nn.functional as F
torch.set_num_threads(1);torch.set_num_interop_threads(1)
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'results/LGP4';OUT=Path(os.environ['IEC_LGP4_RUN_DIR'])
freeze=json.loads((ROOT/'research/LGP4/DEPLOYMENT_FREEZE.json').read_text())
for n,h in freeze['files'].items():assert hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==h,n
ckpt=torch.load(ROOT/'references/LGP2/prior_head_pusht.pt',map_location='cpu',weights_only=True);w=ckpt['state_dict'];meta=np.load(ROOT/'results/DAC1/02-prospective-source-inputs/metadata.npz')
tree=ast.parse((ROOT/'references/DAC1/runtime/stable_worldmodel/envs/pusht/env.py').read_text());cls=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='PushT');fn=next(n for n in cls.body if isinstance(n,ast.FunctionDef) and n.name=='eval_state');ns={'np':np};exec(compile(ast.Module(body=[fn],type_ignores=[]),'native_source','exec'),ns);dummy=SimpleNamespace(shapes=['T'],variation_space={'block':{'shape':SimpleNamespace(value=0)}},shape_symmetry_angles={})
checks=[];episodes=[];state_count=0;max_head_error=0.;max_init_error=0.;prior_batch_score_differences=[];initial_contexts={}
with torch.inference_mode():
    for file in sorted(BASE.glob('*/cell.json')):
        for e in json.loads(file.read_text()):
            base=file.parent/e['method'];episode=np.load(base/'episode.npz');states=episode['states'];goal=episode['goal'];flags=np.array([ns['eval_state'](dummy,goal,s)[0] for s in states]);state_count+=len(states)
            context=(states[0].copy(),goal.copy(),episode['pixels'][0].copy())
            if e['pair'] in initial_contexts:assert all(np.array_equal(a,b) for a,b in zip(context,initial_contexts[e['pair']]))
            else:initial_contexts[e['pair']]=context
            assert np.array_equal(flags,episode['native_margin']<1);hits=np.flatnonzero(flags);assert bool(len(hits))==e['success'] and e['first_hit_time']==(int(hits[0]) if len(hits) else None)
            assert len(episode['actions'])==e['steps']<=200 and np.isclose(e['terminal_margin'],episode['native_margin'][-1]) and np.isclose(e['minimum_margin'],episode['native_margin'].min())
            generators=[torch.Generator().manual_seed(seed) for seed in (42,43)]
            for q in e['solves']:
                d=base/f'solve-{q["replan"]}';b=dict(np.load(d/'search.npz'));short=np.load(d/'shortlist.npz');pr=np.load(d/'prior.npz');diag=np.load(d/'diagnostics.npz');replay=np.load(d/'replays.npz');index=json.loads((d/'deployed-index.json').read_text())['index']
                x=torch.from_numpy(np.concatenate([pr['current_latent'],pr['goal_latent']],axis=-1))
                x=F.gelu(F.linear(x,w['mlp.0.weight'],w['mlp.0.bias']));x=F.gelu(F.linear(x,w['mlp.2.weight'],w['mlp.2.bias']));x=F.linear(x,w['mlp.4.weight'],w['mlp.4.bias']);mu,raw=x.chunk(2,dim=-1);mu=mu.reshape(1,5,10);sg=(F.softplus(raw)+.05).reshape(1,5,10)
                err=max(float(abs(mu-torch.from_numpy(pr['mean'])).max()),float(abs(sg-torch.from_numpy(pr['sigma'])).max()));max_head_error=max(max_head_error,err);assert err<1e-6
                if e['method']=='U':ref_mean=np.zeros_like(pr['mean']);ref_std=np.ones_like(pr['sigma'])
                elif e['method']=='G':ref_mean=pr['mean'];ref_std=np.ones_like(pr['sigma'])
                else:ref_mean=np.concatenate([np.zeros_like(pr['mean']),pr['mean'] if e['method']=='UG' else np.zeros_like(pr['mean'])]);ref_std=np.ones_like(ref_mean)
                err=max(float(abs(ref_mean-pr['initial_mean']).max()),float(abs(ref_std-pr['initial_std']).max()));max_init_error=max(max_init_error,err);assert err<1e-6
                split=e['method'] in ('UU','UG')
                for start in range(2 if split else 1):
                    generator=generators[start];mean=torch.from_numpy(pr['initial_mean'][start:start+1]).clone();std=torch.from_numpy(pr['initial_std'][start:start+1]).clone()
                    for iteration in range(15 if split else 30):
                        if split:
                            k=15*start+iteration;lo,hi=b['offsets'][k:k+2];raw=b['actions'][lo:hi];score=b['scores'][lo:hi];n=int(hi-lo)
                            assert n==(299 if start==1 and iteration==14 else 300)
                            assert b['iteration_start'][k]==start
                        else:raw=b['actions'][iteration];score=b['scores'][iteration];n=300
                        candidates=torch.randn((1,n,5,10),generator=generator)*std[:,None]+mean[:,None];candidates[:,0]=mean
                        assert np.array_equal(candidates[0].numpy(),raw)
                        idx=torch.topk(torch.from_numpy(score)[None],30,dim=1,largest=False).indices;elite=candidates[torch.arange(1)[:,None],idx];mean=elite.mean(1);std=elite.std(1)
                    assert np.array_equal(mean[0].numpy(),b['means'][start] if split else b['mean'])
                    assert np.array_equal(generator.get_state().numpy(),b['rng_states'][start] if split else b['rng_state'])
                minimum=min(float(b['scores'].min()),float(b['mean_scores'].min()) if split else float(b['mean_score']))
                assert b['scores'].size+(len(b['mean_scores']) if split else 1)==9001
                assert index==int(short['best']) and np.isclose(short['scores'][index],minimum,rtol=1e-5,atol=1e-4)
                if split:
                    for st in range(2):
                        ids=np.flatnonzero(short['source_indices']==-1-st)
                        if len(ids):assert short['scores'][ids[0]]==b['mean_scores'][st]
                    assert np.array_equal(pr['initial_std'],np.ones_like(pr['initial_std']))
                plans=np.concatenate([short['plans'],pr['mean']]);physical=(plans.reshape(-1,2)*meta['action_scale']).astype(np.float32);physical=(physical+meta['action_mean']).astype(np.float32);physical=np.clip(physical,-1,1).reshape(17,25,2);assert np.array_equal(physical,replay['executed_commands'])
                for st,margin,flag in zip(replay['states'],diag['native_margin'],replay['success']):
                    native=np.array([ns['eval_state'](dummy,goal,s)[0] for s in st]);state_count+=len(st);assert np.array_equal(native,margin<1) and np.array_equal(native[1:],flag)
                start=q['start_step'];n=q['executed_steps'];assert np.array_equal(states[start:start+n+1],replay['states'][index,:n+1]) and np.array_equal(episode['actions'][start:start+n],physical[index,:n])
                truth=diag['native_margin'][:16,-1];assert np.isclose(q['selected_physical_regret'],truth[index]-truth.min())
                assert q['candidate_native_hits']==int((diag['native_margin'][:16]<1).any(1).sum()) and q['prior_mean_native_hit']==bool((diag['native_margin'][16]<1).any())
                assert q['search']['history_frames']==(1 if q['replan']==0 else 3)
                if e['method']=='G':
                    assert np.array_equal(pr['mean'][0],b['actions'][0,0]);prior_batch_score_differences.append(float(diag['prior_predicted_ngc']-b['scores'][0,0]))
                checks.append(dict(pair=e['pair'],method=e['method'],replan=q['replan'],passed=True))
            episodes.append(dict(pair=e['pair'],method=e['method'],success=e['success']))
assert {(e['pair'],e['method']) for e in episodes}=={(p,m) for p in (96,97) for m in ('U','G','UU','UG')}
assert len(episodes)==8
report=dict(immutable_prior_mean_verified_from_original_head=True,matched_initial_contexts_exact=True,all_checks_passed=True,episodes=episodes,solves=len(checks),source_native_state_checks=state_count,all_search_candidates_reconstructed_exactly=True,all_execution_prefixes_exact=True,max_independent_head_error=max_head_error,max_independent_initialization_error=max_init_error,prior_single_vs_batch_NGC_score_differences=prior_batch_score_differences,all_frozen_files_unchanged=True,checks=checks,claim='Independent arithmetic/source-conformance audit, not external replication;prior batch-size differences retained.')
(OUT/'verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k not in ('checks','prior_single_vs_batch_NGC_score_differences')},indent=2))

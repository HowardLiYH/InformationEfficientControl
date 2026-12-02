"""Additive evaluator correction for P1's aliased post-search prior tensor.

No controller rerun or deployed decision changes. Original evidence is retained.
"""
import hashlib,json,os,time
from pathlib import Path
import numpy as np
import torch
from pusht_runtime import ROOT,load_model,load_graph,Cost,new_env,info_for,replay,ngc_scores,commands,expand
from prior import FrozenPrior
from diagnostics import native

OUT=Path(os.environ['IEC_LGP2_RUN_DIR']);BASE=ROOT/'results/LGP2'
freeze=json.loads((ROOT/'research/LGP2/DEPLOYMENT_FREEZE.json').read_text())
for path,digest in freeze['files'].items():assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest
model=load_model();ngc=load_graph();cost=Cost(model,ngc);rows=[]
inputs=next(BASE.glob('*/inputs.json')).parent
for f in sorted(BASE.glob('*/cell.json')):
    for ep in json.loads(f.read_text()):
        if ep['method']!='P1':continue
        base=f.parent/'P1';episode=np.load(base/'episode.npz');data=np.load(inputs/f'pair-{ep["pair"]}.npz');goal=data['pixels'][1]
        env=new_env(data['state'][0],data['state'][1]);prior=FrozenPrior(model);at=0
        for q in ep['solves']:
            began=time.process_time();old=base/f'solve-{q["replan"]}';saved=np.load(old/'prior.npz');search=np.load(old/'search.npz');short=np.load(old/'shortlist.npz')
            while at<q['start_step']:
                env.step(episode['actions'][at]);at+=1
                assert np.array_equal(env._get_obs(),episode['states'][at])
            assert np.array_equal(env.render(),episode['pixels'][at])
            mu,sg,metadata=prior.predict(episode['pixels'][at],goal)
            assert np.array_equal(mu.numpy(),saved['initial_mean'])
            assert np.array_equal(sg.numpy(),saved['sigma'])
            assert np.array_equal(mu.numpy()[0],search['actions'][0,0])
            assert np.array_equal(saved['mean'][0],search['mean'])
            info=info_for(list(episode['pixels'][:at+1]),list(episode['actions'][:at]),goal)
            with torch.inference_mode():score=float(cost.get_cost(expand(info,1),mu[:,None])[0,0]);pred=cost.last[0].copy()
            d=OUT/f'pair-{ep["pair"]}'/f'solve-{q["replan"]}';d.mkdir(parents=True)
            actual,g,traces,flags=replay(model,env,mu.numpy(),goal,d);pos,angle,M=native(traces,env.goal_state)
            assert np.array_equal(M[:,1:]<1,flags)
            real=float(ngc_scores(ngc,actual,g)[0]);err=float(np.linalg.norm(pred-actual[0]))
            np.savez_compressed(d/'corrected-prior.npz',mean=mu.numpy(),sigma=sg.numpy(),native_margin=M,native_position=pos,native_angle=angle,predicted=pred,predicted_ngc=score,realized_ngc=real,prediction_error=err)
            updates=dict(prior_mean_terminal_margin=float(M[0,-1]),prior_mean_minimum_margin=float(M.min()),prior_mean_native_hit=bool((M<1).any()),prior_mean_predicted_ngc=score,prior_mean_realized_ngc=real,prior_mean_prediction_error=err,prior_mean_already_shortlisted=any(np.array_equal(commands(x),commands(mu.numpy()[0])) for x in short['plans']))
            row=dict(pair=ep['pair'],method='P1',replan=q['replan'],original_query=str(old.relative_to(ROOT)),corrected_directory=str(d.relative_to(ROOT)),updates=updates,all_reconstruction_checks_passed=True,original_initial_mean_and_first_sample_exact=True,old_diagnostic_equals_fitted_mean=True,single_vs_first_batch_score_difference=score-float(search['scores'][0,0]),new_evaluator_model_sequences=1,new_evaluator_physical_replays=1,new_evaluator_forward_actions=25,cpu_seconds=time.process_time()-began)
            (d/'correction.json').write_text(json.dumps(row,indent=2)+'\n');rows.append(row)
        env.close()
assert len(rows)==22
report=dict(all_checks_passed=True,affected_queries=len(rows),new_evaluator_model_sequences=len(rows),new_evaluator_physical_replays=len(rows),new_evaluator_forward_actions=25*len(rows),original_evidence_unchanged=True,controller_episodes_reexecuted=0,rows=rows,reason='P1 init mean shared storage with prior mu; source CEM writes fitted mean into that storage after search. Initial samples and deployed decisions were correct; post-search prior-only diagnostic used fitted mean. This overlay corrects only evaluator fields.')
(OUT/'prior-diagnostic-corrections.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='rows'},indent=2))

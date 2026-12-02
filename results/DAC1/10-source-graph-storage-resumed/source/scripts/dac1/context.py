"""Prospective source-episode shortlists, simulator labels and oracle headroom."""
import argparse,json,os,time
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
from pusht_runtime import *
from calibration import feature_map
p=argparse.ArgumentParser();p.add_argument('--stage',choices=['development','calibration','evaluation'],required=True);a=p.parse_args()
OUT=Path(os.environ['IEC_DAC1_RUN_DIR']);model=load_model();ngc=load_graph();rows=[]
if a.stage=='development':
    from published import audit
    audit(ROOT,OUT)
if a.stage!='development':
    gate=next((ROOT/'results/DAC1').glob('*/headroom.json'));assert json.loads(gate.read_text())['fit_gate_passed']
if a.stage=='evaluation':assert (ROOT/'research/DAC1/FITTED_ARTIFACT_FREEZE.json').exists()
for p in json.loads((ROOT/'research/DAC1/SPLIT.json').read_text()):
    if p['split']!=a.stage:continue
    began=time.process_time();d=np.load(INPUT/f'pair-{p["pair_id"]}.npz');env=new_env(d['state'][0],d['state'][1]);image=env.render();goal_image=d['pixels'][1]
    cost=Cost(model,ngc);solver=solver_for(cost);directory=OUT/f'pair-{p["pair_id"]}'
    plans,pred,scores,best,search_report=search(cost,solver,info_for([image],[],goal_image),directory)
    real,g,states,flags=replay(model,env,plans,goal_image,directory)
    center=pred+real.mean(0)-pred.mean(0);response=pred.mean(0)+real-real.mean(0)
    candidates={'predicted':pred,'center':center,'response':response,'realized':real};latent_scores={}
    physical_cost=physical(states[:,-1],env.goal_state);native=flags.any(1)
    for mode in ('l2','ngc'):
        for name,z in candidates.items():latent_scores[f'{mode}_{name}']=((z-g)**2).sum(1) if mode=='l2' else ngc_scores(ngc,z,g)
    latent_scores['ngc_predicted']=scores.copy()
    selections={k:int(np.argmin(v)) for k,v in latent_scores.items()};selections['ngc_predicted']=best
    features=feature_map(pred,g,encode(model,[image])[0],plans,scores)
    np.savez_compressed(directory/'labels.npz',features=features,predicted_scores=scores,actual_scores=latent_scores['ngc_realized'],physical=physical_cost,success=native,**latent_scores)
    row=dict(pair=p['pair_id'],source_episode=p['episode_id'],stage=a.stage,selections=selections,
        selected_physical={k:float(physical_cost[i]) for k,i in selections.items()},selected_native_success={k:bool(native[i]) for k,i in selections.items()},
        all_candidate_physical_min=float(physical_cost.min()),native_success_candidates=int(native.sum()),
        predicted_physical_spearman=float(spearmanr(scores,physical_cost).statistic),realized_physical_spearman=float(spearmanr(latent_scores['ngc_realized'],physical_cost).statistic),
        latent_prediction_error_mean=float(np.linalg.norm(real-pred,axis=1).mean()),cpu_seconds=time.process_time()-began,search=search_report)
    (directory/'context.json').write_text(json.dumps(row,indent=2)+'\n');rows.append(row);print('CONTEXT',json.dumps(row),flush=True);env.close()
(OUT/'contexts.json').write_text(json.dumps(rows,indent=2)+'\n')
if a.stage=='development':
    base=np.array([r['selected_physical']['ngc_predicted'] for r in rows]);oracle=np.array([r['selected_physical']['ngc_realized'] for r in rows]);bs=sum(r['selected_native_success']['ngc_predicted'] for r in rows);osuc=sum(r['selected_native_success']['ngc_realized'] for r in rows)
    primary=bool((oracle<base).sum()>=3 and oracle.mean()<base.mean());alternate=bool(osuc>bs and oracle.mean()<=base.mean())
    gate=dict(fit_gate_passed=primary or alternate,primary_gate=primary,alternate_gate=alternate,contexts=len(rows),physical_improvements=int((oracle<base).sum()),predicted_selected_mean_physical=float(base.mean()),realized_selected_mean_physical=float(oracle.mean()),predicted_native_successes=bs,realized_native_successes=osuc,claim='descriptive within-shortlist headroom only; not closed-loop improvement or learnability')
    (OUT/'headroom.json').write_text(json.dumps(gate,indent=2)+'\n');print('GATE',json.dumps(gate),flush=True)

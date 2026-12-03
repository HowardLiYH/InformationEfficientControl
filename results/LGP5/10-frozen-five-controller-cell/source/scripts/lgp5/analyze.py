"""Grouped descriptive analysis; no evaluation-driven refitting or new executions."""
import json,os
from pathlib import Path
import numpy as np
from core import choose,FEATURES
from pusht_runtime import ROOT
OUT=Path(os.environ['IEC_LGP5_RUN_DIR']);freeze=json.loads((ROOT/'research/LGP5/ALLOCATOR_FREEZE.json').read_text());artifact=json.loads((ROOT/freeze['artifact']).read_text());rows=[];depth=[];contexts=[]
for file in sorted((ROOT/'results/LGP5').glob('*/pair-*/context.json')):
 d=json.loads(file.read_text());contexts.append(d)
 for c in d['cells']:
  o={k:d['outputs'][f'cell{c["cell"]}/{k}'] for k in ('U','G','UU','UG','AU','AG','probe')};m={k:v['selected_margin'] for k,v in o.items()};x=c['features'];a,p=choose(x,artifact);current='AG' if x[0]<0 else 'AU';progress='AG' if x[1]>0 else 'AU';oracle=min(('AU','AG','UG'),key=lambda k:m[k]);methods={k:k for k in ('U','G','UU','UG')};methods.update(A=a,current_best=current,progress=progress,static=artifact['static_choice'],allocation_oracle=oracle,all_bank_oracle=min(('U','G','UU','UG','AU','AG'),key=lambda k:m[k]))
  row=dict(pair=d['pair'],group=d['group'],cell=c['cell'],features=x,target=m['AU']-m['AG'],predicted_target=p,choices=methods,margins={k:m[v] for k,v in methods.items()},hits={k:o[v]['selected_hit'] for k,v in methods.items()},availability={k:o[v]['candidate_hits'] for k,v in methods.items()},selection_regret={k:o[v]['selection_regret'] for k,v in methods.items()},marginal_value={k:m['probe']-m[k] for k in ('AU','AG','UG')},allocation_regret=m[a]-m[oracle],fixed_UG_allocation_regret=m['UG']-m[oracle],protection_gap=m[oracle]-min(m[k] for k in ('U','G','UU','UG','AU','AG')),available_union_margin=min(o[v]['best_available_margin'] for v in ('AU','AG','UG')),current_physical_G_minus_U=d['outputs'][f'depth/G{c["seeds"]["G"]}/5']['selected_margin']-d['outputs'][f'depth/U{c["seeds"]["U"]}/5']['selected_margin'])
  rows.append(row)
 for name,o in d['outputs'].items():
  if name.startswith('depth/'):
   _,stream,dep=name.split('/');depth.append(dict(pair=d['pair'],group=d['group'],mode=stream[0],seed=int(stream[1:]),depth=int(dep),margin=o['selected_margin'],hit=o['selected_hit'],predicted_ngc=o['selected_predicted_ngc']))
def corr(a,b):
 a=np.asarray(a);b=np.asarray(b)
 return float(np.corrcoef(a,b)[0,1]) if np.std(a)>1e-10 and np.std(b)>1e-10 else None
summary={}
for group in ('development','calibration','evaluation'):
 rr=[r for r in rows if r['group']==group];ids=sorted({r['pair'] for r in rr});means={}
 for method in rr[0]['margins']:
  means[method]=dict(mean_terminal_margin=float(np.mean([r['margins'][method] for r in rr])),native_hits=sum(r['hits'][method] for r in rr),seed_cells=len(rr),mean_inspected_hits=float(np.mean([r['availability'][method] for r in rr])),mean_selection_regret=float(np.mean([r['selection_regret'][method] for r in rr])))
 summary[group]=dict(source_episodes=len(ids),pair_ids=ids,methods=means,preference_sign_accuracy=float(np.mean([np.sign(r['predicted_target'])==np.sign(r['target']) for r in rr])),target_rmse=float(np.sqrt(np.mean([(r['predicted_target']-r['target'])**2 for r in rr]))),target_correlation=corr([r['predicted_target'] for r in rr],[r['target'] for r in rr]),signal_target_correlations={name:corr([r['features'][j] for r in rr],[r['target'] for r in rr]) for j,name in enumerate(FEATURES)},current_physical_vs_marginal_correlation=corr([-r['current_physical_G_minus_U'] for r in rr],[r['target'] for r in rr]),mean_adaptive_allocation_regret=float(np.mean([r['allocation_regret'] for r in rr])),mean_UG_allocation_regret=float(np.mean([r['fixed_UG_allocation_regret'] for r in rr])))
transitions=[]
for pair in sorted({r['pair'] for r in depth}):
 for mode in ('U','G'):
  for seed in (142,143):
   dd=sorted([r for r in depth if r['pair']==pair and r['mode']==mode and r['seed']==seed],key=lambda r:r['depth'])
   for a,b in zip(dd,dd[1:]):transitions.append(dict(pair=pair,group=a['group'],mode=mode,seed=seed,start=a['depth'],end=b['depth'],physical_gain=a['margin']-b['margin'],predicted_gain=a['predicted_ngc']-b['predicted_ngc'],hit_gain=int(b['hit'])-int(a['hit'])))
closed=[]
for file in (ROOT/'results/LGP5').glob('*/cell.json'):closed+=json.loads(file.read_text())
resource=dict(contexts=len(contexts),streams=4*len(contexts),initial_counterfactual_seed_cells=len(rows),context_sequence_scores=sum(d['streams_model_scoring_sequences'] for d in contexts),recovery_diagnostic_sequence_scores=sum(d.get('additional_recovery_diagnostic_sequences',0) for d in contexts),interrupted_unrecorded_physical_steps_upper_bound=400,context_replay_candidates=sum(d['physical_replay_candidates'] for d in contexts),context_replay_steps=sum(d['physical_replay_steps'] for d in contexts),context_prior_inferences=len(contexts),context_scoring_batches=160*len(contexts),closed_loop_sequences=sum(e['deployed_model_scoring_sequences'] for e in closed),closed_loop_prior_inferences=sum(e['prior_head_inferences'] for e in closed),closed_loop_replay_candidates=sum(e['evaluator_candidates'] for e in closed),closed_loop_replay_steps=sum(e['evaluator_steps'] for e in closed),closed_loop_executed_steps=sum(e['steps'] for e in closed),closed_loop_scoring_batches=sum((31 if e['method'] in ('U','G') else 32)*len(e['solves']) for e in closed),allocation_overhead_cpu=sum(q['search']['allocation_cpu'] for e in closed for q in e['solves']))
residuals=[dict(method=e['method'],replan=q['replan'],previous_observable_residual=e['solves'][i-1]['observable_full_block_residual'],next_selection_regret=q['selection_regret'],marginal_allocation_label_available=False) for e in closed for i,q in enumerate(e['solves']) if i>0]
report=dict(groups=summary,resources=resource,closed_loop=[{k:v for k,v in e.items() if k!='solves'} for e in closed],prediction_improves_but_physical_worsens=sum(t['predicted_gain']>1e-7 and t['physical_gain']< -1e-7 for t in transitions),transitions=len(transitions),nonindependent_seed_cells=True)
for name,data in [('summary',report),('cells',rows),('depth',depth),('depth_transitions',transitions),('observable_residuals',residuals)]: (OUT/f'{name}.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
print(json.dumps(report,indent=2))

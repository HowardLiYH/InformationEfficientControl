"""Evaluator-only readout attribution using saved encoded outcomes; no new rollout."""
import json,os
from pathlib import Path
import numpy as np
from pusht_runtime import ROOT,load_graph,ngc_scores
OUT=Path(os.environ['IEC_LGP5_RUN_DIR']);graph=load_graph();rows=[];objectives=0
for file in sorted((ROOT/'results/LGP5').glob('*/pair-*/context.json')):
 d=json.loads(file.read_text());zs=[];goal=None
 for p in sorted(file.parent.glob('replay-*/replays.npz')):
  r=np.load(p);zs.append(r['actual']);goal=r['goal_z']
 z=np.concatenate(zs);real=ngc_scores(graph,z,goal);objectives+=len(z)
 for c in d['cells']:
  for method in ('U','G','UU','UG','AU','AG'):
   o=d['outputs'][f'cell{c["cell"]}/{method}'];ix=np.asarray(o['unique_indices']);j=int(np.argmin(real[ix]));truth=np.asarray(o['terminal_margins']);pred=np.asarray(o['predicted_scores']);hits=np.asarray(o['native_hits']);sel=o['best'];rows.append(dict(pair=d['pair'],group=d['group'],cell=c['cell'],method=method,selected_margin=o['selected_margin'],selected_hit=o['selected_hit'],realized_ngc_oracle_margin=float(truth[j]),realized_ngc_oracle_hit=bool(hits[j]),physical_oracle_margin=float(truth.min()),available_hit=bool(hits.any()),realized_ngc_selected_index=j,predicted_selected_index=sel,predicted_to_realized_ngc_rmse=float(np.sqrt(np.mean((pred-real[ix])**2)))))
(OUT/'readout.json').write_text(json.dumps(dict(rows=rows,additional_evaluator_ngc_scores=objectives,new_world_model_sequences=0,new_simulator_actions=0),indent=2)+'\n');print('SAVED-OUTCOME NGC DIAGNOSTICS',len(rows),'rows',objectives,'objective evaluations')

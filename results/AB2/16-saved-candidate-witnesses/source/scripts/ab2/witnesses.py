"""Post-hoc replay of already sampled minima; no new search or controller run."""
import json
import os
from pathlib import Path
import numpy as np
import torch
from runtime import ROOT,load_model,diagnostic

OUT=Path(os.environ['IEC_AB2_RUN_DIR']);base=ROOT/'results/AB2'
cells=sorted([(p,json.loads(p.read_text())) for p in base.glob('*/cell.json')],key=lambda pc:(pc[1]['pair'],pc[1]['planner_seed']))
assert len(cells)==10
model=load_model();rows=[]
with torch.inference_mode():
    for path,cell in cells:
        directory=path.parent
        for episode in cell['episodes']:
            mode=episode['mode'];goal=np.load(directory/mode/'episode.npz')['goal']
            for replan,sol in enumerate(episode['solves']):
                sd=directory/mode/f'solve-{replan}'
                best=None
                for iteration,p in enumerate(sorted(sd.glob('iteration-*.npz'))):
                    data=np.load(p);idx=int(np.argmin(data['scores']));value=float(data['scores'][idx])
                    if best is None or value<best[0]:best=(value,iteration,idx,data['actions'][idx].copy())
                value,iteration,idx,plan=best
                assert value==sol['sampled_minimum_score']
                returned=np.load(sd/'returned.npz');own=np.load(directory/mode/f'own-{replan}/data.npz')
                label=f'p{cell["pair"]}-s{cell["planner_seed"]}-{mode}-r{replan}'
                result=diagnostic(model,own['states'][0,0],goal,returned['observation'],returned['goal_image'],
                                  np.stack([plan,returned['actions']]),OUT/label,['saved-sampled-minimum','original-returned-mean'])
                new=np.load(OUT/label/'data.npz')
                assert np.array_equal(new['states'][1],own['states'][-1])
                key='raw' if mode=='B0' else 'effective'
                assert np.isclose(result[0][key+'_score'],value,atol=1e-3,rtol=1e-5)
                rows.append({'pair':cell['pair'],'planner_seed':cell['planner_seed'],'mode':mode,'replan':replan,
                             'selected_iteration':iteration,'selected_candidate':idx,'saved_score':value,
                             'returned_saved_score':sol['predicted_score'],'predicted_residual':sol['optimization_residual'],
                             'physical_error_reduction_px':result[1]['distance_px']-result[0]['distance_px'],
                             'rows':result,'source_solve':str(sd.relative_to(ROOT)),
                             'scope':'Post-hoc fixed-sequence replay; no new planner or counterfactual full episode.'})
                print(label,'physical reduction',rows[-1]['physical_error_reduction_px'],flush=True)
(OUT/'witnesses.json').write_text(json.dumps({'records':rows,'all_checks_passed':True},indent=2)+'\n')

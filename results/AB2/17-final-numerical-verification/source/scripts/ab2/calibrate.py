"""Freeze prespecified nonnegative affine evaluator calibration on pair0 only."""
import hashlib
import json
import os
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
OUT=Path(os.environ['IEC_AB2_RUN_DIR'])
cells=[(p,json.loads(p.read_text())) for p in (ROOT/'results/AB2').glob('*/cell.json')]
assert len(cells)==2 and all(c['pair']==0 for _,c in cells)
assert sorted(c['planner_seed'] for _,c in cells)==[42,43]
x=[];y=[];sources=[]
for p,c in sorted(cells,key=lambda pc:pc[1]['planner_seed']):
    path=p.parent/'common/data.npz';data=np.load(path)
    x.extend(data['actual_scores'].astype(float));y.extend(data['distances'].astype(float)/224)
    sources.append({'path':str(path.relative_to(ROOT)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
x,y=np.asarray(x),np.asarray(y)
centered=x-x.mean();denominator=float(centered@centered)
slope=max(0.,float(centered@(y-y.mean()))/denominator) if denominator>0 else 0.
intercept=float(y.mean()-slope*x.mean())
result={'kind':'nonnegative-affine-least-squares-evaluator-only','slope':slope,'intercept':intercept,
        'development_pair':0,'planner_seeds':[42,43],'n_candidate_records':len(x),
        'sources':sources,'development_rmse':float(np.sqrt(np.mean((slope*x+intercept-y)**2))),
        'evaluation_pairs_not_executed_at_fit':[1,2,3,4],
        'warning':'Neither a population calibration guarantee nor a control intervention; development records are dependent.'}
np.savez_compressed(OUT/'calibration-inputs.npz',actual_scores=x,physical_normalized=y)
(OUT/'calibration.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))

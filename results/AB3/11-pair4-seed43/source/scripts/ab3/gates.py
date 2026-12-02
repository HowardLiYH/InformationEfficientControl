"""Small numerical checks for the only new selection logic and pinned inputs."""
import hashlib
import json
import os
from pathlib import Path
import numpy as np
import torch
from retention import select_record
from runtime import ROOT

out=Path(os.environ['IEC_AB3_RUN_DIR']);fixture=out/'selection-fixture';fixture.mkdir()
mean=np.zeros((5,10),dtype=np.float32)
for i in range(30):
    actions=np.full((3,5,10),i,dtype=np.float32)
    scores=np.array([10.,11.,12.],dtype=np.float32)
    if i in (2,9):scores[1]=3.
    np.savez_compressed(fixture/f'iteration-{i:02d}.npz',actions=actions,scores=scores)
checks={}
actions,score,where=select_record(fixture,mean,2.)
assert where=={'kind':'mean'} and np.array_equal(actions,mean) and score==2.;checks['mean_better']=True
actions,score,where=select_record(fixture,mean,3.)
assert where=={'kind':'mean'};checks['exact_tie_prefers_mean']=True
actions,score,where=select_record(fixture,mean,4.)
assert where=={'kind':'sample','iteration':2,'candidate':1} and score==3.;checks['earliest_best_sample']=True
assert torch.get_num_threads()==torch.get_num_interop_threads()==1
checks['one_numerical_thread']=True
checkpoint=ROOT/'cache/AB1/tworoom-official/weights.pt'
assert hashlib.sha256(checkpoint.read_bytes()).hexdigest()=='566f223624ea4bfb39dbfe6ae731198dd6ea73b7b8919fed6b1ecafca810f7dd'
checks['frozen_checkpoint']=True
inputs=json.loads((ROOT/'results/AB2/01-source-pairs/inputs.json').read_text())
for row in inputs['pairs']:
    path=ROOT/f'results/AB2/01-source-pairs/pair-{row["pair_id"]}.npz'
    assert hashlib.sha256(path.read_bytes()).hexdigest()==row['input_sha256']
checks['all_five_source_input_hashes']=True
out.joinpath('checks.json').write_text(json.dumps({'all_checks_passed':True,'checks':checks},indent=2)+'\n')
print(json.dumps(checks))

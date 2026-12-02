"""Read only cached full action columns to check training versus evaluation units."""
import hashlib
import json
import os
from pathlib import Path
import h5py
import hdf5plugin  # noqa: F401
import numpy as np
import torch
from remote_h5 import RangeFile

ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_AB2_RUN_DIR'])
torch.set_num_threads(1);torch.set_num_interop_threads(1)
tree=json.loads((ROOT/'results/AB1/access/nfwm-tree.txt').read_text())
arrays=[];splits=[]
for split in ['train','eval']:
    name=f'datasets/tworooms/{split}.h5';size=next(x['size'] for x in tree if x['path']==name)
    # cap=0 prohibits any network acquisition; AB1 already cached these columns.
    remote=RangeFile('https://invalid.example/no-network',size,ROOT/f'cache/AB1/ranges-{split}',cap=0)
    with h5py.File(remote,'r') as f:
        raw=np.asarray(f['action'][:]);valid=raw[np.isfinite(raw).all(axis=1)]
    arrays.append(valid)
    splits.append({'split':split,'raw_sha256':hashlib.sha256(raw.tobytes()).hexdigest(),
                   'finite_rows':len(valid),'minimum':valid.min(axis=0).tolist(),'maximum':valid.max(axis=0).tolist(),
                   'strictly_outside_physical_bounds':int((np.abs(valid)>1).sum()),
                   'above_1e_minus_6_tolerance':int((np.abs(valid)>1+1e-6).sum())})
data=np.concatenate(arrays)
t=torch.from_numpy(data)
training_mean=t.mean(0);training_std=t.std(0)
reference=np.load(ROOT/'results/AB1/05-mapped-source-input-extraction/inputs.npz')
from sklearn.preprocessing import StandardScaler
ev=StandardScaler().fit(data)
assert np.allclose(ev.mean_,reference['action_mean'],atol=1e-12,rtol=1e-12)
assert np.allclose(ev.scale_,reference['action_scale'],atol=1e-10,rtol=1e-10)
train_norm=((t-training_mean)/training_std).numpy()
eval_norm=ev.transform(data)
result={'splits':splits,'finite_rows':len(data),'original_lewm_training_mean':training_mean.tolist(),
        'original_lewm_training_unbiased_std':training_std.tolist(),'evaluation_mean':ev.mean_.tolist(),
        'evaluation_population_std':ev.scale_.tolist(),
        'maximum_normalized_difference_on_recorded_actions':float(np.abs(train_norm-eval_norm).max()),
        'training_std_source':'references/AB2/lewm/utils.py:get_column_normalizer (torch.std, default correction=1)',
        'evaluation_source':'references/AB2/lewm/eval.py (sklearn StandardScaler population variance)',
        'scope':'Source-convention reconstruction using the source-preserving mirror; exact checkpoint training run statistics/split are not bundled or independently certified.',
        'changed_planner_scaler':False,'all_checks_passed':True}
(OUT/'training-action-audit.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))

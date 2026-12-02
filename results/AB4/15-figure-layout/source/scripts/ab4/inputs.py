"""Extract four prospectively selected offset75 source slices by bounded HTTP byte ranges."""
import hashlib
import json
import os
from pathlib import Path
import h5py
import hdf5plugin  # noqa: F401
import numpy as np
from remote_h5 import RangeFile

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(os.environ['IEC_AB4_RUN_DIR'])
mapping = json.loads((ROOT/'results/AB1/access/tworoom-split_manifest.json').read_text())
mapping['eval_source_episodes'] = mapping['test_source_episodes']
pairfile = ROOT/'references/AB3/ngc/pairs/tworoom/offset75-seed0.json'
pairs = json.loads((ROOT/'results/AB4/01-published-outcomes/published.json').read_text())['selected_pairs']
rev = json.loads((ROOT/'results/AB1/access/nfwm-info.json').read_text())['sha']
tree = json.loads((ROOT/'results/AB1/access/nfwm-tree.txt').read_text())
scaler = np.load(ROOT/'results/AB1/05-mapped-source-input-extraction/inputs.npz')
report = []
for split in ['train', 'eval']:
    selected = [p for p in pairs if p['episode_id'] in mapping[split+'_source_episodes']]
    if not selected:
        continue
    cache = ROOT/f'cache/AB4/ranges-{split}'
    cache.mkdir(parents=True, exist_ok=True)
    for old in (ROOT/f'cache/AB3/ranges-{split}').glob('*.bin'):
        new = cache/old.name
        if not new.exists():
            os.link(old, new)  # immutable byte blocks; never change an existing block
    name = f'datasets/tworooms/{split}.h5'
    size = next(x['size'] for x in tree if x['path'] == name)
    remote = RangeFile(f'https://huggingface.co/datasets/PeterLiZijia/nfwm/resolve/{rev}/{name}', size, cache)
    with h5py.File(remote, 'r') as f:
        for p in selected:
            local = mapping[split+'_source_episodes'].index(p['episode_id'])
            offset, length = int(f['ep_offset'][local]), int(f['ep_len'][local])
            start, goal = p['start_step'], p['start_step']+75
            assert length > goal
            sl = slice(offset+start, offset+goal+1)
            raw = {key: np.asarray(f[key][sl]) for key in ['pixels','action','pos_agent','pos_target','proprio','observation','step_idx','ep_idx']}
            raw.update(action_mean=scaler['action_mean'], action_scale=scaler['action_scale'])
            dest = OUT/f'pair-{p["pair_id"]}.npz'
            np.savez_compressed(dest, **raw)
            report.append(dict(p, goal_step=goal, local_episode=local, mirror_split=split, offset=offset, length=length,
                               input_sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),
                               physical_start=raw['pos_agent'][0].tolist(), physical_goal=raw['pos_agent'][-1].tolist(),
                               checkpoint_training_holdout_verified=False))
            print('EXTRACTED', p, flush=True)
    (OUT/f'{split}-ranges.json').write_text(json.dumps(remote.requests, indent=2)+'\n')
(OUT/'additional-inputs.json').write_text(json.dumps({'pairs': sorted(report,key=lambda r:r['pair_id']), 'pair_source_sha256':hashlib.sha256(pairfile.read_bytes()).hexdigest(), 'model_training_overlap':'Not certified held out. Mirror splits are not original checkpoint training membership.'}, indent=2)+'\n')
assert len(report) == 4

# Independent source-state replay, using unchanged AB2 tolerances.
from runtime import new_env
fidelity=[]
for pair in [0,2,3,4]:
    data=np.load(OUT/f'pair-{pair}.npz')
    env=new_env(data['pos_agent'][0],data['pos_agent'][-1])
    states=[env.agent_position.numpy().copy()];frames=[env.render()]
    for action in data['action'][:-1]:
        env.step(action);states.append(env.agent_position.numpy().copy());frames.append(env.render())
    state_error=float(np.max(np.abs(np.asarray(states)-data['pos_agent'])))
    pixel_error=int(np.max(np.abs(np.asarray(frames).astype(np.int16)-data['pixels'].astype(np.int16))))
    fidelity.append({'pair':pair,'state_max_error':state_error,'pixel_max_error':pixel_error})
    assert state_error<=1e-5 and pixel_error<=1
(OUT/'fidelity.json').write_text(json.dumps({'checks_passed':True,'pairs':fidelity},indent=2)+'\n')

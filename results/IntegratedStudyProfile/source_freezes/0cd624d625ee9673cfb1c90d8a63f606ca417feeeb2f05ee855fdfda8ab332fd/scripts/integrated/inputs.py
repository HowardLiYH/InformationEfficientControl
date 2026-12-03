"""Only the first three frozen development inputs; no evaluation reads."""
import hashlib,json,os
from pathlib import Path
import numpy as np
import h5py,hdf5plugin
from fast_ranges import SessionRangeFile
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_PROFILE_RUN_DIR'])
lock=json.loads((ROOT/'research/IntegratedStudy/Profiling/COHORT_LOCK.json').read_text())
selected=lock['access_this_cycle'];assert len(selected)==3
dev={x['episode_id'] for x in lock['split']['development']};forbidden={x['episode_id'] for k in ('calibration','evaluation') for x in lock['split'][k]}
assert all(x['episode_id'] in dev and x['episode_id'] not in forbidden and x['start_step'] is not None for x in selected)
lookup=json.loads((ROOT/'results/DAC1/06-indexed-prospective-inputs/lookup.json').read_text())
access=json.loads((ROOT/'results/DAC1/01-source-access/access.json').read_text());rev=access['mirror_revision']
tree=json.loads((ROOT/'results/AB1/access/nfwm-tree.txt').read_text());graph=json.loads(next((ROOT/'results/DAC1').glob('*/graph.json')).read_text())
files={};remotes={};records=[]
try:
    for part in sorted({lookup[str(p['episode_id'])]['split'] for p in selected}):
        name=f'datasets/pusht/{part}.h5';size=next(x['size'] for x in tree if x['path']==name)
        cache=ROOT/f'cache/IntegratedStudyProfile/ranges-{part}';cache.mkdir(parents=True,exist_ok=True)
        for old in (ROOT/f'cache/DAC1/ranges-{part}').glob('*.bin'):
            if not (cache/old.name).exists():os.link(old,cache/old.name)
        remote=SessionRangeFile(f'https://huggingface.co/datasets/PeterLiZijia/nfwm/resolve/{rev}/{name}',size,cache,cap=150_000_000)
        remotes[part]=remote;files[part]=h5py.File(remote,'r')
    for idx,p in enumerate(selected):
        assert p['episode_id'] in graph['excluded_source_episodes']
        row=lookup[str(p['episode_id'])];start=row['offset']+p['start_step'];goal=start+100;f=files[row['split']]
        values={k:np.stack([f[k][start],f[k][goal]]) for k in ('pixels','state','proprio')}
        s,g=values['state'];native_pos=np.linalg.norm(g[:4]-s[:4]);angle=abs((g[4]-s[4]+np.pi)%(2*np.pi)-np.pi)
        assert not(native_pos<20 and angle<np.pi/9),'source nontrivial-start predicate'
        dest=OUT/f'D{idx}.npz';np.savez_compressed(dest,**values)
        records.append(dict(p,context=f'D{idx}',source_rows=[start,goal],mirror_split=row['split'],sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),native_start_unsolved=True))
        print('INPUT',idx,p['episode_id'],flush=True)
    (OUT/'inputs.json').write_text(json.dumps(dict(pairs=records,mirror_revision=rev,evaluation_accessed=False,calibration_accessed=False,certified_checkpoint_holdout=False),indent=2)+'\n')
finally:
    for f in files.values():f.close()
    for part,r in remotes.items():(OUT/f'{part}-ranges.json').write_text(json.dumps(r.requests,indent=2)+'\n')

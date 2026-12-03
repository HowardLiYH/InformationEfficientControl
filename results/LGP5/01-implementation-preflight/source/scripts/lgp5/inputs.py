"""Selectively retrieve only frozen new source start/goal observations."""
import hashlib,json,os
from pathlib import Path
import numpy as np
import h5py,hdf5plugin
from fast_ranges import SessionRangeFile
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_LGP5_RUN_DIR'])
prior=ROOT/'results/DAC1/06-indexed-prospective-inputs'
lookup=json.loads((prior/'lookup.json').read_text());access=json.loads((ROOT/'results/DAC1/01-source-access/access.json').read_text());rev=access['mirror_revision']
tree=json.loads((ROOT/'results/AB1/access/nfwm-tree.txt').read_text());selected=json.loads((ROOT/'research/LGP5/SPLIT.json').read_text())['all_new_sources']
graph=json.loads(next((ROOT/'results/DAC1').glob('*/graph.json')).read_text());assert all(p['episode_id'] in graph['excluded_source_episodes'] for p in selected)
files={};remotes={};records=[]
try:
    for partition in sorted({lookup[str(p['episode_id'])]['split'] for p in selected}):
        name=f'datasets/pusht/{partition}.h5';size=next(x['size'] for x in tree if x['path']==name);cache=ROOT/f'cache/LGP5/ranges-{partition}';cache.mkdir(parents=True,exist_ok=True)
        # Read-only reuse via hardlinks; SessionRangeFile never rewrites a present block.
        for old in (ROOT/f'cache/DAC1/ranges-{partition}').glob('*.bin'):
            if not (cache/old.name).exists():os.link(old,cache/old.name)
        r=SessionRangeFile(f'https://huggingface.co/datasets/PeterLiZijia/nfwm/resolve/{rev}/{name}',size,cache,cap=150_000_000)
        remotes[partition]=r;files[partition]=h5py.File(r,'r')
    for p in selected:
        row=lookup[str(p['episode_id'])];f=files[row['split']];start=row['offset']+p['start_step'];goal=start+100
        assert p['start_step']+100<row['length']
        values={k:np.stack([f[k][start],f[k][goal]]) for k in ('pixels','state','proprio')}
        dest=OUT/f'pair-{p["pair_id"]}.npz';np.savez_compressed(dest,**values)
        records.append(dict(p,mirror_split=row['split'],source_rows=[start,goal],source_episode_length=row['length'],goal_is_episode_end=p['start_step']+100==row['length']-1,graph_excluded=True,sha256=hashlib.sha256(dest.read_bytes()).hexdigest()))
        print('SOURCE INPUT',p['pair_id'],flush=True)
    (OUT/'inputs.json').write_text(json.dumps(dict(pairs=records,mirror_revision=rev,original_source_audit='research/DAC1/SOURCE_AND_PROTOCOL_AUDIT.md',checkpoint_training_holdout=False,local_future_outcomes_accessed=False),indent=2)+'\n')
finally:
    for f in files.values():f.close()
    for part,r in remotes.items():(OUT/f'{part}-ranges.json').write_text(json.dumps(r.requests,indent=2)+'\n')

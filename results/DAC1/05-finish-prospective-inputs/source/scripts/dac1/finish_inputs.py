"""Resume the bounded source-only transfer, preserving the timed-out attempt."""
import hashlib,json,os
from pathlib import Path
import numpy as np
import h5py,hdf5plugin
from fast_ranges import SessionRangeFile
from prefetch import prefetch
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_DAC1_RUN_DIR']);PRIOR=ROOT/'results/DAC1/02-prospective-source-inputs'
access=json.loads((ROOT/'results/DAC1/01-source-access/access.json').read_text());rev=access['mirror_revision'];lookup=json.loads((PRIOR/'lookup.json').read_text())
tree=json.loads((ROOT/'results/AB1/access/nfwm-tree.txt').read_text());files={};remotes={}
for split in ('train','eval'):
    name=f'datasets/pusht/{split}.h5';size=next(x['size'] for x in tree if x['path']==name)
    r=SessionRangeFile(f'https://huggingface.co/datasets/PeterLiZijia/nfwm/resolve/{rev}/{name}',size,ROOT/f'cache/DAC1/ranges-{split}',cap=150_000_000)
    files[split]=h5py.File(r,'r');remotes[split]=r
for filename in ('metadata.npz','lookup.json'):os.link(PRIOR/filename,OUT/filename)
records=[]
for p in json.loads((ROOT/'research/DAC1/SPLIT.json').read_text()):
    row=lookup[str(p['episode_id'])];dest=OUT/f'pair-{p["pair_id"]}.npz';old=PRIOR/dest.name
    if old.exists():os.link(old,dest)
    else:
        f=files[row['split']];r=remotes[row['split']];start=row['offset']+p['start_step'];goal=start+100
        blocks=set()
        for key in ('pixels','state','proprio'):
            for j in (start,goal):
                coord=(j,)+(0,)*(f[key].ndim-1);chunk=f[key].id.get_chunk_info_by_coord(coord)
                blocks.update(range(chunk.byte_offset//r.block*r.block,(chunk.byte_offset+chunk.size-1)//r.block*r.block+1,r.block))
        prefetch(r,blocks)
        np.savez_compressed(dest,**{k:np.stack([f[k][start],f[k][goal]]) for k in ('pixels','state','proprio')})
    records.append(dict(p,mirror_split=row['split'],sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),reused=old.exists()))
    print('INPUT',p['pair_id'],flush=True)
    for split,r in remotes.items():(OUT/f'{split}-ranges.json').write_text(json.dumps(r.requests,indent=2)+'\n')
for f in files.values():f.close()
(OUT/'inputs.json').write_text(json.dumps(dict(pairs=records,metadata_checks_source=str(PRIOR.relative_to(ROOT)),checkpoint_training_holdout=False),indent=2)+'\n')

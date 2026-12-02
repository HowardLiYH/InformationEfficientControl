"""Source metadata, original-order scaler and prospective start/goal observations."""
import hashlib,json,os,time
from pathlib import Path
import numpy as np
import h5py,hdf5plugin
from sklearn.preprocessing import StandardScaler
from fast_ranges import SessionRangeFile
from prefetch import prefetch
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_DAC1_RUN_DIR'])
access=json.loads((ROOT/'results/DAC1/01-source-access/access.json').read_text());rev=access['mirror_revision']
mapping=json.loads((ROOT/'results/DAC1/01-source-access/split-manifest.json').read_text());mapping['eval_source_episodes']=mapping['test_source_episodes']
tree=json.loads((ROOT/'results/AB1/access/nfwm-tree.txt').read_text());integrity=json.loads((ROOT/'results/DAC1/01-source-access/logical-integrity.json').read_text())
files={};remotes={};lookup={};arrays={};metadata={}
for split in ('train','eval'):
    name=f'datasets/pusht/{split}.h5';size=next(x['size'] for x in tree if x['path']==name)
    r=SessionRangeFile(f'https://huggingface.co/datasets/PeterLiZijia/nfwm/resolve/{rev}/{name}',size,ROOT/f'cache/DAC1/ranges-{split}',cap=200_000_000)
    f=h5py.File(r,'r');files[split]=f;remotes[split]=r
    lengths=np.asarray(f['ep_len']);offsets=np.asarray(f['ep_offset'])
    assert len(lengths)==len(mapping[split+'_source_episodes'])
    for local,ep in enumerate(mapping[split+'_source_episodes']):lookup[ep]=dict(split=split,local=local,offset=int(offsets[local]),length=int(lengths[local]))
    # Pre-fetch only compressed action chunks, not full image data.
    blocks=set()
    for chunk_i in range(f['action'].id.get_num_chunks()):
        info=f['action'].id.get_chunk_info(chunk_i)
        blocks.update(range(info.byte_offset//r.block*r.block,(info.byte_offset+info.size-1)//r.block*r.block+1,r.block))
    prefetch(r,blocks);arrays[split]=np.asarray(f['action'])
    for key,values in [('ep_len',lengths),('ep_offset',offsets),('action',arrays[split])]:
        assert hashlib.sha256(values.tobytes()).hexdigest()==integrity[name]['columns'][key]['sha256']
    metadata[split]=dict(lengths=lengths.tolist(),offsets=offsets.tolist(),columns={k:dict(shape=list(f[k].shape),chunks=f[k].chunks) for k in f.keys()})
assert sorted(lookup)==list(range(18685))
lengths=np.array([lookup[i]['length'] for i in range(18685)]);offsets=np.r_[0,np.cumsum(lengths)[:-1]]
action=np.empty((int(lengths.sum()),2),np.float32)
for ep,row in lookup.items():action[offsets[ep]:offsets[ep]+row['length']]=arrays[row['split']][row['offset']:row['offset']+row['length']]
valid=action[~np.isnan(action).any(axis=1)];scaler=StandardScaler().fit(valid)
np.savez_compressed(OUT/'metadata.npz',lengths=lengths,offsets=offsets,action_mean=scaler.mean_,action_scale=scaler.scale_)
(OUT/'lookup.json').write_text(json.dumps(lookup)+'\n')
selected=json.loads((ROOT/'research/DAC1/SPLIT.json').read_text());records=[]
for p in selected:
    row=lookup[p['episode_id']];f=files[row['split']];r=remotes[row['split']];start=row['offset']+p['start_step'];goal=start+100;assert p['start_step']+100<row['length']
    blocks=set()
    for j in (start,goal):
        info=f['pixels'].id.get_chunk_info_by_coord((j,0,0,0));blocks.update(range(info.byte_offset//r.block*r.block,(info.byte_offset+info.size-1)//r.block*r.block+1,r.block))
    prefetch(r,blocks)
    values={k:np.asarray(f[k][[start,goal]]) for k in ('pixels','state','proprio')}
    np.savez_compressed(OUT/f'pair-{p["pair_id"]}.npz',**values)
    records.append(dict(p,**row,source_rows=[start,goal],sha256=hashlib.sha256((OUT/f'pair-{p["pair_id"]}.npz').read_bytes()).hexdigest()))
    print('INPUT',p['pair_id'],p['split'],flush=True)
for split,f in files.items():f.close();(OUT/f'{split}-ranges.json').write_text(json.dumps(remotes[split].requests,indent=2)+'\n')
(OUT/'inputs.json').write_text(json.dumps(dict(pairs=records,metadata=metadata,action_count=len(valid),action_mean=scaler.mean_.tolist(),action_scale=scaler.scale_.tolist(),all_action_and_metadata_mirror_hashes_verified=True,checkpoint_training_holdout=False),indent=2)+'\n')
print('All metadata/action checks passed;19 source pairs extracted.')

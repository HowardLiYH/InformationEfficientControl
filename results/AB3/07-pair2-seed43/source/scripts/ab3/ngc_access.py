"""Source-defined NGC node sampling and bounded selective-access CPU pilot."""
import ast
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
import shutil
import time
from types import SimpleNamespace
import typing
import warnings
import h5py
import hdf5plugin  # noqa: F401
import numpy as np
import torch
from runtime import ROOT, load_model, transform, new_env
from remote_h5 import RangeFile

OUT=Path(os.environ['IEC_AB3_RUN_DIR'])
mapping=json.loads((ROOT/'results/AB1/access/tworoom-split_manifest.json').read_text())
mapping['eval_source_episodes']=mapping['test_source_episodes']
rev=json.loads((ROOT/'results/AB1/access/nfwm-info.json').read_text())['sha']
tree=json.loads((ROOT/'results/AB1/access/nfwm-tree.txt').read_text())
files={};remotes={};metadata={};lookup={}
for split in ['train','eval']:
    cache=ROOT/f'cache/AB3/ranges-{split}';cache.mkdir(parents=True,exist_ok=True)
    for phase in ['AB1','AB2']:
        for old in (ROOT/f'cache/{phase}/ranges-{split}').glob('*.bin'):
            if not (cache/old.name).exists():os.link(old,cache/old.name)
    name=f'datasets/tworooms/{split}.h5';size=next(x['size'] for x in tree if x['path']==name)
    remote=RangeFile(f'https://huggingface.co/datasets/PeterLiZijia/nfwm/resolve/{rev}/{name}',size,cache,cap=150_000_000)
    f=h5py.File(remote,'r');files[split]=f;remotes[split]=remote
    lengths=np.asarray(f['ep_len']);offsets=np.asarray(f['ep_offset'])
    assert len(lengths)==len(mapping[split+'_source_episodes'])
    for local,ep in enumerate(mapping[split+'_source_episodes']):
        lookup[ep]=(split,local,int(offsets[local]),int(lengths[local]))
    metadata[split]={'episode_count':len(lengths),'rows':len(f['pixels']),
                     'pixel_shape':list(f['pixels'].shape),'pixel_chunks':list(f['pixels'].chunks),
                     'pixel_compression':f['pixels'].compression,'lengths':lengths.tolist(),'offsets':offsets.tolist()}
assert sorted(lookup)==list(range(len(lookup)))
lengths=np.array([lookup[e][3] for e in range(len(lookup))])
offsets=np.r_[0,np.cumsum(lengths)[:-1]]
clips=SimpleNamespace(lengths=lengths,offsets=offsets,frameskip=5,num_steps=4)
clips.clip_indices=[(ep,start) for ep,length in enumerate(lengths) if length>=20 for start in range(length-20+1)]
# Execute the installed source random_split and pinned author sampling functions.
source=ROOT/'cache/AB1/deps/stable_pretraining/data/utils.py'
fn=next(n for n in ast.parse(source.read_text()).body if isinstance(n,ast.FunctionDef) and n.name=='random_split')
ns=dict(math=math,warnings=warnings,itertools=itertools,randperm=torch.randperm,
        default_generator=torch.default_generator,Subset=torch.utils.data.Subset,cast=typing.cast,Sequence=typing.Sequence)
future=ast.ImportFrom(module='__future__',names=[ast.alias(name='annotations')],level=0)
exec(compile(ast.fix_missing_locations(ast.Module(body=[future,fn],type_ignores=[])),str(source),'exec'),ns)
source_nodes=ROOT/'references/AB2/ngc/ngc/nodes.py'
functions=[n for n in ast.parse(source_nodes.read_text()).body if isinstance(n,ast.FunctionDef) and n.name in ('training_clips','sample_rows')]
node_ns={'np':np,'torch':torch,'spt':SimpleNamespace(data=SimpleNamespace(random_split=ns['random_split']))}
exec(compile(ast.Module(body=functions,type_ignores=[]),str(source_nodes),'exec'),node_ns)
train=node_ns['training_clips'](SimpleNamespaceProxy:=type('ClipProxy',(),{'__len__':lambda self:len(self.clip_indices)} )(),.9,3072) if False else None
# Minimal source-compatible object, with no image dataset reconstruction.
class ClipMetadata:
    def __len__(self):return len(self.clip_indices)
proxy=ClipMetadata();proxy.__dict__.update(clips.__dict__)
train=node_ns['training_clips'](proxy,.9,3072)
pair_paths=[ROOT/'references/AB2/pairs/offset25-seed0.json']+[ROOT/f'references/AB3/ngc/pairs/tworoom/offset{o}-seed0.json' for o in [50,75]]
excluded={p['episode_id'] for path in pair_paths for p in json.loads(path.read_text())['pairs']}
rows=node_ns['sample_rows'](proxy,train,excluded,5000,0)
episodes=np.searchsorted(offsets,rows,side='right')-1;steps=rows-offsets[episodes]
assert len(np.unique(episodes))==5000 and not set(episodes)&excluded
records=[];needed={s:set() for s in files};compressed_bytes=0
for original,ep,step in zip(rows,episodes,steps):
    split,local,off,length=lookup[int(ep)];mirror_row=off+int(step)
    pixel=files[split]['pixels'];chunk=pixel.id.get_chunk_info_by_coord((mirror_row,0,0,0))
    assert chunk.byte_offset is not None
    compressed_bytes+=chunk.size
    for block in range(chunk.byte_offset//262144,(chunk.byte_offset+chunk.size-1)//262144+1):needed[split].add(block*262144)
    records.append({'original_row':int(original),'episode':int(ep),'step':int(step),
                    'split':split,'mirror_row':mirror_row,'chunk_offset':chunk.byte_offset,'chunk_size':chunk.size})
(OUT/'node-selection.json').write_text(json.dumps(records,indent=2)+'\n')
np.savez_compressed(OUT/'source-metadata.npz',lengths=lengths,offsets=offsets,train_clip_ids=train,rows=rows)
transfer={s:sum(min(262144,remotes[s].size-b) for b in blocks if not (remotes[s].cache/f'{b:014d}.bin').exists()) for s,blocks in needed.items()}
report={'source_revision':rev,'source_episode_count':len(lookup),'original_rows':int(lengths.sum()),
        'clip_count':len(proxy),'training_clip_count':len(train),'excluded_episode_count':len(excluded),
        'node_count':5000,'distinct_episodes':5000,'node_seed':0,'training_seed':3072,
        'metadata':metadata,'projected_new_range_bytes':transfer,'compressed_selected_chunk_bytes':compressed_bytes,
        'source_sample_function_sha256':hashlib.sha256(source_nodes.read_bytes()).hexdigest(),
        'training_split_function_sha256':hashlib.sha256(source.read_bytes()).hexdigest()}
(OUT/'access.json').write_text(json.dumps(report,indent=2)+'\n')
pilot=np.linspace(0,4999,32,dtype=int);images=[];positions=[];diffs=[]
access_cpu,access_wall=time.process_time(),time.monotonic()
for i in pilot:
    r=records[i];f=files[r['split']];row=r['mirror_row']
    image=np.asarray(f['pixels'][row]);position=np.asarray(f['pos_agent'][row])
    images.append(image);positions.append(position)
    rendered=new_env(position,position).render()
    delta=np.abs(rendered.astype(np.int16)-image.astype(np.int16))
    diffs.append(int(delta.max()));assert delta.max()<=1
    print('PILOT NODE',int(i),'episode',r['episode'],'pixel max',int(delta.max()),flush=True)
report.update(pilot_access_cpu_seconds=time.process_time()-access_cpu,pilot_access_wall_seconds=time.monotonic()-access_wall)
model=load_model();encode_cpu=time.process_time();encode_wall=time.monotonic()
with torch.inference_mode():
    z=model.encode({'pixels':transform(np.asarray(images))[:,None]})['emb'][:,0].numpy()
report.update(pilot_encode_cpu_seconds=time.process_time()-encode_cpu,pilot_encode_wall_seconds=time.monotonic()-encode_wall)
with torch.inference_mode():
    separate=np.concatenate([model.encode({'pixels':transform(np.asarray(images)[j:j+1])[:,None]})['emb'][:,0].numpy() for j in range(2)])
report['batch_vs_single_max_error']=float(np.max(np.abs(z[:2]-separate)))
assert np.allclose(z[:2],separate,atol=1e-4,rtol=1e-5)
np.savez_compressed(OUT/'pilot.npz',node_indices=pilot,source_pixels=images,source_positions=positions,latents=z)
report.update(pilot_count=32,pilot_max_render_difference=max(diffs),
              estimated_5000_encoding_cpu_seconds=report['pilot_encode_cpu_seconds']*5000/32,
              estimated_5000_access_cpu_seconds=report['pilot_access_cpu_seconds']*5000/32,
              estimated_5000_access_wall_seconds=report['pilot_access_wall_seconds']*5000/32,
              free_bytes=shutil.disk_usage(ROOT).free,all_pilot_checks_passed=True)
for split,f in files.items():
    f.close();(OUT/f'{split}-ranges.json').write_text(json.dumps(remotes[split].requests,indent=2)+'\n')
(OUT/'access.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='metadata'},indent=2))

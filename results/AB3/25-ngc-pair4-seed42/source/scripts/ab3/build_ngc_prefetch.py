"""Faithful 5000-node NGC reconstruction, source observations, official model."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import time
import h5py
import hdf5plugin  # noqa: F401
import numpy as np
import torch
from runtime import ROOT, load_model, transform
from fast_ranges import SessionRangeFile
from prefetch import prefetch

OUT=Path(os.environ['IEC_AB3_RUN_DIR'])
prior=ROOT/'results/AB3/15-ngc-full-source-graph/source-images'
reused_count=json.loads((prior.parent/'progress.json').read_text())['encoded_nodes']
pilot_dir=next((ROOT/'results/AB3').glob('*/pilot.npz')).parent
selection=json.loads((pilot_dir/'node-selection.json').read_text());assert len(selection)==5000
access=json.loads((pilot_dir/'access.json').read_text());rev=access['source_revision']
tree=json.loads((ROOT/'results/AB1/access/nfwm-tree.txt').read_text())
files={};remotes={}
for split in ['train','eval']:
    name=f'datasets/tworooms/{split}.h5';size=next(x['size'] for x in tree if x['path']==name)
    remote=SessionRangeFile(f'https://huggingface.co/datasets/PeterLiZijia/nfwm/resolve/{rev}/{name}',size,
                           ROOT/f'cache/AB3/ranges-{split}',cap=3_800_000_000 if split=='train' else 500_000_000)
    files[split]=h5py.File(remote,'r');remotes[split]=remote
model=load_model();latents=[];images_dir=OUT/'source-images';images_dir.mkdir();hashes=[]
cpu_start,wall_start=time.process_time(),time.monotonic()
pilot=np.load(pilot_dir/'pilot.npz');pilot_lookup={int(j):i for i,j in enumerate(pilot['node_indices'])}
for low in range(0,5000,32):
    assert shutil.disk_usage(ROOT).free>=5*1024**3
    old_batch=prior/f'batch-{low//32:03d}.npz'
    if low<reused_count and old_batch.exists():
        old=np.load(old_batch)
        assert np.array_equal(old['node_indices'],np.arange(low,min(low+32,5000)))
        latents.append(old['latents'].copy())
        hashes.extend(hashlib.sha256(image.tobytes()).hexdigest() for image in old['pixels'])
        # Hardlink immutable completed scientific records; no rewrite.
        os.link(old_batch,images_dir/old_batch.name)
        continue
    needed={s:set() for s in files}
    for index in range(low,min(low+32,5000)):
        record=selection[index];split=record['split']
        chunk=files[split]['pixels'].id.get_chunk_info_by_coord((record['mirror_row'],0,0,0))
        assert chunk.byte_offset is not None
        needed[split].update(range(chunk.byte_offset//262144*262144,(chunk.byte_offset+chunk.size-1)//262144*262144+1,262144))
    for split,blocks in needed.items():prefetch(remotes[split],blocks)
    images=[]
    for index in range(low,min(low+32,5000)):
        record=selection[index]
        image=np.asarray(files[record['split']]['pixels'][record['mirror_row']])
        if index in pilot_lookup:assert np.array_equal(image,pilot['source_pixels'][pilot_lookup[index]])
        images.append(image);hashes.append(hashlib.sha256(image.tobytes()).hexdigest())
    images=np.asarray(images)
    with torch.inference_mode():z=model.encode({'pixels':transform(images)[:,None]})['emb'][:,0].numpy()
    latents.append(z)
    np.savez_compressed(images_dir/f'batch-{low//32:03d}.npz',node_indices=np.arange(low,low+len(images)),pixels=images,latents=z)
    for split,r in remotes.items():(OUT/f'{split}-ranges.json').write_text(json.dumps(r.requests,indent=2)+'\n')
    elapsed_cpu=time.process_time()-cpu_start;count=low+len(images)
    progress={'encoded_nodes':count,'cpu_seconds':elapsed_cpu,'wall_seconds':time.monotonic()-wall_start,
              'new_range_bytes':sum(r.transferred for r in remotes.values()),'free_bytes':shutil.disk_usage(ROOT).free}
    (OUT/'progress.json').write_text(json.dumps(progress,indent=2)+'\n')
    print('NODES',json.dumps(progress),flush=True)
    # Access/encoding projection only; never inspect planning outcomes.
    if count-reused_count>=1024:assert elapsed_cpu*(5000-reused_count)/(count-reused_count)+90<640,'Projected build CPU exceeds reserved feasibility cap'
for f in files.values():f.close()
z=np.concatenate(latents);assert z.shape==(5000,192) and np.isfinite(z).all()
assert np.allclose(z[pilot['node_indices']],pilot['latents'],atol=1e-4,rtol=1e-5)
np.savez_compressed(OUT/'nodes.npz',latents=z,rows=np.array([r['original_row'] for r in selection]))
(OUT/'node-image-sha256.json').write_text(json.dumps(hashes,indent=2)+'\n')
source=ROOT/'references/ApplicationBridge/ngc/ngc/graph.py'
spec=importlib.util.spec_from_file_location('author_ngc_graph',source);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
graph_cpu,graph_wall=time.process_time(),time.monotonic()
nodes,distance,bridges=module.build_graph(z,15,'mutual')
assert np.isfinite(distance).all() and np.allclose(distance,distance.T) and np.allclose(np.diag(distance),0)
distance32=distance.astype(np.float32)
graph_cache=ROOT/'cache/AB3/ngc-graph.npz'
np.savez_compressed(graph_cache,nodes=nodes.astype(np.float32),graph_distance=distance32)
report={'status':'complete reconstructed graph; not recovered author artifact','node_count':5000,'neighbors':15,'anchors':4,
        'rule':'mutual','bridges':bridges,'source_selection':str((pilot_dir/'node-selection.json').relative_to(ROOT)),
        'source_graph_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
        'checkpoint_sha256':hashlib.sha256((ROOT/'cache/AB1/tworoom-official/weights.pt').read_bytes()).hexdigest(),
        'graph_distance_float32_sha256':hashlib.sha256(distance32.tobytes()).hexdigest(),
        'node_latents_sha256':hashlib.sha256(z.tobytes()).hexdigest(),
        'pilot_node_latent_max_difference':float(np.max(np.abs(z[pilot['node_indices']]-pilot['latents']))),
        'graph_cpu_seconds':time.process_time()-graph_cpu,'graph_wall_seconds':time.monotonic()-graph_wall,
        'cpu_seconds_including_encoding_graph_compression':time.process_time()-cpu_start,
        'wall_seconds':time.monotonic()-wall_start,'new_range_bytes':sum(r.transferred for r in remotes.values()),
        'graph_cache_path':str(graph_cache.relative_to(ROOT)),'graph_cache_sha256':hashlib.sha256(graph_cache.read_bytes()).hexdigest(),
        'cache_is_derivable_from_committed_node_latents':True,'async_io_connections':4,'scientific_workers':1,'numerical_threads':1,'free_bytes':shutil.disk_usage(ROOT).free}
(OUT/'graph.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))

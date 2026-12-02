"""Original 5000-node recipe on pinned PushT observations; bounded transport cache."""
import ast,hashlib,itertools,json,math,os,shutil,time,typing,warnings
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import torch,h5py,hdf5plugin
from pusht_runtime import ROOT,INPUT,load_model,encode,module
from fast_ranges import SessionRangeFile
from prefetch import prefetch
from range_batch import BatchRangeFile,fetch_images
OUT=Path(os.environ['IEC_DAC1_RUN_DIR']);startcpu=time.process_time();startwall=time.monotonic()
meta=np.load(INPUT/'metadata.npz');lengths=meta['lengths'];offsets=meta['offsets'];lookup=json.loads((INPUT/'lookup.json').read_text())
class ClipMetadata:
    def __len__(self):return len(self.clip_indices)
clips=ClipMetadata();clips.lengths=lengths;clips.offsets=offsets;clips.frameskip=5;clips.num_steps=4
clips.clip_indices=[(ep,s) for ep,n in enumerate(lengths) if n>=20 for s in range(n-20+1)]
source=ROOT/'cache/AB1/deps/stable_pretraining/data/utils.py';fn=next(n for n in ast.parse(source.read_text()).body if isinstance(n,ast.FunctionDef) and n.name=='random_split')
ns=dict(math=math,warnings=warnings,itertools=itertools,randperm=torch.randperm,default_generator=torch.default_generator,Subset=torch.utils.data.Subset,cast=typing.cast,Sequence=typing.Sequence)
future=ast.ImportFrom(module='__future__',names=[ast.alias(name='annotations')],level=0)
exec(compile(ast.fix_missing_locations(ast.Module(body=[future,fn],type_ignores=[])),str(source),'exec'),ns)
source=ROOT/'references/AB2/ngc/ngc/nodes.py';fns=[n for n in ast.parse(source.read_text()).body if isinstance(n,ast.FunctionDef) and n.name in ('training_clips','sample_rows')]
nn={'np':np,'torch':torch,'spt':SimpleNamespace(data=SimpleNamespace(random_split=ns['random_split']))};exec(compile(ast.Module(body=fns,type_ignores=[]),str(source),'exec'),nn)
train=nn['training_clips'](clips,.9,3072)
excluded={p['episode_id'] for o in (25,50,100) for p in json.loads((ROOT/f'references/DAC1/offset{o}-seed0.json').read_text())['pairs']}
rows=nn['sample_rows'](clips,train,excluded,5000,0);eps=np.searchsorted(offsets,rows,side='right')-1;steps=rows-offsets[eps]
assert len(set(eps))==5000 and not set(eps)&excluded
selection=[dict(original_row=int(r),episode=int(ep),step=int(s),split=lookup[str(ep)]['split'],mirror_row=lookup[str(ep)]['offset']+int(s)) for r,ep,s in zip(rows,eps,steps)]
(OUT/'node-selection.json').write_text(json.dumps(selection,indent=2)+'\n');np.savez_compressed(OUT/'sampling.npz',train_clip_ids=train,rows=rows)
del clips,train
access=json.loads((ROOT/'results/DAC1/01-source-access/access.json').read_text());rev=access['mirror_revision'];tree=json.loads((ROOT/'results/AB1/access/nfwm-tree.txt').read_text());files={};remotes={}
for split in ('train','eval'):
    name=f'datasets/pusht/{split}.h5';size=next(x['size'] for x in tree if x['path']==name)
    r=BatchRangeFile(f'https://huggingface.co/datasets/PeterLiZijia/nfwm/resolve/{rev}/{name}',size,ROOT/f'cache/DAC1/graph-ranges-{split}',cap=8_000_000_000)
    files[split]=h5py.File(r,'r');remotes[split]=r
    print('SOURCE',split,files[split]['pixels'].shape,files[split]['pixels'].chunks,flush=True)
model=load_model();images_dir=OUT/'source-images';images_dir.mkdir();latents=[];hashes=[];encode_cpu=0
prior=ROOT/'results/DAC1/07-source-ngc-graph'
assert json.loads((prior/'node-selection.json').read_text())==selection
prior2=ROOT/'results/DAC1/08-batched-source-ngc-graph'
assert json.loads((prior2/'node-selection.json').read_text())==selection
prior3=ROOT/'results/DAC1/09-source-ngc-graph-resumed'
assert json.loads((prior3/'node-selection.json').read_text())==selection
for low in range(0,5000,32):
    batch=selection[low:low+32]
    old=prior/'source-images'/f'batch-{low//32:03d}.npz'
    if (prior2/'source-images'/old.name).exists():old=prior2/'source-images'/old.name
    if (prior3/'source-images'/old.name).exists():old=prior3/'source-images'/old.name
    if old.exists():
        data=np.load(old);images=data['pixels'];z=data['latents']
        if low==0:
            assert json.loads((prior3/'transport-audit.json').read_text())['bitwise_equal']
            (OUT/'transport-audit.json').write_text(json.dumps(dict(reused_verified_audit=str((prior3/'transport-audit.json').relative_to(ROOT)),images_compared=32,bitwise_equal=True))+'\n')
    else:
        images,rounds=fetch_images(files,remotes,batch)
        if not (OUT/'new-transport-audit.json').exists():
            direct=np.asarray([files[r['split']]['pixels'][r['mirror_row']] for r in batch]);assert np.array_equal(direct,images)
            (OUT/'new-transport-audit.json').write_text(json.dumps(dict(new_images_compared=len(images),bitwise_equal=True,range_rounds=rounds))+'\n')
        t=time.process_time();z=encode(model,images);encode_cpu+=time.process_time()-t
    latents.append(z);hashes.extend(hashlib.sha256(i.tobytes()).hexdigest() for i in images)
    if old.exists():os.link(old,images_dir/old.name)
    else:np.savez_compressed(images_dir/f'batch-{low//32:03d}.npz',pixels=images,latents=z,node_indices=np.arange(low,low+len(images)))
    # Only DAC1's reproducible transport blocks are evicted; scientific files persist.
    for split,r in remotes.items():
        paths=sorted(r.cache.glob('*.bin'),key=lambda p:p.stat().st_mtime);total=sum(p.stat().st_size for p in paths)
        for p in paths:
            if total<=8_000_000:break
            total-=p.stat().st_size;p.unlink()
        (OUT/f'{split}-ranges.json').write_text(json.dumps(r.requests,indent=2)+'\n')
    progress=dict(nodes=low+len(images),cpu_seconds=time.process_time()-startcpu,encoding_cpu_seconds=encode_cpu,wall_seconds=time.monotonic()-startwall,transferred=sum(r.transferred for r in remotes.values()),free_bytes=shutil.disk_usage(ROOT).free)
    (OUT/'progress.json').write_text(json.dumps(progress,indent=2)+'\n');print('GRAPH',json.dumps(progress),flush=True)
    if low+len(images)==256:
        assert encode_cpu*5000/256+120<400,'Full graph CPU projection exceeds feasibility allocation'
for f in files.values():f.close()
z=np.concatenate(latents);assert z.shape==(5000,192)
np.savez_compressed(OUT/'nodes.npz',latents=z,rows=rows);(OUT/'node-image-sha256.json').write_text(json.dumps(hashes)+'\n')
t=time.process_time();graph=module('dac1_author_graph','references/ApplicationBridge/ngc/ngc/graph.py');nodes,distance,bridges=graph.build_graph(z,15,'mutual')
assert np.isfinite(distance).all() and np.allclose(distance,distance.T) and np.allclose(np.diag(distance),0)
g=ROOT/'cache/DAC1/ngc-graph.npz';d32=distance.astype(np.float32);li=np.tril_indices(5000);upper_i,upper_j=np.where(np.triu(d32!=d32.T,1))
np.savez_compressed(g,nodes=nodes.astype(np.float32),lower=d32[li],upper_i=upper_i,upper_j=upper_j,upper_values=d32[upper_i,upper_j])
packed=np.load(g);restored=np.zeros_like(d32);restored[li]=packed['lower'];restored=restored+np.tril(restored,-1).T;restored[upper_i,upper_j]=packed['upper_values'];assert np.array_equal(restored,d32)
report=dict(status='reconstructed source-recipe graph; not recovered author artifact',node_count=5000,neighbors=15,anchors=4,rule='mutual',bridges=bridges,excluded_source_episodes=sorted(excluded),source_node_file_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),graph_sha256=hashlib.sha256(g.read_bytes()).hexdigest(),node_latents_sha256=hashlib.sha256(z.tobytes()).hexdigest(),graph_cpu_seconds=time.process_time()-t,cpu_seconds=time.process_time()-startcpu,wall_seconds=time.monotonic()-startwall,transferred=sum(r.transferred for r in remotes.values()),free_bytes=shutil.disk_usage(ROOT).free)
report.update(distance_storage='lossless lower triangle plus any asymmetric float32 entries',packed_roundtrip_bitwise_exact=True,asymmetric_entries=len(upper_i),full_distance_float32_sha256=hashlib.sha256(d32.tobytes()).hexdigest())
(OUT/'graph.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))

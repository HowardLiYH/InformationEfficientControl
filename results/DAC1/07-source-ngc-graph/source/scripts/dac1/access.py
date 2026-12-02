"""Pinned metadata/checkpoint acquisition and dependency inventory; no outcomes."""
import hashlib,importlib.util,json,os,shutil,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_DAC1_RUN_DIR']);CACHE=ROOT/'cache/DAC1';records=[]
def get(url,name,maxbytes=2_000_000):
    with urllib.request.urlopen(url,timeout=60) as r:
        raw=r.read(maxbytes+1);assert len(raw)<=maxbytes
    (OUT/name).write_bytes(raw);records.append(dict(url=url,path=name,sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw)));return json.loads(raw)
model=get('https://huggingface.co/api/models/quentinll/lewm-pusht','model-info.json')
tree=get(f'https://huggingface.co/api/models/quentinll/lewm-pusht/tree/{model["sha"]}?recursive=true&expand=false','model-tree.json')
get(f'https://huggingface.co/quentinll/lewm-pusht/resolve/{model["sha"]}/config.json','model-config.json')
dataset=get('https://huggingface.co/api/datasets/quentinll/lewm-pusht','original-dataset-info.json')
get(f'https://huggingface.co/api/datasets/quentinll/lewm-pusht/tree/{dataset["sha"]}?recursive=true&expand=false','original-dataset-tree.json')
rev=json.loads((ROOT/'results/AB1/access/nfwm-info.json').read_text())['sha']
get(f'https://huggingface.co/datasets/PeterLiZijia/nfwm/resolve/{rev}/datasets/pusht/split_manifest.json','split-manifest.json')
get(f'https://huggingface.co/datasets/PeterLiZijia/nfwm/resolve/{rev}/datasets/pusht/eval_manifest.json','eval-manifest.json')
get(f'https://huggingface.co/datasets/PeterLiZijia/nfwm/resolve/{rev}/datasets/_manifests/logical_integrity.json','logical-integrity.json')
weight=next(x for x in tree if x['path']=='weights.pt');assert weight['size']<100_000_000
dest=CACHE/'pusht-official';dest.mkdir(exist_ok=True)
assert shutil.disk_usage(ROOT).free-weight['size']>=5*1024**3
url=f'https://huggingface.co/quentinll/lewm-pusht/resolve/{model["sha"]}/weights.pt'
if not (dest/'weights.pt').exists():
    with urllib.request.urlopen(url,timeout=60) as r, (dest/'weights.pt').open('wb') as f:
        while data:=r.read(1024*1024):f.write(data)
assert (dest/'weights.pt').stat().st_size==weight['size']
digest=hashlib.sha256((dest/'weights.pt').read_bytes()).hexdigest();assert digest==weight['lfs']['oid']
shutil.copyfile(OUT/'model-config.json',dest/'config.json')
dependencies={n:bool(importlib.util.find_spec(n)) for n in ['pymunk','pygame','cv2','shapely','torch','h5py','hdf5plugin']}
report=dict(checkpoint_revision=model['sha'],checkpoint_sha256=digest,checkpoint_bytes=weight['size'],original_dataset_revision=dataset['sha'],mirror_revision=rev,dependencies=dependencies,files=records,free_bytes=shutil.disk_usage(ROOT).free)
(OUT/'access.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='files'},indent=2))

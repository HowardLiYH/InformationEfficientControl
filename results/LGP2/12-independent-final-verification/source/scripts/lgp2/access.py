"""Bounded official artifact acquisition; no dataset or executable pickle load."""
import hashlib,json,os,shutil,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_LGP2_RUN_DIR']);CACHE=ROOT/'cache/LGP2/prism';CACHE.mkdir(parents=True,exist_ok=True)
url='https://huggingface.co/api/models/YuhaiW/prism-jepa-pusht?blobs=true'
with urllib.request.urlopen(url,timeout=60) as f:meta=json.load(f)
(OUT/'hf-metadata.json').write_text(json.dumps(meta,indent=2)+'\n');revision=meta['sha'];files=[];total=0
for name in ('prior_head_pusht.pt','lewm_object.ckpt'):
    entry=next(x for x in meta['siblings'] if x['rfilename']==name);size=entry.get('size',entry.get('lfs',{}).get('size'));assert size and size<80_000_000
    target=CACHE/name;part=target.with_suffix(target.suffix+'.part');assert not target.exists()
    source=f'https://huggingface.co/YuhaiW/prism-jepa-pusht/resolve/{revision}/{name}?download=true';digest=hashlib.sha256();n=0
    with urllib.request.urlopen(source,timeout=60) as f,part.open('wb') as dest:
        while True:
            chunk=f.read(1024*1024)
            if not chunk:break
            n+=len(chunk);total+=len(chunk);assert total<90_000_000 and n<=size and shutil.disk_usage(ROOT).free>5*1024**3
            digest.update(chunk);dest.write(chunk)
    assert n==size
    expected=entry.get('lfs',{}).get('sha256');assert expected is None or digest.hexdigest()==expected
    part.rename(target);files.append(dict(name=name,bytes=n,sha256=digest.hexdigest(),lfs_sha256=expected,source=source));print('ARTIFACT',name,n,flush=True)
report=dict(repository='YuhaiW/prism-jepa-pusht',revision=revision,files=files,total_bytes=total,full_dataset_downloaded=False)
(OUT/'access.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))

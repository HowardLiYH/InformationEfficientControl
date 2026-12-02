"""Read-only transport audit: reuse a public CDN connection, verify byte ranges."""
import hashlib
import json
import os
from pathlib import Path
import time
from urllib.parse import urlparse
import requests

ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_AB3_RUN_DIR'])
rev=json.loads((ROOT/'results/AB1/access/nfwm-info.json').read_text())['sha']
tree=json.loads((ROOT/'results/AB1/access/nfwm-tree.txt').read_text())
records=[]
for split in ['train','eval']:
    cache=ROOT/f'cache/AB3/ranges-{split}';available=sorted(cache.glob('*.bin'))
    chosen=[available[0],available[len(available)//2],available[-1]]
    name=f'datasets/tworooms/{split}.h5';size=next(x['size'] for x in tree if x['path']==name)
    base=f'https://huggingface.co/datasets/PeterLiZijia/nfwm/resolve/{rev}/{name}'
    session=requests.Session();cdn=None
    for i,path in enumerate(chosen):
        start=int(path.stem);end=min(start+262144,size)-1
        url=base+f'?ab3_speed={start}' if i==0 else cdn
        t=time.monotonic();r=session.get(url,headers={'Range':f'bytes={start}-{end}'},timeout=40)
        expected=f'bytes {start}-{end}/{size}';valid=r.status_code==206 and r.headers.get('Content-Range')==expected
        match=valid and r.content==path.read_bytes()
        records.append({'split':split,'request':i,'cdn_reuse':i>0,'status':r.status_code,
                        'range_valid':valid,'cached_bytes_match':match,'bytes':len(r.content),
                        'wall_seconds':time.monotonic()-t,'host':urlparse(r.url).hostname})
        if i==0:
            assert match,records[-1]
            cdn=r.url
        elif not match:break
    session.close()
(OUT/'transport.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps(records,indent=2))

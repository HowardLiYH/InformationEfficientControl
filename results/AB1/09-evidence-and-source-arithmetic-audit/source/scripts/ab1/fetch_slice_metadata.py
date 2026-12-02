import hashlib,json,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'results/AB1/access'
def fetch(url,path):
    with urllib.request.urlopen(url,timeout=45) as r:data=r.read(2_000_001)
    assert len(data)<2_000_001
    path.write_bytes(data);return json.loads(data)
info=fetch('https://huggingface.co/api/datasets/PeterLiZijia/nfwm',OUT/'nfwm-info.json');rev=info['sha']
for name in ['split_manifest.json','eval_manifest.json']:
    fetch(f'https://huggingface.co/datasets/PeterLiZijia/nfwm/resolve/{rev}/datasets/tworooms/{name}',OUT/('tworoom-'+name))
print('NFWM revision',rev)
for name in ['split_manifest.json','eval_manifest.json']:
    obj=json.loads((OUT/('tworoom-'+name)).read_text());print(name,str(obj)[:2200])

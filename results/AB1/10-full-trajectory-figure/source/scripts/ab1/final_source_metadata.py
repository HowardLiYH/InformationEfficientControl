import hashlib,json,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'results/AB1/access'
urls={
 'tworoom-checkpoint-tree':'https://huggingface.co/api/models/quentinll/lewm-tworooms/tree/77adaae0bc31deab21c93740d1f8bb947cd0bdec?recursive=true',
 'pets-commit':'https://api.github.com/repos/kchua/handful-of-trials/commits/master',
 'nfwm-pinned-card':'https://huggingface.co/datasets/PeterLiZijia/nfwm/raw/6ea3ba8f4614b9741cea10e7c12b7ea95f691b1a/README.md',
}
for name,url in urls.items():
 with urllib.request.urlopen(url,timeout=40) as response:data=response.read(2_000_001)
 assert len(data)<=2_000_000
 (OUT/(name+'.txt')).write_bytes(data)
 print(name,len(data))
tree=json.loads((OUT/'tworoom-checkpoint-tree.txt').read_text());entry=next(x for x in tree if x['path']=='weights.pt')
actual=hashlib.sha256((ROOT/'cache/AB1/tworoom-official/weights.pt').read_bytes()).hexdigest();assert actual==entry['lfs']['oid']
pin=json.loads((OUT/'pets-commit.txt').read_text())['sha'];url=f'https://raw.githubusercontent.com/kchua/handful-of-trials/{pin}/dmbrl/misc/optimizers/cem.py'
with urllib.request.urlopen(url,timeout=40) as response:data=response.read(100_000)
(ROOT/'references/AB1/pets_cem.py').write_bytes(data)
(OUT/'final_source_verification.json').write_text(json.dumps({'checkpoint_sha256_matches_pinned_LFS':True,'checkpoint_sha256':actual,'pets_commit':pin,'pets_cem_url':url,'pets_cem_sha256':hashlib.sha256(data).hexdigest()},indent=2)+'\n')

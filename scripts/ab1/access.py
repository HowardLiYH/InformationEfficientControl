"""Read-only upstream access inventory; bounded metadata, no model execution."""
import hashlib
import json
from pathlib import Path
import time
import urllib.request

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'results/AB1/access'
URLS = {
    'ngc-tree': 'https://api.github.com/repos/youzunzhi/ngc-latent-manifold/git/trees/1312d35b62d7f643af494ae3954c10725cfab1ca?recursive=1',
    'ngc-releases': 'https://api.github.com/repos/youzunzhi/ngc-latent-manifold/releases',
    'checkpoint-tree': 'https://huggingface.co/api/models/Zunzhi/ngc-checkpoints/tree/c62f91b9d6012766191776ba589591b4cb357854?recursive=true',
    'reacher-original-tree': 'https://huggingface.co/api/datasets/quentinll/lewm-reacher/tree/e70a080d0d04c6072123c9ebd343acf7fff28dbf?recursive=true',
    'reacher-converted-info': 'https://huggingface.co/api/datasets/fracapuano/lewm-reacher',
    'reacher-converted-card': 'https://huggingface.co/datasets/fracapuano/lewm-reacher/raw/main/README.md',
    'reacher-converted-tree': 'https://huggingface.co/api/datasets/fracapuano/lewm-reacher/tree/main?recursive=true',
    'reacher-converted-parquet': 'https://datasets-server.huggingface.co/parquet?dataset=fracapuano/lewm-reacher',
    'reacher-converted-rows': 'https://datasets-server.huggingface.co/rows?dataset=fracapuano/lewm-reacher&config=default&split=train&offset=0&length=1',
    'tworoom-original-tree': 'https://huggingface.co/api/datasets/quentinll/lewm-tworooms/tree/6903a2de048b13819d812da0b4dd661290bc01e4?recursive=true',
    'tworoom-converted-card': 'https://huggingface.co/datasets/fracapuano/lewm-tworooms/raw/main/README.md',
}

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    records=[]
    for name, url in URLS.items():
        dest=OUT/(name+'.txt')
        if dest.exists():
            continue
        start=time.monotonic()
        row={'name':name,'url':url,'retrieved_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())}
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'InformationEfficientControl-AB1-source-audit'})
            with urllib.request.urlopen(req,timeout=35) as response:
                data=response.read(2_000_001)
                if len(data)>2_000_000: raise ValueError('metadata size ceiling')
                row.update(status=response.status,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
                dest.write_bytes(data)
        except Exception as exc:
            row['error']=repr(exc)
        row['wall_seconds']=time.monotonic()-start
        records.append(row)
        print(name,row.get('status',row.get('error')),row.get('bytes'),flush=True)
    with (OUT/'access.jsonl').open('a') as f:
        for row in records:f.write(json.dumps(row)+'\n')

if __name__=='__main__':main()

"""Bounded public source/checkpoint fetch; no training or execution."""
import hashlib,io,json,shutil,tarfile,urllib.request
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2];C=ROOT/'cache/AB1';OUT=ROOT/'results/AB1/access'
def get(url,max_bytes):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url,timeout=35) as r:
                data=r.read(max_bytes+1)
                assert len(data)<=max_bytes
                return data
        except Exception:
            if attempt==2:raise

def main():
    entries=[]
    def record(path,url,data):
        path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
        entries.append({'path':str(path.relative_to(ROOT)),'url':url,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
        (OUT/'runtime_downloads.json').write_text(json.dumps(entries,indent=2)+'\n')
    # Same simulator, model and planner dependency used by NGC.
    pin='4506b1a40c4e9feacdac4150903480afe101639f'
    url=f'https://api.github.com/repos/galilai-group/stable-worldmodel/git/trees/{pin}?recursive=1'
    data=get(url,1_000_000);record(OUT/'swm-tree.json',url,data)
    selected=[x for x in json.loads(data)['tree'] if x['type']=='blob' and
              (x['path'] in ['LICENSE','pyproject.toml'] or
               x['path'].startswith(('stable_worldmodel/wm/','stable_worldmodel/planning/','stable_worldmodel/envs/two_room/')) or
               x['path'] in ['stable_worldmodel/utils.py','stable_worldmodel/policy.py'])]
    for x in selected:
        rel=x['path'];url=f'https://raw.githubusercontent.com/galilai-group/stable-worldmodel/{pin}/{rel}'
        local=C/'swm'/rel
        data=local.read_bytes() if local.exists() else get(url,500_000)
        assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==x['sha']
        record(local,url,data)
    for kind,url in {
        'tworoom-official-model':'https://huggingface.co/api/models/quentinll/lewm-tworooms',
        'tworoom-converted-info':'https://huggingface.co/api/datasets/fracapuano/lewm-tworooms',
        'tworoom-converted-tree':'https://huggingface.co/api/datasets/fracapuano/lewm-tworooms/tree/main?recursive=true',
        'nfwm-card':'https://huggingface.co/datasets/PeterLiZijia/nfwm/raw/main/README.md',
        'nfwm-tree':'https://huggingface.co/api/datasets/PeterLiZijia/nfwm/tree/main?recursive=true',
    }.items():
        try:record(OUT/(kind+'.txt'),url,get(url,2_000_000))
        except Exception as e:entries.append({'url':url,'error':repr(e)})
    # Fetch the precise original LeWM model for the single fallback.
    info=json.loads((OUT/'tworoom-official-model.txt').read_text());rev=info['sha']
    for name,cap in [('config.json',100_000),('weights.pt',80_000_000)]:
        assert shutil.disk_usage(ROOT).free>5*1024**3+cap,'5 GiB operational reserve'
        url=f'https://huggingface.co/quentinll/lewm-tworooms/resolve/{rev}/{name}'
        record(C/'tworoom-official'/name,url,get(url,cap))
    (OUT/'runtime_downloads.json').write_text(json.dumps(entries,indent=2)+'\n')
    print(json.dumps(entries,indent=2))
if __name__=='__main__':main()

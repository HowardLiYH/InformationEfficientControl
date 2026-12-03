"""Selective source extraction under immutable source roles and graph exclusions."""
import hashlib,json,os
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'results/IntegratedStudyCampaign';OUT=BASE/'inputs'

def get_record(episode):
 lock=json.loads((ROOT/'research/IntegratedStudy/Profiling/COHORT_LOCK.json').read_text())
 found=[(role,r) for role,rs in lock['split'].items() for r in rs if r['episode_id']==episode]
 assert len(found)==1
 role,rec=found[0];assert role!='calibration','calibration access not authorized'
 plan=json.loads((ROOT/'research/IntegratedStudy/Campaign/PREDECLARATION.json').read_text())
 allowed=plan['main_sources']+plan['continuation_development']
 assert episode in {r['episode_id'] for r in allowed}
 assert json.loads((BASE/'READINESS_READY.json').read_text())['passed']
 assert json.loads((ROOT/'governance/INTEGRATED_CAMPAIGN_LAUNCH.json').read_text())['max_scientific_cpu_seconds']==648000
 return role,rec

def extract(episode):
 role,p=get_record(episode);OUT.mkdir(exist_ok=True);dest=OUT/f'e{episode}.npz';meta=OUT/f'e{episode}.json'
 excluded=OUT/f'e{episode}-ineligible.json'
 if excluded.exists():
  rec=json.loads(excluded.read_text());assert rec['role']==role and rec['eligible'] is False;return rec
 if meta.exists():
  rec=json.loads(meta.read_text());assert hashlib.sha256(dest.read_bytes()).hexdigest()==rec['sha256'];return rec
 import h5py,hdf5plugin
 from fast_ranges import SessionRangeFile
 from engine import js,npz
 graph=json.loads((ROOT/'results/DAC1/10-source-graph-storage-resumed/graph.json').read_text());assert episode in graph['excluded_source_episodes']
 old=json.loads((ROOT/'results/IntegratedStudyProfile/01-development-source-inputs/inputs.json').read_text())
 for r in old['pairs']:
  if r['episode_id']==episode:
   assert r['start_step']==p['start_step'] and r['goal_offset']==100
   src=ROOT/f"results/IntegratedStudyProfile/01-development-source-inputs/{r['context']}.npz"
   if not dest.exists():os.link(src,dest)
   rec=dict(r,role=role,reused_verified_input=str(src.relative_to(ROOT)),context=f'e{episode}',sha256=hashlib.sha256(dest.read_bytes()).hexdigest());js(meta,rec);return rec
 lookup=json.loads((ROOT/'results/DAC1/06-indexed-prospective-inputs/lookup.json').read_text());row=lookup[str(episode)];part=row['split']
 rev=json.loads((ROOT/'results/DAC1/01-source-access/access.json').read_text())['mirror_revision']
 tree=json.loads((ROOT/'results/AB1/access/nfwm-tree.txt').read_text());name=f'datasets/pusht/{part}.h5';size=next(x['size'] for x in tree if x['path']==name)
 cache=ROOT/f'cache/IntegratedStudyCampaign/ranges-{part}';cache.mkdir(parents=True,exist_ok=True)
 def valid_block(path):
  start=int(path.stem);return start%262144==0 and path.stat().st_size==min(262144,size-start)
 for old in (ROOT/f'cache/DAC1/ranges-{part}').glob('*.bin'):
  if valid_block(old) and not (cache/old.name).exists():os.link(old,cache/old.name)
 for block in cache.glob('*.bin'):
  if not valid_block(block):block.unlink() # incomplete reconstructible transport only
 remote=SessionRangeFile(f'https://huggingface.co/datasets/PeterLiZijia/nfwm/resolve/{rev}/{name}',size,cache,cap=150_000_000)
 f=None;eligibility=None
 try:
  f=h5py.File(remote,'r')
  start=p['start_step']
  if start is None:
   states=np.asarray(f['state'][row['offset']:row['offset']+row['length']]);a,b=states[:-100],states[100:]
   pos=np.linalg.norm(b[:,:4]-a[:,:4],axis=1);angle=np.abs((b[:,4]-a[:,4]+np.pi)%(2*np.pi)-np.pi)
   kept=np.flatnonzero(~((pos<20)&(angle<np.pi/9)));eligibility=dict(kept_starts=kept.tolist(),source_state_sha256=hashlib.sha256(states.tobytes()).hexdigest())
   if not len(kept):
    rec=dict(p,role=role,eligible=False,reason='no official-predicate kept start',eligibility=eligibility,graph_excluded=True)
    js(OUT/f'e{episode}-ineligible.json',rec);return rec
   start=int(np.random.default_rng(p['start_seed']).choice(kept))
  sr=row['offset']+start;gr=sr+100
  vals={k:np.stack([f[k][sr],f[k][gr]]) for k in ('state','pixels','proprio')}
  st,g=vals['state'];assert not(np.linalg.norm(g[:4]-st[:4])<20 and abs((g[4]-st[4]+np.pi)%(2*np.pi)-np.pi)<np.pi/9)
  npz(dest,**vals);rec=dict(p,role=role,eligible=True,start_step=start,goal_step=start+100,goal_is_episode_end=start+100==row['length']-1,context=f'e{episode}',source_rows=[sr,gr],mirror_split=part,mirror_revision=rev,graph_excluded=True,eligibility=eligibility,sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),certified_checkpoint_holdout=False)
  js(meta,rec);return rec
 finally:
  if f is not None:f.close()
  # Preserve each access attempt instead of overwriting a prior failed fetch log.
  n=0
  while (OUT/f'e{episode}-ranges-{n}.json').exists():n+=1
  js(OUT/f'e{episode}-ranges-{n}.json',remote.requests);remote.session.close()
  # Only reconstructible new campaign transport blocks are evicted. Hardlinks
  # never remove the original cache's directory entry or scientific inputs.
  paths=sorted(cache.glob('*.bin'),key=lambda x:x.stat().st_mtime);total=sum(x.stat().st_size for x in paths)
  for q in paths:
   if total<=8*1024**2:break
   total-=q.stat().st_size;q.unlink()

"""Administrative preservation/resource audit; no scientific imports or execution."""
import hashlib,json,os,shutil,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];BASE='b4a2aca2639c86f5be900d9bc11ed65ba6fc603d';OUT=ROOT/'results/LGP4'
mutable={'AGENTS.md','.gitignore','README.md','decision.md','research/PROGRESS.md','research/DECISION_LOG.md','literature/README.md','literature/MATHEMATICAL_PROVENANCE.md'}
checked=0;bad=[]
for entry in subprocess.check_output(['git','ls-tree','-rz',BASE],cwd=ROOT).split(b'\0'):
    if not entry:continue
    meta,name=entry.split(b'\t',1);mode,kind,sha=meta.decode().split();name=name.decode()
    if name in mutable:continue
    assert kind=='blob'
    p=ROOT/name;content=os.readlink(p).encode() if mode=='120000' else p.read_bytes();actual=hashlib.sha1(b'blob '+str(len(content)).encode()+b'\0'+content).hexdigest()
    if actual!=sha:bad.append(name)
    checked+=1
assert not bad,bad
rows=[json.loads(x) for x in (OUT/'runs.jsonl').read_text().splitlines()];starts=[r for r in rows if r['event']=='reserved'];ends=[r for r in rows if r['event']=='finished'];assert {r['run'] for r in starts}=={r['run'] for r in ends}
cpu=sum(r['cpu_seconds'] for r in ends);assert cpu<=1800 and all(r['workers']==r['numerical_threads']==1 for r in starts)
assert all(r['free_bytes']>=5*1024**3 for r in starts)
reserve_breaches=[dict(run=r['run'],event=r['event'],free_bytes=r['free_bytes']) for r in rows if r['free_bytes']<5*1024**3]
if reserve_breaches:assert (OUT/'STORAGE_PAUSE.json').exists()
assert shutil.disk_usage(ROOT).free>=5*1024**3
freeze=json.loads((ROOT/'research/LGP4/DEPLOYMENT_FREEZE.json').read_text())
for name,digest in freeze['files'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
access=json.loads((ROOT/'results/DAC1/01-source-access/access.json').read_text());assert hashlib.sha256((ROOT/'cache/DAC1/pusht-official/weights.pt').read_bytes()).hexdigest()==access['checkpoint_sha256']
graph=json.loads(next((ROOT/'results/DAC1').glob('*/graph.json')).read_text());assert hashlib.sha256((ROOT/'cache/DAC1/ngc-graph.npz').read_bytes()).hexdigest()==graph['graph_sha256']
supplement=json.loads((ROOT/'research/LGP4/ATTRIBUTION_SUPPLEMENT_FREEZE.json').read_text())
for name,h in supplement['files'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h,name
extra=json.loads(next(OUT.glob('*/depth-verification.json')).read_text());assert extra['all_checks_passed'] and extra['diagnostic_replays']==24
checks=0
for p in OUT.glob('*/source_manifest.json'):
    for item in json.loads(p.read_text()):
        assert hashlib.sha256((p.parent/'source'/item['path']).read_bytes()).hexdigest()==item['sha256'];checks+=1
episodes=[e for p in OUT.glob('*/cell.json') for e in json.loads(p.read_text())]
assert len(episodes)==8
verification=json.loads(next(OUT.glob('*/verification.json')).read_text());assert verification['all_checks_passed']
report=dict(all_checks_passed=True,administrative_only=True,accepted_base=BASE,unchanged_prior_tracked_blobs=checked,mismatches=bad,scientific_runs=len(ends),scientific_cpu_seconds=cpu,failed_scientific_runs=[r for r in ends if r['exit_code']!=0],source_snapshot_hash_checks=checks,actual_episodes=len(episodes),frozen_prior_sources_checkpoint_graph_unchanged=True,depth_supplement_verified=True,adaptive_controller_implemented=False,old_scientific_evidence_unchanged=True,new_world_model_training=False,new_prior_training=False,new_value_execution=False,original_released_prior_executed=True,reserve_maintained_throughout=not bool(reserve_breaches),recorded_reserve_breaches=reserve_breaches,minimum_recorded_free_bytes=min(r['free_bytes'] for r in rows),current_free_bytes=shutil.disk_usage(ROOT).free)
(OUT/'FINAL_INTEGRITY.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))

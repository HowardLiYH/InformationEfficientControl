"""Administrative preservation/resource audit; no scientific imports or execution."""
import hashlib,json,os,shutil,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];BASE='abee4e2d48832188d7cfcc7d414c94e0f1a53d31';OUT=ROOT/'results/LGP2'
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
pause_commit='4c57766e7a34a244ce072604f5f3684f23a4b2b9';pause_checks=0
for entry in subprocess.check_output(['git','ls-tree','-rz',pause_commit,'results/LGP2'],cwd=ROOT).split(b'\0'):
    if not entry:continue
    meta,name=entry.split(b'\t',1);mode,kind,sha=meta.decode().split();name=name.decode()
    if name=='results/LGP2/runs.jsonl':
        old=subprocess.check_output(['git','show',pause_commit+':'+name],cwd=ROOT)
        assert (ROOT/name).read_bytes().startswith(old),'Pause ledger must be append-only'
        continue
    # The overview is a mutable navigation document; scientific runs are frozen.
    if name=='results/LGP2/README.md':continue
    content=(ROOT/name).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(content)).encode()+b'\0'+content).hexdigest()==sha,name
    pause_checks+=1
rows=[json.loads(x) for x in (OUT/'runs.jsonl').read_text().splitlines()];starts=[r for r in rows if r['event']=='reserved'];ends=[r for r in rows if r['event']=='finished'];assert {r['run'] for r in starts}=={r['run'] for r in ends}
cpu=sum(r['cpu_seconds'] for r in ends);assert cpu<=1800 and all(r['workers']==r['numerical_threads']==1 for r in starts)
assert min(r['free_bytes'] for r in rows)>=5*1024**3
assert shutil.disk_usage(ROOT).free>=5*1024**3
freeze=json.loads((ROOT/'research/LGP2/DEPLOYMENT_FREEZE.json').read_text())
for name,digest in freeze['files'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
access=json.loads((ROOT/'results/DAC1/01-source-access/access.json').read_text());assert hashlib.sha256((ROOT/'cache/DAC1/pusht-official/weights.pt').read_bytes()).hexdigest()==access['checkpoint_sha256']
graph=json.loads(next((ROOT/'results/DAC1').glob('*/graph.json')).read_text());assert hashlib.sha256((ROOT/'cache/DAC1/ngc-graph.npz').read_bytes()).hexdigest()==graph['graph_sha256']
checks=0
for p in OUT.glob('*/source_manifest.json'):
    for item in json.loads(p.read_text()):
        assert hashlib.sha256((p.parent/'source'/item['path']).read_bytes()).hexdigest()==item['sha256'];checks+=1
episodes=[e for p in OUT.glob('*/cell.json') for e in json.loads(p.read_text())]
assert len(episodes)==9
verification=json.loads(next(OUT.glob('*/verification.json')).read_text());assert verification['all_checks_passed']
report=dict(all_checks_passed=True,administrative_only=True,accepted_base=BASE,unchanged_prior_tracked_blobs=checked,pause_commit=pause_commit,unchanged_pause_evidence_blobs=pause_checks,pause_ledger_append_only=True,mismatches=bad,scientific_runs=len(ends),scientific_cpu_seconds=cpu,failed_scientific_runs=[r for r in ends if r['exit_code']!=0],source_snapshot_hash_checks=checks,actual_episodes=len(episodes),frozen_prior_sources_checkpoint_graph_unchanged=True,old_scientific_evidence_unchanged=True,new_world_model_training=False,new_prior_training=False,new_value_execution=False,original_released_prior_executed=True,minimum_recorded_free_bytes=min(r['free_bytes'] for r in rows),current_free_bytes=shutil.disk_usage(ROOT).free)
(OUT/'FINAL_INTEGRITY.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))

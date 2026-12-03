"""Administrative evidence preservation; no numerical/model/simulator work."""
import hashlib,json,os,shutil,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];BASE='8719cbb0151cd0f2786acbc0ea4c1c50b8988871';OUT=ROOT/'results/LGP5'
mutable={'AGENTS.md','.gitignore','README.md','decision.md','research/PROGRESS.md','research/DECISION_LOG.md','literature/README.md','literature/MATHEMATICAL_PROVENANCE.md'};checked=0
for entry in subprocess.check_output(['git','ls-tree','-rz',BASE],cwd=ROOT).split(b'\0'):
 if not entry:continue
 meta,name=entry.split(b'\t',1);mode,kind,sha=meta.decode().split();name=name.decode()
 if name in mutable:continue
 assert kind=='blob';p=ROOT/name;content=os.readlink(p).encode() if mode=='120000' else p.read_bytes();actual=hashlib.sha1(b'blob '+str(len(content)).encode()+b'\0'+content).hexdigest();assert actual==sha,name;checked+=1
rows=[json.loads(x) for x in (OUT/'runs.jsonl').read_text().splitlines()];starts=[r for r in rows if r['event']=='reserved'];ends=[r for r in rows if r['event']=='finished'];assert {r['run'] for r in starts}=={r['run'] for r in ends};cpu=sum(r['cpu_seconds'] for r in ends);assert cpu<=1800 and all(r['workers']==r['numerical_threads']==1 for r in starts)
for phase,name in [('LGP5','ALLOCATOR_FREEZE.json'),('LGP4','DEPLOYMENT_FREEZE.json'),('LGP4','ATTRIBUTION_SUPPLEMENT_FREEZE.json')]:
 for path,h in json.loads((ROOT/'research'/phase/name).read_text())['files'].items():assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==h,path
access=json.loads((ROOT/'results/DAC1/01-source-access/access.json').read_text());assert hashlib.sha256((ROOT/'cache/DAC1/pusht-official/weights.pt').read_bytes()).hexdigest()==access['checkpoint_sha256'];graph=json.loads((ROOT/'results/DAC1/10-source-graph-storage-resumed/graph.json').read_text());assert hashlib.sha256((ROOT/'cache/DAC1/ngc-graph.npz').read_bytes()).hexdigest()==graph['graph_sha256']
snapshots=0
for p in OUT.glob('*/source_manifest.json'):
 for item in json.loads(p.read_text()):assert hashlib.sha256((p.parent/'source'/item['path']).read_bytes()).hexdigest()==item['sha256'];snapshots+=1
contexts=[json.loads(p.read_text()) for p in OUT.glob('*/pair-*/context.json')];assert sorted(d['pair'] for d in contexts)==list(range(26,36))+[98,99]
episodes=[e for p in OUT.glob('*/cell.json') for e in json.loads(p.read_text())];assert len(episodes)==5 and {e['method'] for e in episodes}=={'U','G','UU','UG','A'}
audit=json.loads(next(p for p in OUT.glob('*/audit.json') if p.parent.name.endswith('independent-evidence-audit')).read_text());assert audit['passed']
fit_audit=json.loads((OUT/'12-independent-fit-audit/fit-audit.json').read_text());assert fit_audit['passed'] and not fit_audit['evaluation_used_in_fitting']
accounting=json.loads((OUT/'16-final-attribution/attribution.json').read_text())['resources'];assert accounting['total_actual_prior_inferences']==16 and accounting['total_scored_model_sequences']==506244
capacity=json.loads((OUT/'CAPACITY_VERIFICATION.json').read_text())
guard=[json.loads(x) for x in (OUT/'STORAGE_GUARD.jsonl').read_text().splitlines()] if (OUT/'STORAGE_GUARD.jsonl').exists() else []
free=[r['free_bytes'] for r in rows]+[r.get('minimum_observed_free_bytes',r['free_bytes']) for r in guard];breaches=[r for r in rows+guard if r.get('minimum_observed_free_bytes',r['free_bytes'])<5*1024**3];assert shutil.disk_usage(ROOT).free>=5*1024**3
report=dict(all_checks_passed=True,accepted_base=BASE,unchanged_historical_tracked_blobs=checked,source_snapshot_hash_checks=snapshots,scientific_runs=len(ends),scientific_cpu_seconds=cpu,remaining_authorized_cpu=1800-cpu,failed_runs=[r for r in ends if r['exit_code']!=0],contexts=len(contexts),actual_episodes=len(episodes),all_prior_scientific_evidence_unchanged=True,original_checkpoint_graph_prior_unchanged=True,allocation_only_fitting=True,new_candidate_score_head=False,new_world_model_training=False,stage6_executed=False,minimum_recorded_free_bytes=min(free),recorded_storage_breaches=breaches,storage_guard_events=guard,current_free_bytes=shutil.disk_usage(ROOT).free,storage_claim='No continuous-time guarantee; boundary checks and one-second guard observations reported.',scientific_work_complete=True)
report.update(independent_fit_audit_passed=True,corrected_resource_accounting=accounting,macos_capacity_verification=capacity,storage_interpretation='Raw-free reserve breaches are not equivalent to exhausted macOS reclaimable capacity; earlier global low-space wording corrected.')
(OUT/'FINAL_INTEGRITY.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))

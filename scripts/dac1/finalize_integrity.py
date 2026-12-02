"""Administrative preservation, source hashes, ledger and delivery inventory."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess

ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'results/DAC1'
def git(*args):return subprocess.check_output(['git','-C',str(ROOT),*args]).decode().strip()
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def blob(raw):return hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
mutable={'.gitignore','AGENTS.md','README.md','decision.md','literature/MATHEMATICAL_PROVENANCE.md',
    'literature/README.md','literature/REFERENCES.bib','research/DECISION_LOG.md','research/OBJECTIVES_SCOPE.md','research/PROGRESS.md'}
prior='47bbc9e25ba28aff628a8d771c65a9f86ecc14b9';count=0;mismatches=[]
for line in git('ls-tree','-r',prior).splitlines():
    meta,path=line.split('\t',1)
    if path in mutable:continue
    p=ROOT/path;count+=1
    if not p.exists() or blob(p.read_bytes())!=meta.split()[2]:mismatches.append(path)
assert not mismatches,mismatches

rows=[json.loads(s) for s in (BASE/'runs.jsonl').read_text().splitlines()]
starts={r['run']:r for r in rows if r['event']=='reserved'};ends={r['run']:r for r in rows if r['event']=='finished'}
assert set(starts)==set(ends),'Open scientific run'
cpu=sum(r['cpu_seconds'] for r in ends.values());assert cpu<=1800
assert shutil.disk_usage(ROOT).free>=5*1024**3
below=[r for r in rows if r['free_bytes']<5*1024**3]
assert all(r['event']=='finished' and r['run']=='09-source-ngc-graph-resumed' for r in below)
assert (BASE/'STORAGE_EVENT.json').exists()
assert all(r.get('workers',1)==1 and r.get('numerical_threads',1)==1 for r in starts.values())
failed=[{'run':r['run'],'exit_code':r['exit_code']} for r in ends.values() if r['exit_code']!=0]
for row in failed:assert (BASE/row['run']/'ATTEMPT_ASSESSMENT.md').exists(),row
source_checks=0
for d in sorted(BASE.glob('[0-9][0-9]-*')):
    for row in json.loads((d/'source_manifest.json').read_text()):
        assert digest(d/'source'/row['path'])==row['sha256'],(d,row['path']);source_checks+=1
for name,commit in [('EXPERIMENTAL_CONTRACT.md','8f9fb3617e74863f3ea7f911880c06f128e363b6'),('PRE_OUTCOME_CLARIFICATIONS.md','ac91f9513473cb46b80d8da842bdfb0a9fb15c46')]:
    path='research/DAC1/'+name
    assert (ROOT/path).read_bytes()==subprocess.check_output(['git','-C',str(ROOT),'show',commit+':'+path])
assert digest(ROOT/'cache/DAC1/pusht-official/weights.pt')=='48938400ae3464c9680731287f583a9cb516f55a8ec64ea13a91be47fb15b607'
source_copies=[]
for row in json.loads((ROOT/'references/DAC1/SOURCE_MANIFEST.json').read_text()):
    p=ROOT/row['path'];raw=p.read_bytes();assert digest(p)==row['sha256']
    expected=row.get('upstream_git_blob')
    if expected is None:
        source_raw=subprocess.check_output(['git','-C','/private/tmp/iec-applicationbridge/ngc','show',row['commit']+':'+row['source_path']])
        expected=blob(source_raw)
    exact=blob(raw)==expected
    newline_only=any(blob(raw.rstrip(b'\n')+b'\n'*n)==expected for n in range(4))
    assert exact or newline_only,row
    source_copies.append({'path':row['path'],'exact_git_blob':exact,'final_newline_only':not exact})

# Compare current historical worktrees with the accepted AB2 assessment, not an obsolete mutable HEAD.
manifest=json.loads(Path('/Users/yuhaoli/Documents/ChatGPT/Research/output/joint-review-2026-12-01/evidence/snapshot_manifest.json').read_text())
paths={r['label']:r['repo'] for r in manifest}
accepted=json.loads((ROOT/'results/AB2/historical_preservation_assessment.json').read_text())['current_heads']
old=[]
for row in json.loads((ROOT/'references/preservation_before.json').read_text()):
    repo=paths[row['label']]
    def oldgit(*args):return subprocess.check_output(['git','-C',repo,*args]).decode().strip()
    current={'head':oldgit('rev-parse','HEAD'),'status':oldgit('status','--porcelain=v1'),'pinned_tree':oldgit('rev-parse',row['commit']+'^{tree}')}
    assert current==accepted[row['label']],(row['label'],current)
    n=0
    for f in row['files']:
        r=subprocess.run(['git','-C',repo,'show',row['commit']+':'+f['path']],capture_output=True)
        if f.get('present') is False:assert r.returncode!=0
        else:assert r.returncode==0 and hashlib.sha256(r.stdout).hexdigest()==f['sha256']
        n+=1
    old.append(dict(label=row['label'],commit=row['commit'],**current,file_checks=n))

docs=[ROOT/p for p in ['README.md','AGENTS.md','decision.md','research/PROGRESS.md','research/OBJECTIVES_SCOPE.md',
    'research/DECISION_LOG.md','literature/README.md','literature/MATHEMATICAL_PROVENANCE.md','literature/DAC1_TARGETED_VERIFICATION.md']]
docs+=list((ROOT/'research/DAC1').glob('*.md'))+list(BASE.glob('*.md'))
links=[]
for p in docs:
    content=p.read_text();assert not re.search(r'^(<<<<<<<|=======|>>>>>>>)',content,re.M)
    for target in re.findall(r'\]\(([^\s)]+)\)',content):
        if target.startswith(('https:','http:','#','mailto:')):continue
        target=target.split('#')[0]
        if target:
            resolved=(p.parent/target).resolve()
            assert resolved.exists() or resolved in {BASE/'FINAL_INTEGRITY.json',BASE/'DELIVERABLE_SHA256.json'},(p,target)
        links.append((str(p.relative_to(ROOT)),target))
report={'all_checks_passed':True,'administrative_only':True,'accepted_AB4':prior,
    'preserved_prior_files':count,'mismatches':mismatches,'scientific_runs':len(ends),'scientific_cpu_seconds':cpu,
    'failed_or_interrupted_runs':failed,'all_attempts_retained_and_assessed':True,
    'per_run_source_hash_checks':source_checks,'prospective_contracts_unchanged':True,'official_PushT_checkpoint_hash_verified':True,'storage_guard_incidents':below,
    'historical_repositories':old,'source_copies':source_copies,'relative_links_checked':len(links),
    'free_bytes':shutil.disk_usage(ROOT).free,'branch':git('branch','--show-current'),
    'claim_limit':'Integrity and local verification, not independent scientific or originality review.'}
assert report['branch']=='main'
(BASE/'FINAL_INTEGRITY.json').write_text(json.dumps(report,indent=2)+'\n')
assert (BASE/'FINAL_INTEGRITY.json').exists()  # Resolve the report's own prospective documentation link.
paths=list((ROOT/'research/DAC1').glob('*'))+list((ROOT/'scripts/dac1').glob('*.py'))+list((ROOT/'references/DAC1').rglob('*'))+list(BASE.rglob('*'))
paths+=[ROOT/'mathematics/DAC1_CALIBRATION.md']
paths+=[ROOT/p for p in mutable if (ROOT/p).exists()]+[ROOT/'governance/DAC1_AUTHORIZATION.md',ROOT/'literature/DAC1_TARGETED_VERIFICATION.md']
inventory={str(p.relative_to(ROOT)):digest(p) for p in sorted(set(paths)) if p.is_file() and p.name!='DELIVERABLE_SHA256.json'}
(BASE/'DELIVERABLE_SHA256.json').write_text(json.dumps(inventory,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ['historical_repositories','source_copies']},indent=2))

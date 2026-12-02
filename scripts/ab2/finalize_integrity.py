"""Administrative integrity only: no scientific imports, model, or simulator."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess

ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'results/AB2'
def git(*args):return subprocess.check_output(['git','-C',str(ROOT),*args]).decode().strip()
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()

mutable={'.gitignore','AGENTS.md','README.md','decision.md','literature/MATHEMATICAL_PROVENANCE.md',
         'literature/README.md','literature/REFERENCES.bib','research/DECISION_LOG.md','research/OBJECTIVES_SCOPE.md','research/PROGRESS.md'}
preserved={};protected=set()
for ref in ['e158036fad35a61f6b5258cf4f8e2e041935075b','34d35994b2848376ce42bd73f1f55e43db662bef']:
    mismatches=[];count=0
    for line in git('ls-tree','-r',ref).splitlines():
        meta,path=line.split('\t',1)
        if path in mutable:continue
        p=ROOT/path;count+=1;protected.add(path)
        blob=hashlib.sha1(b'blob '+str(p.stat().st_size).encode()+b'\0'+p.read_bytes()).hexdigest() if p.exists() else None
        if blob!=meta.split()[2]:mismatches.append(path)
    assert not mismatches,mismatches
    preserved[ref]={'unchanged_files':count,'mismatches':mismatches}

rows=[json.loads(line) for line in (BASE/'runs.jsonl').read_text().splitlines()]
starts={r['run']:r for r in rows if r['event']=='reserved'}
ends={r['run']:r for r in rows if r['event']=='finished'}
assert set(starts)==set(ends) and len(ends)==17
cpu=sum(r['cpu_seconds'] for r in ends.values())
assert cpu<=1800 and all(r['exit_code']==0 for r in ends.values())
assert all(r['free_bytes']>=5*1024**3 for r in rows)
assert shutil.disk_usage(ROOT).free>=5*1024**3
checked_sources=0
for directory in sorted(BASE.glob('[0-9][0-9]-*')):
    for row in json.loads((directory/'source_manifest.json').read_text()):
        assert digest(directory/'source'/row['path'])==row['sha256'],(directory,row['path'])
        checked_sources+=1
    if (directory/'cell.json').exists():
        for path in ['scripts/ab2/runtime.py','scripts/ab2/cell.py']:
            assert digest(directory/'source'/path)==digest(ROOT/path),('Cell implementation drift',directory,path)
contract='research/AB2/MATCHED_BASELINE_CONTRACT.md'
assert (ROOT/contract).read_bytes()==subprocess.check_output(['git','-C',str(ROOT),'show','336c3076fb52428f968373844aa6d5de7d05c5fa:'+contract])
assert digest(ROOT/'cache/AB1/tworoom-official/weights.pt')=='566f223624ea4bfb39dbfe6ae731198dd6ea73b7b8919fed6b1ecafca810f7dd'
assert digest(Path('/private/tmp/iec-r3b-sources/boyd-convex.pdf'))=='40d976c83c18cce1900eff8c41bd5ad408c102b813af39d05ff85678ccf8d76e'
source_copies=[]
for row in json.loads((ROOT/'references/AB2/SOURCE_MANIFEST.json').read_text()):
    p=ROOT/row['path'];raw=p.read_bytes()
    blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    exact=blob==row['upstream_git_blob']
    newline_only=not exact and hashlib.sha1(b'blob '+str(len(raw)-1).encode()+b'\0'+raw[:-1]).hexdigest()==row['upstream_git_blob']
    assert exact or newline_only,(row['path'],blob,row['upstream_git_blob'])
    source_copies.append({'path':row['path'],'sha256':digest(p),'exact_git_blob':exact,'one_added_final_newline':newline_only})

legacy=json.loads((BASE/'historical_preservation_legacy.json').read_text())
before={r['label']:r for r in json.loads((ROOT/'references/preservation_before.json').read_text())}
assert all(r['pinned_tree']==before[r['label']]['pinned_tree'] and all(f['matches'] for f in r['files']) for r in legacy['snapshots'])
assert all(r['status']=='' for r in legacy['snapshots'])
assert git('merge-base','--is-ancestor','34d35994b2848376ce42bd73f1f55e43db662bef','HEAD')==''

docs=[ROOT/p for p in ['README.md','AGENTS.md','decision.md','research/PROGRESS.md','research/OBJECTIVES_SCOPE.md',
                       'research/DECISION_LOG.md','literature/README.md','literature/MATHEMATICAL_PROVENANCE.md','literature/AB2_TARGETED_VERIFICATION.md']]
docs+=list((ROOT/'research/AB2').glob('*.md'))+list(BASE.glob('*.md'))
links=[];broken=[]
for p in docs:
    text=p.read_text()
    assert not re.search(r'^(<<<<<<<|=======|>>>>>>>)',text,re.M),p
    for target in re.findall(r'\]\(([^\s)]+)\)',text):
        if target.startswith(('https:','http:','#','mailto:')):continue
        target=target.split('#')[0]
        if not target:continue
        exists=(p.parent/target).exists()
        links.append({'document':str(p.relative_to(ROOT)),'target':target,'exists':exists})
        if not exists:broken.append(links[-1])
assert not broken,broken
report={'date':'2026-12-02','all_checks_passed':True,'administrative_only':True,'scientific_cpu_seconds':cpu,
        'scientific_runs':len(ends),'preserved_snapshots':preserved,'unique_protected_files':len(protected),
        'per_run_source_hash_checks':checked_sources,'scientific_cell_code_identical':True,'prospective_contract_unchanged':True,
        'checkpoint_hash_matches_AB1':True,'historical_repository_trees_and_files_match':True,
        'source_copies':source_copies,'relative_links_checked':len(links),'broken_links':broken,
        'free_bytes':shutil.disk_usage(ROOT).free,'branch':git('branch','--show-current'),
        'known_legacy_verifier_flag':'Learning Allocation mutable HEAD predates AB1; pinned science preserved, unchanged from AB1 assessment.'}
(BASE/'FINAL_INTEGRITY.json').write_text(json.dumps(report,indent=2)+'\n')
paths=list((ROOT/'research/AB2').glob('*.md'))+list((ROOT/'scripts/ab2').glob('*.py'))+list((ROOT/'references/AB2').rglob('*'))+list(BASE.rglob('*'))
paths+=[ROOT/p for p in ['README.md','AGENTS.md','decision.md','research/PROGRESS.md','research/DECISION_LOG.md','research/OBJECTIVES_SCOPE.md','literature/MATHEMATICAL_PROVENANCE.md','literature/AB2_TARGETED_VERIFICATION.md','literature/README.md','literature/REFERENCES.bib','governance/AB2_AUTHORIZATION.md','governance/MAIN_WORKFLOW.md','governance/BRANCH_INTEGRATION.json']]
inventory={str(p.relative_to(ROOT)):digest(p) for p in sorted(set(paths)) if p.is_file() and p.name!='DELIVERABLE_SHA256.json'}
(BASE/'DELIVERABLE_SHA256.json').write_text(json.dumps(inventory,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='source_copies'},indent=2))

#!/usr/bin/env python3
"""Read-only scientific-artifact audit; stdlib only, no scientific computation.

Writes only the R2B package_audit.json administrative result. Run from repository root.
"""
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote

root=Path(__file__).resolve().parents[1]
errors=[]

def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def git(*args): return subprocess.check_output(['git','-C',str(root),*args],text=True).strip()

start=json.loads((root/'results/R2B/preservation_start.json').read_text())
protected=start['protected_artifacts']
for row in protected:
 p=root/row['path']
 if not p.is_file() or digest(p)!=row['sha256']: errors.append('Protected mismatch: '+row['path'])
if git('rev-parse',start['accepted_r2a_commit']+'^{tree}')!=start['accepted_r2a_tree']:
 errors.append('Accepted R2A tree mismatch')
# Guard all modifications to files that existed at accepted R2A, not just selected artifacts.
allowed={'AGENTS.md','README.md','decision.md','literature/CONTEMPORARY_REVIEW.md',
 'literature/README.md','literature/REFERENCES.bib','research/DECISION_LOG.md',
 'research/OBJECTIVES_SCOPE.md','research/PROGRESS.md'}
changed=git('diff','--name-only',start['accepted_r2a_commit']).splitlines()
old=set(git('ls-tree','-r','--name-only',start['accepted_r2a_commit']).splitlines())
for p in set(changed)&old:
 if p not in allowed: errors.append('Unexpected historical edit: '+p)
source_rows=json.loads((root/'results/R2B/02-source-assumption-verification/source_manifest.json').read_text())
for row in source_rows:
 if digest(root/row['path'])!=row['sha256']: errors.append('Final scientific source mismatch: '+row['path'])
for p in [*root.glob('src/**/*.py'),*root.glob('tests/*.py'),*root.glob('scripts/*r2b*.py')]:
 ast.parse(p.read_text(),filename=str(p))
required=['SATISFACTORY_CONTROL.md','PERFORMANCE_CERTIFICATES.md','ABSOLUTE_VS_RELATIVE_REGRET.md',
 'PROOF_DEPENDENCY_MATRIX.md','EXERCISES.md','SOLUTIONS.md']
for name in required:
 if not (root/'mathematics/R2B'/name).is_file(): errors.append('Missing '+name)
md=[root/'README.md',root/'decision.md',*root.glob('mathematics/R2B/*.md'),
 root/'research/R2B_REVIEW.md',root/'research/SUPERVISOR_DISCUSSION_BRIEF.md',
 root/'literature/R2B_TARGETED_REVIEW.md',root/'results/R2B/README.md',
 root/'results/R2B/RESOURCE_LEDGER.md']
link_count=0
for p in md:
 text=p.read_text()
 # Strip mathematics and fenced code before recognizing Markdown links.
 text=re.sub(r'```[\s\S]*?```','',text)
 text=re.sub(r'\$\$[\s\S]*?\$\$','',text)
 text=re.sub(r'\$[^$\n]+\$','',text)
 for dest in re.findall(r'\[[^\]\n]+\]\(([^)]+)\)',text):
  if re.match(r'\w+://',dest) or dest.startswith('#'): continue
  target=(p.parent/unquote(dest.split('#')[0])).resolve()
  # The audit's own output is written below.
  if target==root/'results/R2B/package_audit.json': continue
  link_count+=1
  if not target.exists(): errors.append('Broken link '+str(p.relative_to(root))+': '+dest)
ledger=[json.loads(s) for s in (root/'results/R2B/runs.jsonl').read_text().splitlines()]
reserved={r['run'] for r in ledger if r['event']=='reserved'}
finished=[r for r in ledger if r['event']=='finished']
if reserved!={r['run'] for r in finished}: errors.append('Unresolved CPU reservation')
used=sum(r['scientific_cpu_seconds'] for r in finished)
if used>600: errors.append('CPU ceiling exceeded')
if any(r['exit_code']!=0 for r in finished): errors.append('Unresolved scientific run failure')
test=json.loads((root/'results/R2B/02-source-assumption-verification/test_exit.json').read_text())
if test!={'pytest_exit_code':0,'fixture_count':23}: errors.append('Final fixture/test record mismatch')
if '19 passed' not in (root/'results/R2B/02-source-assumption-verification/stdout.txt').read_text(): errors.append('Expected final19 tests')
historical=json.loads((root/'results/R2B/historical_preservation.json').read_text())
if not historical['all_preserved']: errors.append('Historical preservation failed')
authorization=Path('/Users/yuhaoli/.codex/attachments/3980461a-d939-4229-9d96-976117dcf357/Pasted text.txt')
if digest(authorization)!=digest(root/'governance/R2B_AUTHORIZATION.md'): errors.append('Authorization mismatch')
manifest=json.loads((root/'literature/R2B_SOURCE_MANIFEST.json').read_text())
for row in manifest['sources']:
 files=[Path('/private/tmp')/folder/(row['id']+'.pdf') for folder in ['iec-r1-sources','iec-r2a-sources','iec-r2b-sources']]
 p=next((p for p in files if p.is_file()),None)
 if p is None or digest(p)!=row['sha256']: errors.append('Source fingerprint mismatch: '+row['id'])
result={'phase':'R2B','date':'2026-12-01','audit_type':'Administrative stdlib hashes/AST/links and recorded outcomes; no scientific rerun',
 'accepted_r2a_commit':start['accepted_r2a_commit'],'accepted_r2a_tree':start['accepted_r2a_tree'],
 'protected_artifact_count':len(protected),'protected_artifacts_unchanged':not any('Protected' in e for e in errors),
 'modified_old_paths':sorted(set(changed)&old),'allowed_governance_updates_only':not any('historical edit' in e for e in errors),
 'final_scientific_source_fingerprints_checked':len(source_rows),'local_markdown_links_checked':link_count,
 'literature_pdf_fingerprints_checked':len(manifest['sources']),'historical_snapshots_preserved':len(historical['snapshots']),
 'scientific_runs':len(finished),'scientific_cpu_seconds':used,'ceiling_cpu_seconds':600,
 'final_test_count':19,'final_fixture_count':23,'authorization_sha256':digest(authorization),
 'supervisor_pdf_sha256':digest(root/'research/SUPERVISOR_DISCUSSION_BRIEF.pdf'),
 'supervisor_pdf_qa':'Two-page count and page-section text asserted by renderer; both rendered pages visually inspected.',
 'errors':errors,'passed':not errors}
(root/'results/R2B/package_audit.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
raise SystemExit(bool(errors))

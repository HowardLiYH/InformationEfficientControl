#!/usr/bin/env python3
"""Administrative validation only: no scientific packages imported or fixtures run."""
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[1]
errors = []
python_files = (list(root.glob('src/**/*.py')) + list(root.glob('tests/*.py'))
                + list(root.glob('scripts/*r2a*.py')) + [root/'scripts/verify_preservation.py'])
for p in python_files:
    ast.parse(p.read_text(), filename=str(p))
protected = json.loads((root/'results/R2A/preservation_start.json').read_text())
protected_ok = True
for row in protected['protected_artifacts']:
    actual = hashlib.sha256((root/row['path']).read_bytes()).hexdigest()
    if actual != row['sha256']:
        protected_ok = False
        errors.append('Protected file changed: '+row['path'])
base = protected['r1_commit']
oldpaths = subprocess.check_output(['git','-C',str(root),'ls-tree','-r','--name-only',base],text=True).splitlines()
changed = []
for rel in oldpaths:
    p = root/rel
    previous = subprocess.check_output(['git','-C',str(root),'show',base+':'+rel])
    if not p.exists() or p.read_bytes() != previous:
        changed.append(rel)
allowed = {'.gitignore','AGENTS.md','README.md','decision.md','literature/CONTEMPORARY_REVIEW.md',
           'literature/REFERENCES.bib','research/DECISION_LOG.md','research/OBJECTIVES_SCOPE.md',
           'research/PROGRESS.md','scripts/verify_preservation.py'}
if set(changed)-allowed:
    errors.append('Unexpected R1 changes: '+str(set(changed)-allowed))
files = [root/'README.md',root/'decision.md',root/'research/R2A_REVIEW.md',
         *root.glob('mathematics/R2A/*.md'),*root.glob('results/R2A/*.md'),
         root/'literature/R2A_NOISE_MODEL_UPDATE.md']
for p in files:
    raw = p.read_text()
    # A displayed matrix followed by parentheses is not a Markdown link.
    prose = re.sub(r'\$\$.*?\$\$', '', raw, flags=re.S)
    prose = re.sub(r'(?<!\\)\$[^$\n]*?(?<!\\)\$', '', prose)
    prose = re.sub(r'```.*?```', '', prose, flags=re.S)
    for target in re.findall(r'\]\(([^)]+)\)',prose):
        if '://' in target or target.startswith('#'):
            continue
        if not (p.parent/target.split('#')[0]).resolve().exists():
            errors.append(f'Broken link {p.relative_to(root)} -> {target}')
    if raw.count('$$') % 2:
        errors.append('Unpaired math delimiters: '+str(p.relative_to(root)))
    if raw.count('```') % 2:
        errors.append('Unpaired code fences: '+str(p.relative_to(root)))
manifest = json.loads((root/'literature/R2A_SOURCE_MANIFEST.json').read_text())['sources']
checked_sources, unavailable_sources = [], []
for row in manifest:
    phase = 'r1' if row['id'] in {'data-book-ed1','informativity-v3','informativity-tutorial-v1'} else 'r2a'
    path = Path('/private/tmp/iec-'+phase+'-sources')/(row['id']+'.pdf')
    if not path.exists():
        unavailable_sources.append(row['id'])
        continue
    if hashlib.sha256(path.read_bytes()).hexdigest() != row['sha256']:
        errors.append('Source hash: '+row['id'])
    checked_sources.append(row['id'])
validation = {'date':'2026-12-01','r1_commit':base,'protected_artifact_hashes_match':protected_ok,
              'changed_R1_paths':changed,'allowed_R1_paths_only':not(set(changed)-allowed),
              'primary_source_hashes_checked':checked_sources,'local_source_cache_unavailable':unavailable_sources,
              'markdown_files_checked':len(files),'python_AST_files_checked':len(python_files),'errors':errors}
(root/'results/R2A/package_validation.json').write_text(json.dumps(validation,indent=2)+'\n')
print(json.dumps(validation,indent=2))
raise SystemExit(bool(errors))

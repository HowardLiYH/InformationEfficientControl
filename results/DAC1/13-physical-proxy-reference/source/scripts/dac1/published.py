"""Verify and summarize released PushT outcome files; never choose local pairs."""
import hashlib,json,zipfile
from pathlib import Path

def audit(ROOT,OUT):
    base=Path('/private/tmp/iec-applicationbridge/ngc');manifest=json.loads((ROOT/'references/AB4/ngc/artifacts.json').read_text());archive=base/'artifacts/main-results.zip'
    assert hashlib.sha256(archive.read_bytes()).hexdigest()==manifest['main_results']['sha256'];provenance=json.loads((base/'artifacts/main-results-provenance.json').read_text());cells=[]
    with zipfile.ZipFile(archive) as z:
        for name in sorted(z.namelist()):
            if '/pusht/' not in name or not any(f'offset{o}-' in name for o in (25,50,100)):continue
            raw=z.read(name);r=json.loads(raw);assert hashlib.sha256(raw).hexdigest()==provenance['files'][name]['released_sha256'];pairfile=base/r['pair_set'];ps=json.loads(pairfile.read_text())
            assert hashlib.sha256(pairfile.read_bytes()).hexdigest()==manifest['pairs'][r['pair_set']]
            assert [(p['pair_id'],p['episode_id'],p['start_step']) for p in r['pairs']]==[(p['pair_id'],p['episode_id'],p['start_step']) for p in ps['pairs']]
            assert r['eval_budget']==2*r['goal_offset'] and len(r['pairs'])==100
            cells.append(dict(source=name,offset=r['goal_offset'],method=r['cost'],planner_seed=r['planner_seed'],pairs=100,successes=sum(p['success'] for p in r['pairs']),sha256=hashlib.sha256(raw).hexdigest()))
    summary=[]
    for o in (25,50,100):
        for m in ('l2','ngc'):
            selected=[r for r in cells if r['offset']==o and r['method']==m];assert len(selected)==9
            summary.append(dict(offset=o,method=m,source_pairs=300,planner_seeds_per_pair=3,outcomes=900,successes=sum(r['successes'] for r in selected)))
    result=dict(archive_sha256=manifest['main_results']['sha256'],checkpoint='author project checkpoint; not official released LeWM',summary=summary,files=cells,official_checkpoint_raw_outcomes_present=False,local_pair_selection_unchanged=True)
    (OUT/'published-pusht.json').write_text(json.dumps(result,indent=2)+'\n')

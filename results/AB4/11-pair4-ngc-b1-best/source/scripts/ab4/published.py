"""Aggregate released outcomes without selecting cases from their outcomes."""
import hashlib,json,os,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_AB4_RUN_DIR'])
base=Path('/private/tmp/iec-applicationbridge/ngc')
manifest=json.loads((ROOT/'references/AB4/ngc/artifacts.json').read_text())
archive=base/'artifacts/main-results.zip'
assert hashlib.sha256(archive.read_bytes()).hexdigest()==manifest['main_results']['sha256']
provenance=json.loads((base/'artifacts/main-results-provenance.json').read_text())
summary=[];cells=[]
with zipfile.ZipFile(archive) as z:
    for name in sorted(z.namelist()):
        if '/tworoom/' not in name or not any(f'offset{o}-' in name for o in (50,75)):continue
        raw=z.read(name);r=json.loads(raw)
        assert hashlib.sha256(raw).hexdigest()==provenance['files'][name]['released_sha256']
        dest=OUT/'released'/Path(name).name;dest.parent.mkdir(exist_ok=True);dest.write_bytes(raw)
        pairfile=base/r['pair_set'];ps=json.loads(pairfile.read_text())
        assert hashlib.sha256(pairfile.read_bytes()).hexdigest()==manifest['pairs'][r['pair_set']]
        assert [(p['pair_id'],p['episode_id'],p['start_step']) for p in r['pairs']]==[(p['pair_id'],p['episode_id'],p['start_step']) for p in ps['pairs']]
        assert r['eval_budget']==2*r['goal_offset'] and len(r['pairs'])==100
        cells.append(dict(source=name,offset=r['goal_offset'],method=r['cost'],planner_seed=r['planner_seed'],pairs=100,successes=sum(p['success'] for p in r['pairs']),sha256=hashlib.sha256(raw).hexdigest()))
for offset in (50,75):
    for method in ('l2','ngc'):
        rows=[r for r in cells if r['offset']==offset and r['method']==method]
        assert len(rows)==9
        summary.append(dict(offset=offset,method=method,physical_pairs=300,planner_seeds_per_pair=3,episode_outcomes=900,successes=sum(r['successes'] for r in rows),rate=sum(r['successes'] for r in rows)/900))
old=json.loads((ROOT/'references/AB2/pairs/offset25-seed0.json').read_text())['pairs'][:7]
old_ids={p['episode_id'] for p in old}
source=ROOT/'references/AB3/ngc/pairs/tworoom/offset75-seed0.json'
chosen=[p for p in json.loads(source.read_text())['pairs'] if p['episode_id'] not in old_ids][:4]
nodes=json.loads((ROOT/'results/AB3/13-ngc-selective-frames-pilot/node-selection.json').read_text())
assert not {p['episode_id'] for p in chosen}&{n['episode'] for n in nodes}
result=dict(checkpoint='project seed3072, not official LeWM',archive_sha256=manifest['main_results']['sha256'],summary=summary,cells=cells,selected_pairs=chosen,planner_seeds=[42],node_episode_overlap=0,old_episodes=sorted(old_ids),selection_rule='first four new episodes in offset75-seed0 source order; fixed before outcome access',exposure_note='One raw offset75 seed0/planner42 JSON was inadvertently displayed during schema inspection after the identity selection rule was written. The rule and number were not changed; selection is outcome-independent, not fully blinded.')
(OUT/'published.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='cells'},indent=2))

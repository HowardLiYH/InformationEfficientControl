"""Metadata-only prospective episode reservation; never reads new pixels/outcomes."""
import hashlib,json
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'research/IntegratedStudy/Profiling'
def key(e,tag):return hashlib.sha256(f'IEC-integrated-2026-12-02:{tag}:{e}'.encode()).hexdigest()
def main():
    OUT.mkdir(parents=True,exist_ok=True)
    target=OUT/'COHORT_LOCK.json';assert not target.exists()
    files=[ROOT/f'references/DAC1/offset{o}-seed0.json' for o in (25,50,100)]
    sets=[json.loads(p.read_text())['pairs'] for p in files]
    old={p['episode_id'] for p in sets[2] if p['pair_id']<=35 or p['pair_id']>=93}
    exposed=set()
    def walk(x):
        if isinstance(x,dict):
            if isinstance(x.get('episode_id'),int):exposed.add(x['episode_id'])
            for v in x.values():walk(v)
        elif isinstance(x,list):
            for v in x:walk(v)
    inputs=[]
    for phase in ('DAC1','DAC2','DAC3','LGP1','LGP2','LGP3','LGP4','LGP5'):
        for p in list((ROOT/'results'/phase).glob('*/inputs.json'))+list((ROOT/'research'/phase).glob('SPLIT.json')):
            walk(json.loads(p.read_text()));inputs.append(str(p.relative_to(ROOT)))
    assert exposed==old
    lengths=np.load(ROOT/'results/DAC1/06-indexed-prospective-inputs/metadata.npz')['lengths']
    eligible={p['episode_id'] for s in sets for p in s}-old
    eligible={e for e in eligible if lengths[e]>100}
    originals={p['episode_id']:p for p in sets[2] if p['episode_id'] in eligible}
    original_order=sorted(originals,key=lambda e:key(e,'original'))
    other_order=sorted(eligible-set(originals),key=lambda e:key(e,'other'))
    assert len(original_order)==57 and len(other_order)==147
    groups={'development':original_order[:12]+other_order[:28],
            'calibration':original_order[12:24]+other_order[28:56],
            'evaluation':original_order[24:]+other_order[56:143]}
    rows={}
    for split,es in groups.items():
        rows[split]=[]
        for e in sorted(es,key=lambda e:key(e,'within-'+split)):
            p=originals.get(e)
            rows[split].append(dict(episode_id=e,source_length=int(lengths[e]),original_pair_id=p['pair_id'] if p else None,
                 start_step=p['start_step'] if p else None,goal_offset=100,
                 start_rule='published offset100 pair' if p else 'pending: uniform over source-predicate-kept starts with frozen per-episode seed',
                 start_seed=int(key(e,'start')[:8],16),prior_recipe='validation/checkpoint selection' if e>=16817 else 'gradient fitting'))
    profile=[next(x for x in rows['development'] if x['episode_id']==e) for e in original_order[:12]]
    data=dict(base_commit='bd1ebddb20346c1027d28f56463e58e0cf26dd42',date='2026-12-02',split=rows,
         profiling_subset=profile,access_this_cycle=profile[:3],unused_reserve=other_order[143:],planner_seeds=[442,443,444],
         continuation_seeds=list(range(7442,7450)),historical_exposure_audited=inputs,
         lock_scope='Episode identities and split roles fixed now. No evaluation/calibration inputs accessed. New non-published starts remain pending source eligibility, with no outcome-based replacements.',
         source_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files},certified_checkpoint_holdout=False)
    target.write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({'counts':{k:len(v) for k,v in rows.items()},'profile_access':profile[:3]}))
if __name__=='__main__':main()

"""Metadata-only prospective campaign lock. Never read evaluation observations."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
p=ROOT/'research/IntegratedStudy/Profiling/COHORT_LOCK.json';lock=json.loads(p.read_text())
f=json.loads((ROOT/'results/IntegratedStudyProfile/23-prospective-cost-design/forecast.json').read_text());r=f['measured_inputs']
ev=[x for x in lock['split']['evaluation'] if x['original_pair_id'] is not None];dev=lock['profiling_subset'][:4]
assert len(ev)==33
out=ROOT/'research/IntegratedStudy/Campaign'
meta=dict(status='Frozen before evaluation access; launch authorization pending clarification of maximum envelope for review',accepted_profiling_commit='f9db9ac23cd74a0775b9660c36d4fb22b56e6b14',cohort_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),maximum_scientific_cpu_seconds=648000,
 main_sources=lock['split']['evaluation'],main_seeds=[442,443],
 continuation_development=dev,continuation_evaluation=ev[:24],continuation_reference_seed=442,continuation_action_evaluation=50,continuation_action_development=0,
 estimation_seeds_development=list(range(9000,9008)),estimation_seeds_evaluation=list(range(9000,9016)),assessment_seeds_development=list(range(10000,10008)),assessment_seeds_evaluation=list(range(10000,10016)),
 prefix_labels=['U','G','E','J'],tie_order=['U','G','E','J'],
 guided_continuation={'development':dev[:2],'evaluation':ev[:4],'seeds':list(range(9000,9008)),'prefixes':['U','G','E','J']},
 physics_native={'evaluation':ev[:16],'seeds':list(range(9000,9004)),'prefixes':['U','G'],'objective':'minimum native margin over imagined physical trajectory; first-hit-compatible finite-horizon reference'},
 physics_ngc={'evaluation':ev[:8],'seeds':list(range(9000,9002)),'prefixes':['U','G'],'objective':'realized endpoint NGC'},
 geometric_waypoint={'evaluation':ev[:8],'seeds':list(range(9000,9004)),'prefixes':['U','G'],'qualification':'geometric NGC waypoint adaptation; not trained SoRB or directed reachability certification'},
 horizon_cadence_privileged={'evaluation':ev[:8],'seeds':[442,443]},restart_diversity={'evaluation':ev[:16],'seeds':[442,443]},
 readiness_observations=['D0','D1','D2'],calibration_access=False,
 main_seed_change='Two instead of the prior proposal\'s three, fixed before outcomes; retains all 120 source reservations.',
 replication_change='24 evaluation configurations with 16 U streams, rather than 16 with 32; development uses 8. No outcome-adaptive resampling or optional 128-seed subset.',
 execution_order='Readiness; source-interleaved continuation/reference/fresh assessment/stronger-policy blocks; remaining U/G and controls; independent audit and synthesis. No intermediate efficacy gate.')
rows=[('U/G main',480,240*(r['U_full_episode_cpu']+r['G_full_episode_cpu'])/3600),
 ('U continuation',1664,(128*r['full_suffix_cpu']['U']+1536*r['estimated_later_suffix_cpu']['U'])/3600),
 ('G continuation',192,(64*r['full_suffix_cpu']['G']+128*r['estimated_later_suffix_cpu']['G'])/3600),
 ('fresh assessment',832,(64*r['full_suffix_cpu']['U']+768*r['estimated_later_suffix_cpu']['U'])/3600),
 ('physics native',128,128*5*9001*r['physics_H25_native_only_extrapolated_max_cpu_per_plan']/3600),
 ('physics NGC',32,32*5*9001*r['physics_H25_max_cpu_per_plan']/3600),
 ('geometric waypoint',64,64*r['estimated_later_suffix_cpu']['U']/3600)]
for b in f['blocks']:
 if b['block'] in ('cadence controls','horizon controls','UU/UG controls','repeated E/J selectors'):rows.append((b['block'],b['trajectory_or_query_count'],b['cpu_hours']))
meta['resource_blocks']=[dict(name=n,maximum_trajectories=k,forecast_cpu_hours=c) for n,k,c in rows]
meta['support_cpu_hours']=4;meta['forecast_cpu_hours']=4+sum(c for _,_,c in rows);meta['reserve_cpu_hours']=180-meta['forecast_cpu_hours']
meta['forecast_qualification']='Existing measured-input rates, not a completed campaign. Updated readiness rates must be documented before launch; no outcome-selected subset replacement.'
assert meta['reserve_cpu_hours']>30
q=out/'PREDECLARATION.json'
assert not q.exists();q.write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps(dict(forecast_cpu_hours=meta['forecast_cpu_hours'],reserve_cpu_hours=meta['reserve_cpu_hours'],source_cohort_sha256=meta['cohort_sha256'],predeclaration_sha256=hashlib.sha256(q.read_bytes()).hexdigest()),indent=2))

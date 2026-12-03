"""Cost and statistical sensitivity calculations for an UNAPPROVED campaign.

Only reads development records and already locked episode metadata. It neither
accesses evaluation observations nor runs a controller.
"""
import json, os, math, hashlib
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / 'results/IntegratedStudyProfile'
OUT = Path(os.environ['IEC_PROFILE_RUN_DIR'])
s = json.loads(next(BASE.glob('*/summary.json')).read_text())
lock_path = ROOT/'research/IntegratedStudy/Profiling/COHORT_LOCK.json'
lock = json.loads(lock_path.read_text())
dev = lock['profiling_subset'][:4]
ev = [r for r in lock['split']['evaluation'] if r['original_pair_id'] is not None]
assert len(ev) == 33
design = dict(status='PROPOSED ONLY; no evaluation access or campaign authorization',
    cohort_sha256=hashlib.sha256(lock_path.read_bytes()).hexdigest(),
    main_evaluation=lock['split']['evaluation'], main_seeds=[442,443,444],
    continuation_initial_development=dev, continuation_later_evaluation=ev[:16],
    continuation_later_action=50, continuation_estimation_seeds=list(range(9000,9032)),
    continuation_assessment_seeds=list(range(10000,10016)),
    guided_continuation_sensitivity={'development':dev[:2], 'evaluation':ev[:2]},
    optional_precision_extension={'evaluation':ev[:2], 'additional_seeds':list(range(9032,9128))},
    horizon_cadence_privileged_evaluation=ev[:8], control_seeds=[442,443],
    restart_diversity_evaluation=ev[:16], true_physics_evaluation=ev[:2],
    true_physics_seed=442, true_physics_continuation_starts_after_U_prefix_at_action=75, calibration_access=False,
    optional_precision_note='Fixed two-context extension to 128 streams, separately costed; never select these contexts by observed Q.' )
(OUT/'proposed_design.json').write_text(json.dumps(design,indent=2)+'\n')
eps=s['episodes']; qs=s['searches']
def ep(context,mode='U',prefix=25,budget='query',selector='P'):
    return next(r for r in eps if r['context']==context and r['mode']==mode and r['execution_prefix']==prefix and r['budget_mode']==budget and r['selector']==selector and not r['fixed_prefix_actions'])
def avg(x): return float(np.mean(x))
def full_episode_cost(r):
    # Do not project development early termination as future runtime savings.
    return r['cpu_seconds'] * (200/r['execution_prefix']) / max(1,r['queries'])
main_u=full_episode_cost(ep('D0')); main_g=full_episode_cost(ep('D0','G'))
# No assumed early success. Use failed full-budget development episodes and
# complete suffix runs. Later-context costs include conservative fixed overhead.
uq=[r['cpu_seconds'] for r in qs if r['mode']=='U' and r['horizon_actions']==25 and r['sequence_scores']==9001 and r['history_frames']==3]
gq=[r['cpu_seconds'] for r in qs if r['mode']=='G' and r['history_frames']==3]
u_rate=avg(uq);g_rate=avg(gq)
suffix={m:avg([r['cpu_seconds'] for r in eps if r['fixed_prefix_actions'] and r['mode']==m]) for m in ('U','G')}
later={m:max(0,suffix[m]-7*(u_rate if m=='U' else g_rate))+5*(u_rate if m=='U' else g_rate)+2 for m in ('U','G')}
horizons={h:avg([r['cpu_seconds'] for r in qs if 'horizon-profile' in r['path'] and r['horizon_actions']==h]) for h in (25,50,75)}
physics=[r for r in s['physical_pools'] if 'physics-profile/H25/' in r['path']]
physical_mean=sum(r['cpu_seconds'] for r in physics)/sum(r['plans'] for r in physics)
all25=[r for r in s['physical_pools'] if r['physics_actions']==25*r['plans']]
physical_high=max(r['cpu_seconds']/r['plans'] for r in all25)
native_only_high=max((r['cpu_seconds']-r['encoding_cpu']-r['ngc_cpu']-r['render_cpu'])/r['plans'] for r in all25)
rows=[]
def add(name,count,cpu,priority,qualification):
    rows.append(dict(block=name,trajectory_or_query_count=count,cpu_hours=cpu/3600,priority=priority,qualification=qualification))
add('U/G main',720,360*(main_u+main_g),'core','120 sources; assumes all eligible and full 200 actions; three seeds each')
add('U continuation estimates',2560,512*suffix['U']+2048*later['U'],'core','4 initial development + 16 action-50 evaluation contexts; four prefixes and 32 seeds; no early-success savings assumed')
add('G continuation sensitivity',512,256*suffix['G']+256*later['G'],'core','2 initial + 2 later contexts; report separate Q functions')
add('fresh-seed single-decision assessment',640,128*suffix['U']+512*later['U'],'core','20 contexts × 2 prefixes × 16 fresh streams; actual suffixes with repeated replanning')
add('cadence controls',32,16*(full_episode_cost(ep('D0',prefix=5))+full_episode_cost(ep('D0',prefix=5,budget='episode'))),'discriminating controls','8 sources × 2 seeds; full-query and capped-episode r5 arms; reuse r25')
# 9,001 * 5 = 45,005 future transitions; floor(45,005/15)=3,000
# total H75 scores includes one final mean. Encoder/history work is not linear
# in the number of scores, so this is a forecast and not exact CPU matching.
h75_equal=3000/9001*horizons[75]+.15*horizons[75]
add('horizon controls',48,16*8*(horizons[50]+horizons[75]+h75_equal),'discriminating controls','8 sources × 2 seeds × H50/H75 full and H75 3,000-score control; 15% H75 fixed-overhead allowance for reduced population; eight queries each')
add('UU/UG controls',64,32*(main_u+(main_u+main_g)/2)*1.15,'discriminating controls','16 sources × 2 seeds × two split configurations; 15% conservative two-start overhead; unchanged LGP4 implementations')
add('repeated E/J selectors',32,16*(full_episode_cost(ep('D2',selector='E'))+full_episode_cost(ep('D2',selector='J'))),'discriminating controls','8 sources × 2 seeds × two privileged selectors; replays eight candidates each query; normalized to eight queries if development terminates early')
add('true-physics controllers',4,2*5*9001*(physical_high+native_only_high),'discriminating controls','Two realized-NGC and two native-margin continuations from action 75 after the actual U prefix; five remaining queries. J forecast excludes image rendering/encoding/NGC work but retains measured remaining overhead. Only 61-plan initialization recurrence profiled, not a full-budget controller')
add('128-seed precision subset',768,768*later['U'],'optional precision','Two fixed evaluation contexts × four prefixes × 96 extra streams; no outcome-based selection')
core=sum(r['cpu_hours'] for r in rows if r['priority']=='core')
controls=sum(r['cpu_hours'] for r in rows if r['priority']=='discriminating controls')
optional=sum(r['cpu_hours'] for r in rows if r['priority'].startswith('optional'))
prefix_pool_queries=20 # G queries at 20 matched U contexts; U records reused.
diagnostic_pool_cost=20*16*physical_high+prefix_pool_queries*u_rate
# Imports, new-source IO/eligibility checks, recorder audits and aggregate analysis
# cannot be inferred perfectly from three episodes. Budget explicit fixed and
# multiplicative reserves instead of hiding them in an efficacy projection.
support_hours=2+diagnostic_pool_cost/3600
out=dict(measured_inputs=dict(U_full_episode_cpu=main_u,G_full_episode_cpu=main_g,U_late_query_cpu=u_rate,G_late_query_cpu=g_rate,full_suffix_cpu=suffix,estimated_later_suffix_cpu=later,horizon_query_cpu=horizons,physics_H25_mean_cpu_per_plan=physical_mean,physics_H25_max_cpu_per_plan=physical_high,physics_H25_native_only_extrapolated_max_cpu_per_plan=native_only_high),
    blocks=rows,core_hours=core,control_hours=controls,optional_hours=optional,
    support_hours=support_hours,core_plus_controls_with_25pct_reserve=1.25*(core+controls+support_hours),
    all_blocks_with_25pct_reserve=1.25*(core+controls+optional+support_hours),
    qualifications=['Forecasts, not measured whole-campaign runtimes','Three development sources and one device; later-time physical restoration grows with executed history','No episode early-stop or duplicate-prefix savings assumed','CPU hours on one worker; elapsed time additionally depends on host availability','Source eligibility may reduce task counts; do not replace cases using outcomes'])
out['precision']=[dict(n=n,zero_success_one_sided95_upper=1-.05**(1/n),four_candidate_zero_success_bonferroni_upper=1-(.05/4)**(1/n),paired_80pct_mde_at_discordance_point3=math.sqrt((1.96+.84)**2*.3/n),hoeffding_four_candidate_regret_bound=min(1.,2*math.sqrt(math.log(8/.05)/(2*n)))) for n in (8,16,32,64,128)]
out['main_design_sensitivity']=[dict(n=120,discordance=d,approx_80pct_mde=math.sqrt((1.96+.84)**2*d/120)) for d in (.1,.3,.5)]
ledger=[json.loads(x) for x in (BASE/'runs.jsonl').read_text().splitlines()]
ratios=[r['wall_seconds']/r['cpu_seconds'] for r in ledger if r['event']=='finished' and r['cpu_seconds']>=30]
out['observed_wall_to_cpu_ratio']=dict(minimum=min(ratios),median=float(np.median(ratios)),maximum=max(ratios),qualification='Completed compute-heavy development runs only; observed host variability, not a confidence interval or calendar-time guarantee.')
sizes=[]
def record_bytes(r):
    p=(ROOT/r['path']).parent
    return sum(x.stat().st_size for x in p.rglob('*') if x.is_file())
for r in eps:
    sizes.append(record_bytes(r))
base_size=max(record_bytes(ep('D0')),record_bytes(ep('D0','G')))
suffix_size=max(record_bytes(r) for r in eps if r['fixed_prefix_actions'])
h75_size=max(sum(x.stat().st_size for x in (ROOT/r['path']).parent.rglob('*') if x.is_file()) for r in qs if 'horizon-profile' in r['path'] and r['horizon_actions']==75)
weighted=720*base_size+(2560+512+640)*suffix_size+16*(record_bytes(ep('D0',prefix=5))+record_bytes(ep('D0',prefix=5,budget='episode')))+48*(8*h75_size+base_size)+64*base_size*1.2+16*(record_bytes(ep('D2',selector='E'))+record_bytes(ep('D2',selector='J')))+100*1024**2
out['storage_forecast']=dict(measured_episode_mean_bytes=avg(sizes),measured_episode_max_bytes=max(sizes),planned_nonoptional_trajectories=720+2560+512+640+32+48+64+32+4,weighted_working_records_bytes=weighted,working_records_with_25pct_reserve=weighted*1.25,git_and_temporary_reserve_multiplier=3,
    conservative_total_incremental_bytes=weighted*1.25*3+300*1024**2,
    qualification='Type-weighted measured footprint; full-suffix size retained for later contexts to avoid optimistic history scaling. A further 3x envelope allows working files, Git objects and temporary packing. Physical-search archives require streaming/compact records, not every rendered image. Preserve the separate 5 GiB raw-free floor; native macOS reclaimable availability is distinct from raw free.')
out['published_pairs_only_core_with_25pct_reserve']=out['core_plus_controls_with_25pct_reserve']-1.25*((120-33)*3*(main_u+main_g)/3600)
(OUT/'forecast.json').write_text(json.dumps(out,indent=2)+'\n')
lines=['# Measured-input budget proposal','', '**No larger campaign is authorized or executed by this calculation.** All timings are from the three frozen development sources on the recorded CPU. Whole-campaign costs are extrapolations.','', '| Block | Proposed trajectories | CPU hours before reserve | Role |','|---|---:|---:|---|']
for r in rows:lines.append(f'|{r["block"]}|{r["trajectory_or_query_count"]:,}|{r["cpu_hours"]:.2f}|{r["priority"]}|')
lines += ['',f'Input preparation, eligibility, matched-pool generation and analysis allowance: **{support_hours:.2f} hours**.',
    f'Core plus discriminating controls, including a 25% resource reserve: **{out["core_plus_controls_with_25pct_reserve"]:.2f} CPU hours**.',
    f'Including the optional precision block and the same reserve: **{out["all_blocks_with_25pct_reserve"]:.2f} CPU hours**.',
    f'An explicitly smaller, published-pairs-only main U/G cohort (all 33 original evaluation pairs, retaining the 16 continuation contexts and every specified control) would cost **{out["published_pairs_only_core_with_25pct_reserve"]:.2f} CPU hours** with reserve. The other 87 locked identities would remain unopened; this changes the target cohort and power, not its membership. It is a separate resource option requiring review, not an outcome-based fallback.',
    '', 'The continuation block is scheduled first after its necessary reference trajectories. No positive-result gate is used between its fixed comparisons. Calibration reservations remain unopened.',
    '', f'Observed wall/CPU ratios for compute-heavy runs range from {min(ratios):.2f} to {max(ratios):.2f} (median {float(np.median(ratios)):.2f}). Calendar time can be longer still if the machine is unavailable. This is a one-worker CPU-hour budget, not a promise of equal elapsed hours.',
    '', '| Streams at one configuration | Zero-hit one-sided 95% upper bound | Four-candidate upper bound (Bonferroni) | Approximate paired 80% detectable effect at discordance .3 |', '|---:|---:|---:|---:|']
for r in out['precision']:lines.append(f'|{r["n"]}|{r["zero_success_one_sided95_upper"]:.3f}|{r["four_candidate_zero_success_bonferroni_upper"]:.3f}|{r["paired_80pct_mde_at_discordance_point3"]:.3f}|')
lines += ['', 'These approximations expose limitations; they are not prospective power guarantees. Thirty-two streams target large local differences. Fresh 16-stream assessments are unbiased conditional on the estimation-based selection but imprecise at an individual state. Report paired counts/intervals, source-level heterogeneity and all failed assessments. The optional two-context 128-stream extension is fixed by metadata, not selected after seeing favorable estimates.',
    '', f'Type-weighted working-record forecast: **{weighted/2**30:.2f} GiB**, or **{weighted*1.25/2**30:.2f} GiB** with record reserve. Including Git/temporary packing and 300 MiB transport allowance gives a conservative **{out["storage_forecast"]["conservative_total_incremental_bytes"]/2**30:.2f} GiB incremental envelope**, separate from the existing 5 GiB raw-free reserve. No full dataset or rendered-candidate archive is included.',
    '', 'Native-margin physical-search timing subtracts measured image rendering/encoding/NGC work; that optimized implementation is not yet measured. Realized-NGC physical search retains it. Both require full-controller implementation audits before evaluation. Full-horizon cost projections intentionally omit savings from remaining-budget clipping. All detailed formulas, rates, assumptions and fixed source IDs are in forecast.json and proposed_design.json.']
(OUT/'BUDGET.md').write_text('\n'.join(lines)+'\n')
print(json.dumps(out),flush=True)

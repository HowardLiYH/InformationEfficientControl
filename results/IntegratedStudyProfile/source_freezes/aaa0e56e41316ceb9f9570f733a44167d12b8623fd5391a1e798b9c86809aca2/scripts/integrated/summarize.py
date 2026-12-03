"""Descriptive development outcomes and resource forecast inputs; no new fitting."""
import json,os,math,hashlib,platform,subprocess,importlib.metadata
from pathlib import Path
from collections import defaultdict
import numpy as np
from scipy.stats import beta
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'results/IntegratedStudyProfile';OUT=Path(os.environ['IEC_PROFILE_RUN_DIR'])
episodes=[];groups=defaultdict(list);searches=[];physics=[]
for p in BASE.glob('**/episode.json'):
    if 'source_freezes' in p.parts:continue
    r=json.loads(p.read_text());r['path']=str(p.relative_to(ROOT))
    tr=np.load(p.parent/'trajectory.npz');state=tr['states']
    r['pusher_path_length']=float(np.linalg.norm(np.diff(state[:,:2],axis=0),axis=1).sum())
    r['block_path_length']=float(np.linalg.norm(np.diff(state[:,2:4],axis=0),axis=1).sum())
    r['path_length_units']='native simulator position units; descriptive, not a new reward'
    r['restricted_completion_time']=r['first_hit'] if r['first_hit'] is not None else 200
    episodes.append(r)
    if r['fixed_prefix_actions']:groups[(p.parent.name.split('-then-')[0],r['mode'])].append(r)
for p in BASE.glob('**/search.json'):
    if 'source_freezes' in p.parts:continue
    r=json.loads(p.read_text())
    if 'sequence_scores' in r:r['path']=str(p.relative_to(ROOT));searches.append(r)
for p in BASE.glob('**/pool.json'):
    r=json.loads(p.read_text());r['path']=str(p.relative_to(ROOT));physics.append(r)
qrows=[]
for (prefix,policy),rs in sorted(groups.items()):
    n=len(rs);s=sum(r['native_success'] for r in rs)
    qrows.append(dict(prefix=prefix,continuation=policy,n=n,successes=s,q_hat=s/n,cp95=[0 if s==0 else float(beta.ppf(.025,s,n-s+1)),1 if s==n else float(beta.ppf(.975,s+1,n-s))],one_sided95_upper=1 if s==n else float(beta.ppf(.95,s+1,n-s)),cpu_mean=float(np.mean([r['cpu_seconds'] for r in rs])),terminal_margin_mean=float(np.mean([r['terminal_margin'] for r in rs])),terminal_margin_range=[min(r['terminal_margin'] for r in rs),max(r['terminal_margin'] for r in rs)]))
qrows.sort(key=lambda r:(r['prefix']=='G',r['continuation']=='G'))
paired=[]
for policy in ('U','G'):
    u={r['seed']:r for r in groups[('U',policy)]};g={r['seed']:r for r in groups[('G',policy)]};seeds=sorted(u.keys()&g.keys())
    d=np.array([int(g[s]['native_success'])-int(u[s]['native_success']) for s in seeds])
    paired.append(dict(policy=policy,paired_seeds=seeds,success_difference_GminusU=float(d.mean()) if len(d) else None,discordant=int(np.count_nonzero(d)),sample_variance=float(d.var(ddof=1)) if len(d)>1 else None,warning='zero empirical variance is not zero population uncertainty; candidates and seeds are not independent source episodes'))
def size(path):return sum(p.stat().st_size for p in path.rglob('*') if p.is_file())
ledger=[json.loads(s) for s in (BASE/'runs.jsonl').read_text().splitlines()];done=[r for r in ledger if r['event']=='finished']
summary=dict(episodes=episodes,continuations=qrows,paired=paired,searches=searches,physical_pools=physics,completed_run_cpu=sum(r['cpu_seconds'] for r in done)+60,current_analysis_cpu_pending=True,peak_rss_bytes=max(r['peak_rss_bytes_macos'] for r in done),minimum_raw_free_bytes=min(r['minimum_raw_free_bytes'] for r in done),results_bytes=size(BASE),transport_cache_bytes=size(ROOT/'cache/IntegratedStudyProfile'),host=platform.platform(),hardware='unavailable unless verified hardware record exists')

if (BASE/'HARDWARE.json').exists():
    summary['hardware_metadata']=json.loads((BASE/'HARDWARE.json').read_text());summary['hardware']=summary['hardware_metadata']['cpu_model']
summary['python_version']=platform.python_version();summary['package_versions']={}
for name in ('numpy','scipy','torch','pymunk','gymnasium','Pillow','transformers'):
    try:summary['package_versions'][name]=importlib.metadata.version(name)
    except importlib.metadata.PackageNotFoundError:summary['package_versions'][name]='source/cache dependency; see dependency hashes'
(OUT/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
lines=['# Development-only profiling results','', 'Continuation estimates are conditional on the frozen D0 prefixes and continuation controller; these 32 rollouts are not 32 source episodes.','', '|Prefix|Continuation|Successes|Estimate|95% exact marginal interval|Mean CPU s|','|---|---|---:|---:|---|---:|']
for r in qrows:lines.append(f'|{r["prefix"]}|{r["continuation"]}|{r["successes"]}/{r["n"]}|{r["q_hat"]:.3f}|[{r["cp95"][0]:.3f},{r["cp95"][1]:.3f}]|{r["cpu_mean"]:.2f}|')
lines+=['','Intervals are exact under the declared independent Bernoulli-stream model and marginal across configurations. The fixed PRNG seed bank is a Monte Carlo approximation, not a proof of independence or certified physical unreachability. Empirical-max regret is descriptive and not a simultaneous certificate.','', '|Context|Controller|H/r|Budget|Selector|Success / first hit|Queries|Terminal / min margin|Sequence scores|CPU s|','|---|---|---|---|---|---|---:|---|---:|---:|']
for r in episodes:
    if r['fixed_prefix_actions']:continue
    lines.append(f'|{r["context"]}|{r["mode"]}|{r["horizon"]}/{r["execution_prefix"]}|{r["budget_mode"]}|{r["selector"]}|{r["native_success"]} / {r["first_hit"]}|{r["queries"]}|{r["terminal_margin"]:.4f} / {r["minimum_margin"]:.4f}|{r["sequence_scores"]}|{r["cpu_seconds"]:.2f}|')
(OUT/'RESULTS.md').write_text('\n'.join(lines)+'\n');print(json.dumps(dict(episodes=len(episodes),continuations=qrows,completed_cpu=summary['completed_run_cpu'],bytes=summary['results_bytes'])),flush=True)

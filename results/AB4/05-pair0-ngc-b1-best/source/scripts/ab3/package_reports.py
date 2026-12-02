"""Administrative rendering of already-computed evidence; no scientific imports."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'results/AB3';REPORT=ROOT/'research/AB3'
a=json.loads((BASE/'36-matched-evidence-analysis/analysis.json').read_text())
t=json.loads((BASE/'37-saved-query-attribution/attribution.json').read_text())
v=json.loads((BASE/'39-final-numerical-verification/verification.json').read_text())
ledger=[json.loads(s) for s in (BASE/'runs.jsonl').read_text().splitlines()]
ends=[r for r in ledger if r['event']=='finished'];cpu=ends[-1]['cumulative_cpu_seconds']
lines=['# Complete matched-baseline results','',
'**Established methods resolve binary success on every tested cell through B1-best and through NGC-B1-best.** This is a bounded source-distribution diagnostic, not a population reliability guarantee or a new algorithm. The two cohorts remain separate.','',
'The accepted AB2 mean-return references are pinned at `1dd9e59664db93586153c7fdf75446b89b2eca34`. All twenty regenerated initial B1/B2 searches reproduce all 9,000 action sequences, scores and final mean actions bitwise. Eight additional mean/best initial-search comparisons also match exactly. Later episodes replan at their own reached states.','',
'## Summary by cohort','',
'Old: five previously observed physical pairs × two planner seeds. New: two outcome-independent pairs selected before AB3 × the same two seeds, admitted by the recorded resource gate. Neither cohort is certified independent of checkpoint training.','']
for cohort in ['old','new']:
 lines+=['### '+('Previously observed ten cells' if cohort=='old' else 'Four prospective additional cells'),'',
 '| Controller | Success | Mean terminal error, px | Mean steps, all episodes | Mean steps, successes only | Solves |',
 '|---|---:|---:|---:|---:|---:|']
 for r in [s for s in a['summary'] if s['cohort']==cohort]:
  success_steps='—' if r['mean_steps_successful_episodes'] is None else f"{r['mean_steps_successful_episodes']:.2f}"
  lines.append(f"| {r['method']} | {r['successes']}/{r['episodes']} | {r['mean_terminal_error_px']:.3f} | {r['mean_steps_all_episodes']:.2f} | {success_steps} | {r['solve_count']} |")
 r=next(s for s in t['NGC_summary'] if s['cohort']==cohort)
 lines.append(f"| NGC-B1-best | {r['successes']}/{r['episodes']} | {r['mean_terminal_error_px']:.3f} | {r['mean_steps']:.2f} | {r['mean_steps_successful_episodes']:.2f} | {r['solve_count']} |")
 lines+=['','Failures are censored at 50 steps. Success-only means compare different subsets when success rates differ; they are not an unbiased speed comparison.','']
lines+=['## Every matched episode','',
'Each entry is **S/F; executed steps; terminal goal error in pixels**. This is the actual stopped controller trace, not a complete-horizon replay.','']
methods=['B1-mean','B1-best','B2-mean','B2-best','NGC-B1-best']
episodes=a['episodes']+t['NGC_cells']
for pairs,label in [(range(5),'Previously observed'),(range(5,7),'Prospective additional')]:
 lines+=['### '+label,'','| Pair / seed | B1 mean | B1 best | B2 mean | B2 best | NGC B1 best |','|---|---|---|---|---|---|']
 for pair in pairs:
  for seed in [42,43]:
   values=[]
   for method in methods:
    r=next(r for r in episodes if (r['pair'],r['planner_seed'],r['method'])==(pair,seed,method))
    values.append(f"{'S' if r['success'] else 'F'}; {r['steps']}; {r['physical_terminal_error_px']:.2f}")
   lines.append('| '+f'{pair} / {seed}'+' | '+' | '.join(values)+' |')
 lines+=['']
lines+=['![Matched success outcomes](../../results/AB3/38-final-review-figure/matched-success.png)','',
'## Prediction, finite-pool optimization and computation','',
'Prediction error is Euclidean latent error of the selected sequence at the common initial context. Mean residual is the returned score minus the minimum recorded score over all samples plus the final mean, clamped at zero. L2 and NGC use different score scales; their residual magnitudes are not pooled or compared across objectives.','',
'| Cohort | Controller | Mean initial latent error | Mean recorded residual | Mean search CPU per solve, s | Episode + diagnostics CPU, s |',
'|---|---|---:|---:|---:|---:|']
for cohort in ['old','new']:
 for r in [s for s in a['summary'] if s['cohort']==cohort]:
  lines.append(f"| {cohort} | {r['method']} | {r['mean_initial_prediction_error']:.4f} | {r['mean_recorded_optimization_residual']:.4f} | {r['mean_search_cpu_seconds_per_solve']:.3f} | {r['episode_and_diagnostic_cpu_seconds_total']:.3f} |")
 r=next(s for s in t['NGC_summary'] if s['cohort']==cohort)
 lines.append(f"| {cohort} | NGC-B1-best | {r['mean_initial_prediction_error']:.4f} | 0 | {r['mean_search_cpu_seconds_per_solve']:.3f} | {r['episode_and_diagnostic_cpu_seconds_total']:.3f} |")
lines+=['',
'Search CPU excludes the post-search mean query, selected-plan audit, model initialization and evaluator replays; the episode column includes return processing and diagnostics but excludes model initialization. Raw records separately retain wall times and, for best arms, planning-and-return times. Old mean-arm timings were recorded in AB2 and are not newly charged AB3 CPU; small timing differences are not controlled speed benchmarks. NGC additionally consumes source observations and offline graph construction. Its access/pilot/build attempts cost 265.151918 CPU seconds in total.','',
'The original 300 samples × 30 iterations × 30 elites, five action blocks, 25-step plan, 50-step episode, effective-action transformation and one-frame observation interface are unchanged. Best retention is attributed to established CEM practice; no simulator outcome selects actions. The final mean is included, exact ties prefer it, and a separate selected-plan re-query cannot change the choice.','',
'| Additional AB3 operation | Recorded sequence count |','|---|---:|']
for name,key in [('CEM search scores','search_sequences'),('Final mean scores','mean_sequences'),('Selected-plan audit scores','selected_audit_sequences'),('Evaluator raw/effective predictor rollouts','diagnostic_prediction_sequences'),('Evaluator full-horizon simulator replays','diagnostic_simulator_sequences'),('NGC objective-only scores on stored latents','ngc_stored_latent_objective_scores')]:lines.append(f'| {name} | {v["query_totals"][key]:,} |')
lines+=['',
'These counts cover 50 new actual episodes and 64 solves. The 20 pinned AB2 mean-reference episodes remain unchanged and are not new executions. Image encodings for replay outcomes/goals and graph nodes are also charged in the CPU ledger; predictor sequence counts are not counts of internal neural-layer calls. NGC selected-score re-query discrepancies all satisfy the frozen tolerance.','',
'## Scientific interpretation','',
'B1-best removes the old two failures and succeeds on all four new cells. B2-best improves both cohorts but still fails two old and three new cells. The unchanged NGC cost in B1-best succeeds throughout, with fewer mean steps than L2 B1-best in both cohorts; it is not faster in every paired cell. Best retention itself is not uniformly faster: pair 6 takes 17 steps under B1-mean and 22 under B1-best for both seeds. Lower predicted terminal cost does not guarantee faster first-hit success.','',
'The controlled NGC arm changes its objective only within B1-best; it does not reproduce the paper\'s main three-frame executed-history protocol. A newly reconstructed graph is not a recovered author artifact. The [NGC report](NGC_FEASIBILITY.md) preserves the strong published evidence and all convention differences.','',
'Seven physical pairs with two planner seeds provide local paired evidence, not fourteen independent physical systems. Five pairs were already observed; only two were prospectively added. No population significance, benchmark superiority, representation insufficiency or new theorem is established. Full sampled-pool physical regret, online uncertainty coverage and general closed-loop guarantees remain unmeasured. See [attribution](RESIDUAL_FAILURE_ATTRIBUTION.md) and [contribution selection](CONTRIBUTION_PROPOSAL.md).','',
'[Raw analysis](../../results/AB3/36-matched-evidence-analysis/analysis.json) · [attribution](../../results/AB3/37-saved-query-attribution/attribution.json) · [numerical verification](../../results/AB3/39-final-numerical-verification/verification.json) · [resource ledger](../../results/AB3/RESOURCE_LEDGER.md).','']
(REPORT/'MATCHED_BASELINE_RESULTS.md').write_text('\n'.join(lines))
lines=['# AB3 scientific resource ledger','',f'Completed **{len(ends)} runs; {cpu:.6f} / 1,800 scientific CPU seconds**. One serial scientific worker and one numerical thread; no training, GPU or paid service. Every recorded reservation/completion retains at least 5 GiB free. Four asynchronous network connections during graph access are I/O only.','',
'All imports, failed/interrupted access attempts, extraction, graph construction, model/simulator execution, analysis, plots and numerical checks are charged. Administrative formatting, file hashes and Git delivery do not execute scientific models. CPU is measured from child-process user + system resource usage; wall time includes network waiting. Unused allowance does not authorize another experiment.','',
'| Run | CPU seconds | Wall seconds | Exit |','|---|---:|---:|---:|']
for r in ends:lines.append(f"| {r['run']} | {r['cpu_seconds']:.6f} | {r['wall_seconds']:.3f} | {r['exit_code']} |")
lines+=['','Runs 12 and 15 were explicitly interrupted for access-engineering changes; their assessments, partial data and charges are preserved. Run 36\'s first plot had overlapping labels/low-contrast text; run 38 renders the same saved outcomes readably, preserving the first plot. No scientific metric was changed.','',
'The [optional cohort gate](optional_cohort_gate.json) was evaluated at 706.931648 CPU seconds, before additional-source extraction/outcomes, with a conservative 780-second reservation. The [additional NGC gate](optional_ngc_gate.json) was evaluated at 973.657730 seconds and reserved 348 seconds. Pair/seed selection was already fixed in the prospective contract.','',
'[Exact commands and resource records](runs.jsonl) · [final integrity](FINAL_INTEGRITY.json) · [evidence index](README.md).','']
(BASE/'RESOURCE_LEDGER.md').write_text('\n'.join(lines))
print('Rendered result tables and ledger from completed saved evidence.')

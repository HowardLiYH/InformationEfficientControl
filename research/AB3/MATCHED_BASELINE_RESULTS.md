# Complete matched-baseline results

**Established methods resolve binary success on every tested cell through B1-best and through NGC-B1-best.** This is a bounded source-distribution diagnostic, not a population reliability guarantee or a new algorithm. The two cohorts remain separate.

The accepted AB2 mean-return references are pinned at `1dd9e59664db93586153c7fdf75446b89b2eca34`. All twenty regenerated initial B1/B2 searches reproduce all 9,000 action sequences, scores and final mean actions bitwise. Eight additional mean/best initial-search comparisons also match exactly. Later episodes replan at their own reached states.

## Summary by cohort

Old: five previously observed physical pairs × two planner seeds. New: two outcome-independent pairs selected before AB3 × the same two seeds, admitted by the recorded resource gate. Neither cohort is certified independent of checkpoint training.

### Previously observed ten cells

| Controller | Success | Mean terminal error, px | Mean steps, all episodes | Mean steps, successes only | Solves |
|---|---:|---:|---:|---:|---:|
| B1-mean | 8/10 | 19.602 | 26.80 | 21.00 | 12 |
| B1-best | 10/10 | 13.863 | 22.40 | 22.40 | 11 |
| B2-mean | 6/10 | 28.707 | 36.50 | 27.50 | 16 |
| B2-best | 8/10 | 21.694 | 29.20 | 24.00 | 14 |
| NGC-B1-best | 10/10 | 12.629 | 18.80 | 18.80 | 10 |

Failures are censored at 50 steps. Success-only means compare different subsets when success rates differ; they are not an unbiased speed comparison.

### Four prospective additional cells

| Controller | Success | Mean terminal error, px | Mean steps, all episodes | Mean steps, successes only | Solves |
|---|---:|---:|---:|---:|---:|
| B1-mean | 3/4 | 26.111 | 26.25 | 18.33 | 5 |
| B1-best | 4/4 | 12.896 | 21.75 | 21.75 | 4 |
| B2-mean | 0/4 | 53.104 | 50.00 | — | 8 |
| B2-best | 1/4 | 37.596 | 48.00 | 42.00 | 8 |
| NGC-B1-best | 4/4 | 13.518 | 19.00 | 19.00 | 4 |

Failures are censored at 50 steps. Success-only means compare different subsets when success rates differ; they are not an unbiased speed comparison.

## Every matched episode

Each entry is **S/F; executed steps; terminal goal error in pixels**. This is the actual stopped controller trace, not a complete-horizon replay.

### Previously observed

| Pair / seed | B1 mean | B1 best | B2 mean | B2 best | NGC B1 best |
|---|---|---|---|---|---|
| 0 / 42 | F; 50; 43.79 | S; 21; 15.94 | F; 50; 59.12 | F; 50; 59.03 | S; 17; 14.62 |
| 0 / 43 | F; 50; 43.57 | S; 34; 14.30 | F; 50; 43.16 | F; 50; 58.12 | S; 22; 14.79 |
| 1 / 42 | S; 21; 14.35 | S; 20; 14.02 | S; 17; 15.04 | S; 16; 15.93 | S; 9; 12.47 |
| 1 / 43 | S; 21; 15.09 | S; 21; 11.62 | S; 16; 15.92 | S; 17; 14.03 | S; 16; 15.25 |
| 2 / 42 | S; 21; 12.51 | S; 20; 13.60 | S; 41; 15.60 | S; 17; 14.29 | S; 19; 11.87 |
| 2 / 43 | S; 20; 14.03 | S; 20; 15.92 | S; 25; 15.28 | S; 18; 15.84 | S; 19; 13.13 |
| 3 / 42 | S; 22; 12.17 | S; 22; 12.08 | F; 50; 52.28 | S; 41; 14.91 | S; 22; 10.70 |
| 3 / 43 | S; 21; 13.68 | S; 23; 12.23 | F; 50; 52.10 | S; 37; 14.72 | S; 23; 12.26 |
| 4 / 42 | S; 22; 11.09 | S; 22; 14.13 | S; 22; 5.07 | S; 22; 5.07 | S; 21; 10.63 |
| 4 / 43 | S; 20; 15.74 | S; 21; 14.79 | S; 44; 13.49 | S; 24; 5.01 | S; 20; 10.57 |

### Prospective additional

| Pair / seed | B1 mean | B1 best | B2 mean | B2 best | NGC B1 best |
|---|---|---|---|---|---|
| 5 / 42 | F; 50; 59.87 | S; 20; 13.67 | F; 50; 38.57 | F; 50; 50.63 | S; 21; 11.44 |
| 5 / 43 | S; 21; 15.12 | S; 23; 11.51 | F; 50; 60.02 | F; 50; 57.85 | S; 20; 12.95 |
| 6 / 42 | S; 17; 15.52 | S; 22; 10.98 | F; 50; 57.23 | F; 50; 27.43 | S; 13; 13.80 |
| 6 / 43 | S; 17; 13.94 | S; 22; 15.43 | F; 50; 56.60 | S; 42; 14.48 | S; 22; 15.87 |

![Matched success outcomes](../../results/AB3/38-final-review-figure/matched-success.png)

## Prediction, finite-pool optimization and computation

Prediction error is Euclidean latent error of the selected sequence at the common initial context. Mean residual is the returned score minus the minimum recorded score over all samples plus the final mean, clamped at zero. L2 and NGC use different score scales; their residual magnitudes are not pooled or compared across objectives.

| Cohort | Controller | Mean initial latent error | Mean recorded residual | Mean search CPU per solve, s | Episode + diagnostics CPU, s |
|---|---|---:|---:|---:|---:|
| old | B1-mean | 3.9997 | 61.4509 | 10.693 | 131.798 |
| old | B1-best | 5.5358 | 0.0000 | 9.881 | 112.850 |
| old | B2-mean | 5.6217 | 51.0022 | 10.966 | 180.506 |
| old | B2-best | 5.9600 | 0.0000 | 9.857 | 143.135 |
| old | NGC-B1-best | 4.3369 | 0 | 12.330 | 126.804 |
| new | B1-mean | 3.6754 | 140.0741 | 9.798 | 50.442 |
| new | B1-best | 4.0502 | 0.0000 | 9.862 | 40.816 |
| new | B2-mean | 6.9442 | 37.4336 | 9.812 | 80.991 |
| new | B2-best | 7.1045 | 0.0000 | 9.830 | 81.424 |
| new | NGC-B1-best | 3.5923 | 0 | 12.326 | 50.721 |

Search CPU excludes the post-search mean query, selected-plan audit, model initialization and evaluator replays; the episode column includes return processing and diagnostics but excludes model initialization. Raw records separately retain wall times and, for best arms, planning-and-return times. Old mean-arm timings were recorded in AB2 and are not newly charged AB3 CPU; small timing differences are not controlled speed benchmarks. NGC additionally consumes source observations and offline graph construction. Its access/pilot/build attempts cost 265.151918 CPU seconds in total.

The original 300 samples × 30 iterations × 30 elites, five action blocks, 25-step plan, 50-step episode, effective-action transformation and one-frame observation interface are unchanged. Best retention is attributed to established CEM practice; no simulator outcome selects actions. The final mean is included, exact ties prefer it, and a separate selected-plan re-query cannot change the choice.

| Additional AB3 operation | Recorded sequence count |
|---|---:|
| CEM search scores | 576,000 |
| Final mean scores | 64 |
| Selected-plan audit scores | 51 |
| Evaluator raw/effective predictor rollouts | 640 |
| Evaluator full-horizon simulator replays | 320 |
| NGC objective-only scores on stored latents | 140 |

These counts cover 50 new actual episodes and 64 solves. The 20 pinned AB2 mean-reference episodes remain unchanged and are not new executions. Image encodings for replay outcomes/goals and graph nodes are also charged in the CPU ledger; predictor sequence counts are not counts of internal neural-layer calls. NGC selected-score re-query discrepancies all satisfy the frozen tolerance.

## Scientific interpretation

B1-best removes the old two failures and succeeds on all four new cells. B2-best improves both cohorts but still fails two old and three new cells. The unchanged NGC cost in B1-best succeeds throughout, with fewer mean steps than L2 B1-best in both cohorts; it is not faster in every paired cell. Best retention itself is not uniformly faster: pair 6 takes 17 steps under B1-mean and 22 under B1-best for both seeds. Lower predicted terminal cost does not guarantee faster first-hit success.

The controlled NGC arm changes its objective only within B1-best; it does not reproduce the paper's main three-frame executed-history protocol. A newly reconstructed graph is not a recovered author artifact. The [NGC report](NGC_FEASIBILITY.md) preserves the strong published evidence and all convention differences.

Seven physical pairs with two planner seeds provide local paired evidence, not fourteen independent physical systems. Five pairs were already observed; only two were prospectively added. No population significance, benchmark superiority, representation insufficiency or new theorem is established. Full sampled-pool physical regret, online uncertainty coverage and general closed-loop guarantees remain unmeasured. See [attribution](RESIDUAL_FAILURE_ATTRIBUTION.md) and [contribution selection](CONTRIBUTION_PROPOSAL.md).

[Raw analysis](../../results/AB3/36-matched-evidence-analysis/analysis.json) · [attribution](../../results/AB3/37-saved-query-attribution/attribution.json) · [numerical verification](../../results/AB3/39-final-numerical-verification/verification.json) · [resource ledger](../../results/AB3/RESOURCE_LEDGER.md).

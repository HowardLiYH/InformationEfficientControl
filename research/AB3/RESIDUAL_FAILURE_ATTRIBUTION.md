# Residual failure attribution after consolidation

**No unresolved binary-success failure remains under both strong consolidated comparators in these tested cells.** B1-best and NGC-B1-best each succeed on all ten old cells and all four new cells. Prediction errors and ranking reversals still exist. They require precise interpretation, not an automatic representation-learning intervention.

## Established implementation and optimization findings

AB2's exact effective-action mapping is preserved. All twenty old initial CEM searches match their AB2 actions, costs and fitted means bitwise; eight new mean/best initial searches also match. Changing only the return rule therefore isolates a real finite-pool selection defect. Every best arm has zero recorded-score residual over all 9,000 samples plus its final mean. Actual closed-loop comparisons, not post-hoc successful replays, establish the success improvements.

Zero sampled-pool residual does not remove search-coverage limitations. At pair 0 / seed 42, B1-best finds a feasible effective-action sequence with predicted L2 cost 24.0956, actual L2 cost 11.2404 and 25-step terminal distance 1.9096 px; B2-best's initial selected sequence has predicted cost 275.2293, actual cost 315.0718 and terminal distance 43.5386 px. The B1 sequence reaches the goal; the B2 sequence does not. Both are evaluated at the same initial image and goal under the same frozen predictor/readout and effective-action mapping. Thus a much better-scored physically successful admissible sequence exists outside what this B2 search selected. This is direct evidence of a finite-search shortfall, not a proof that all B2 failures have only one cause.

The additional pairs reinforce that interpretation: initial B1-best costs on pair 5 are 65.2224/8.5974 versus B2-best's 278.9168/278.7187, and on pair 6 are 15.6511/15.6756 versus 238.7682/239.5146. All four initial B1 sequences reach the goal; none of the four initial B2 sequences does. All B1 effective physical actions remain within the same admissible bounds. B2's later replan succeeds only at pair 6 / seed 43. These observations concern the fixed PETS recurrence/settings; they do not imply bounded sampling is inherently inferior or that a new optimizer is needed. The established B1 search already resolves these cases.

A countervailing record prevents overstatement: pair 0 / seed 43 has a lower initial predicted B1 cost than B2, but a higher realized latent cost, and neither first plan succeeds. B1 succeeds only after replanning at its own reached state. Search, prediction and closed-loop state visitation interact.

## Prediction and readout diagnostics

The following counts are the number of replan contexts containing at least one strict reversal between the deployed sequence and the fixed diagnostic alternatives. They are descriptive, overlapping events, not independent trials or causal failure probabilities. Old mean-reference subsets contain four sequences; new/best subsets contain five, with possible duplicates. Later replan states differ by controller.

| Cohort / controller | Replan contexts | Predicted-to-realized cost reversal | Realized-cost/Euclidean reversal | Realized-cost/doorway reversal |
|---|---:|---:|---:|---:|
| Old B1-best | 11 | 4 | 0 | 0 |
| Old B2-best | 14 | 4 | 3 | 3 |
| Old NGC-B1-best | 10 | 2 | 0 | 0 |
| New B1-best | 4 | 0 | 0 | 0 |
| New B2-best | 8 | 3 | 4 | 4 |
| New NGC-B1-best | 4 | 1 | 0 | 0 |

Mean initial latent errors remain nonzero: B1-best 5.5358 old / 4.0502 new, B2-best 5.9600 / 7.1045, and NGC-B1-best 4.3369 / 3.5923. These controllers select different sequences; the values do not show the frozen model itself became more accurate. In the old cohort B1-mean has lower mean initial latent error (3.9997) than B1-best, despite lower success. Average prediction error is not a sufficient control-reliability criterion.

No best-arm fixed replay subset contains a failed selected replay with a successful alternative, although several mean-arm subsets do. This does not rule out missed successful alternatives among the other thousands of samples. The complete sampled pool was not physically replayed.

The author's doorway proxy is applied only to saved physical states, under the pre-NGC attribution amendment. It agrees with the selected-versus-alternative Euclidean reversal counts above, but that agreement is local to these subsets. It is a discretized wall-centerline path proxy, not an exact finite-thickness optimal-control value. The primary 16-pixel success criterion is unchanged.

## Local NGC mathematics on actual planning queries

The existing AB-M4 condition is checked on 70 saved predicted/actual query pairs. **0/70 satisfy its sufficient radius**, 4 change direct/graph branch, 50 change nearest-anchor set, and 2 have exact-geometry cost change larger than latent prediction error. All fourteen corresponding NGC controller episodes succeed. Consequently, failure of this local sufficient condition cannot serve as a failure detector here. The two excess-change events show that a global 1-Lipschitz shortcut is unsafe on these actual query pairs; they do not establish a damaging discontinuity or a need to smooth the readout.

Both excess-change events concern the **unselected fitted-mean diagnostic**, not the deployed sequence: pair 0 / seed 42 has cost change 7.2150 versus latent error 4.9422, and pair 3 / seed 42 has 4.1614 versus 4.1240. Both change branch and anchor set. This distinction further limits their use as evidence for a controller modification.

Exact-geometry calculations use float64 Euclidean node distances with a fixed graph-distance table. Source float32 versus float64 cost discrepancies are recorded separately: maximum 3.0917e-5 for predicted queries and 1.0922e-4 for realized queries. All selected-plan source re-queries satisfy the AB2 tolerance. No numerical discrepancy is silently repaired or used to change the deployed plan.

The finite-subset comparison reuses the frozen AB2 affine calibration. Its retrospective bound is below the observed subset physical range in 8/11 old B1-best contexts, 5/14 old B2-best, 3/4 new B1-best and 1/8 new B2-best. These maxima are measured on the same small subsets; no unexecuted-sample coverage or prospective performance guarantee follows. The proofs and their classical provenance are in the [framework](ATTRIBUTION_FRAMEWORK.md) and [mathematical register](../../literature/MATHEMATICAL_PROVENANCE.md).

## What is and is not established

| Question | Status and implication |
|---|---|
| Does retaining a better scored sample fix real mean-return failures? | **Established on these saved matched executions.** Old B1 8→10 and B2 6→8 successes; new B1 3→4 and B2 0→1. This is established-method evidence, not novel optimization. |
| Is retention uniformly better in physical performance? | **No.** Pair 6 B1-mean succeeds in 17 steps versus 22 for best retention, for both seeds. Terminal-score minimization and first-hit time are distinct objectives. |
| Does a strong existing readout remain competitive? | **Yes, descriptively.** NGC matches B1-best success and has lower mean steps in both cohorts, with extra graph access/build cost and higher online search CPU. |
| Are remaining B2 failures a necessary representation bottleneck? | **Unsupported.** Same frozen representation with established B1-best or NGC succeeds; shared-context records expose worse B2 search minima. |
| Are planning-query errors calibrated uncertainty sets? | **Untested.** No error estimator or coverage claim was introduced. Retrospective errors are not online uncertainty. |
| Is representation ambiguity demonstrated? | **No.** No equal-representation/incompatible-decision witness was established. Readout reversals alone do not prove information loss. |
| Are broad reliability, optimal speed or nonlinear safety established? | **Untested.** Seven pairs, two seeds, fixed task/horizon and no certified training holdout cannot support those claims. |

The appropriate next contribution decision is therefore an independent validation of the existing-method explanation, not an original encoder, predictor, readout or optimizer. The sustained research direction remains control-relevant decision reliability; this bounded gate does not conclude that the broader field is solved.

[Complete raw attribution](../../results/AB3/37-saved-query-attribution/attribution.json) · [matched outcomes](MATCHED_BASELINE_RESULTS.md) · [contribution proposal](CONTRIBUTION_PROPOSAL.md).

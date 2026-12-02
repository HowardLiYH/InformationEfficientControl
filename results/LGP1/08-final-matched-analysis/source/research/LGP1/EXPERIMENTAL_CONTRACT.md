# LGP1 prospective experimental contract

Frozen before new fitting and evaluation. Base: `1c8188cf7d242426937064d1b3ff6ce3832cb336`. New phase LGP1 preserves, rather than rewrites, DAC1–DAC3.

## Full comparison and resource plan

Run all five arms on source pairs **21 (episode5064/start16)** and **22 (episode5121/start54)**, planner seed42. These are the next source-order offset100/seed0 entries after previously inspected 0–20. No selection by outcome; no replacement. Use all five arms even if earlier ones fail. No optional expansion. They are graph-excluded new local episodes, not certified checkpoint-training holdouts.

Arms: `NGC-best`, `SE-rerank`, `SPO-rerank`, `SE-search`, `SPO-search`. Each uses 200 primitive actions maximum, planning/executing25 per solve, at most8 replans, CEM300×30/top30 and retained best including the separately scored final mean. Existing full5000-node NGC, official LeWM, effective action transformation and real executed history remain unchanged. Search arms change the scoring objective, not the solver/budget. Each controller replans at its own visited state.

DAC3 took roughly130 CPU seconds per controller episode including diagnostics. Ten episodes are estimated at1,300 seconds; allow up to1,550 for them plus180 for fitting/audits/access and70 for final analysis. The serial ledger enforces the1,800 ceiling, including failures/imports. No outcome-dependent arm omission. If a hard resource/access failure prevents completion, preserve the incomplete contract and explicitly report it rather than replace cells. Five-GiB reserve remains mandatory; no new dependencies are needed.

## Matched fitting

Use every eligible distinct historical pool from DAC1–DAC3 on pairs0–20. Deduplicate by source pair, input hash, plan and feature bytes. Every inspected episode is development only. The unchanged28 deployable features contain predicted NGC, latent errors/projections and action summaries; physical states supply offline labels only. Target c is terminal native M=max(joint-position-error/20,wrapped-angle/(π/9)). Native success remains M<1.

Three development folds are fixed by pair_id modulo3. Recompute feature means/scales and target mean/std using training groups only. Weight each episode equally and each pool equally within its episode. Native targets are normalized using training-only mean/std to make regularization units explicit. Linear capacity is identical:28 slopes and one intercept. SE uses averaged half squared error; SPO+ uses the established per-pool loss max_j(c_j−2s_j)+2s_i*−c_i*, i*=first argmin(c). Both add λ||theta||²/2. Since SPO+ is invariant to a shared intercept, set that intercept by training-only mean residual, solely for reporting absolute prediction error; decisions are unchanged.

For each loss choose λ from the same prespecified grid {0.01,0.1,1} by equal-episode held-fold mean physical selection regret; exact ties prefer larger λ. No architecture or feature sweep. Report all fold/grid results, ranking, top3 elite quality and absolute/difference error separately. Final refit uses all development groups. SE is solved by linear equations; SPO+ by its convex epigraph QP with SciPy SLSQP, analytic gradient/linear constraints, ftol1e-9/maxiter500. Retain convergence/residual records. Independent formula/subgradient/reference and small-QP checks precede deployment. A failed numerical check blocks deployment until corrected, not an efficacy gate.

## Search integration and scoring semantics

Reranking arms use the existing NGC search and its16-plan shortlist: top8 distinct candidates, final mean if distinct, then earliest distinct samples. Search arms evaluate the corresponding **same fitted native-M score at every CEM iteration**. Their shortlist follows the identical construction under that search objective. All sampled plans and the mean are compared using the same fixed score map for best retention. No per-iteration z-scoring or physical-outcome selection.

TRM v3 uses an endpoint/goal head and also a candidate-standardized hybrid. This phase tests the integration mechanism using our linear head, native labels and historical replays. It is not TRM reproduction, its pair training recipe, or a hybrid-cost ablation. Candidate-standardized hybrids alter relative weights between iterations; retaining their historical normalized scores would be invalid without rescoring a common set. Our fixed development normalization avoids that issue. No uncertainty bands or coverage certificate are introduced.

Score all9001 model sequences per solve. Integrated arms additionally evaluate9001 head scores; rerank arms evaluate16 deployed head scores. Diagnostic counterfactual head scores are accounted separately. The unchanged NGC is still evaluated in integrated arms because it is a feature. Reuse only identical initial NGC searches across the three NGC-proposer arms, with input/RNG/hash checks and separate logical versus actual computation. Integration arms get independent searches from the same seed. No reuse of later states on the assumption they coincide.

## Evaluator diagnostics and interpretation

Write the selected index before future simulator replays. Replay the same16 candidates with complete contact history for evaluator-only truth, then execute the selected plan in the actual environment and verify its prefix. Log native success/first hit, steps, terminal/minimum M, path length, candidate physical regret, sign/rank metrics, top3 elite regret, prediction errors and CPU. Record available native hits and best physical margin **within the replayed shortlist**, not all9001 search candidates. No claim of full candidate coverage follows from16 replays.

At common initial states, compare available shortlist quality across generators; later pools belong to different policies. Compare all three scores on each exact replayed pool, while keeping actual controller outcomes separate. Candidate queries are dependent, not independent trials. Track feature magnitudes outside development ranges, selected predicted versus realized M and score reductions across search iterations to assess extrapolation/exploitation descriptively. No causal claim about representation loss, optimal reachability, or a guaranteed benefit follows from these diagnostics.

Freeze artifact hashes/source pins before evaluation. No test labels affect coefficients, regularization, shortlist or future selection. Targeted source verification remains continuous. If failures persist, inspect PRISM release compatibility and its mean-only/uncertainty-weighted distinction; do not execute a proposal method automatically.

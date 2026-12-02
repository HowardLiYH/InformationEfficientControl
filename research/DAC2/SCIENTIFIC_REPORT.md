# DAC2 — fitted prototype and native-goal evaluation

**Decision: the current calibration prototype has not demonstrated useful native-goal control improvement. Do not scale or promote it as an effective new method on this evidence.** The authorized study is complete: both ridge models were fitted, their uncertainty radii were calibrated and frozen, and all four principal controllers plus the L2 reference ran actual full episodes on both reserved cases. Every controller achieved **0/2 native successes** within the original 200-action limit. Relative-regret improved terminal goal margin over NGC on both cases, substantially on one, but did not consistently improve the latent decision quantities it was designed to improve.

This is a bounded negative/mixed result about this fixed prototype, not a rejection of decision-aware learning or the broader research program. No algorithm was redesigned after evaluation. The failed DAC1 gate remains unchanged; DAC2 had separate user authorization and did not require another oracle gate.

## What was fixed, fitted and executed

The [contract](EXPERIMENTAL_CONTRACT.md) was committed at `aba25e40150e7ff9fdb7ee7c4c4e4f68ca853f8a` before new outcomes. The official frozen LeWM encoder/predictor, source PushT physics, source goal, full reconstructed 5,000-node NGC graph, effective action transformation, best-candidate retention and published executed-history mechanics were retained. Offset 100, 200 primitive actions, 25-action planning/execution blocks, CEM 300 samples × 30 iterations with 30 elites and seed 42, and the existing 16-candidate shortlist were unchanged. After the initial query, the predictor receives three real history frames and the corresponding two executed action blocks. No physical-state feature or future simulator result selects a deployed action.

Eight existing DAC1 development contexts supplied 128 candidate labels. Pointwise ridge has 28 coefficients plus an intercept; relative ridge has 28 coefficients and centers within each context. Both retain penalty 1 and the existing deployable features. Nine reserved source episodes supplied nine maximum calibration scores, not 144 independent candidate scores or 2,160 independent pair scores. The resulting radii are **45.7553375028** (pointwise) and **43.9385740998** (relative).

All coefficients, development standardizers and inverse-Gram matrices were frozen at `5cc929e733dbea9beb0d666dd0afe060158ad64d` before evaluation. The artifact SHA256 is `c99690e2739f8f3268c7085a6adf2f32702df322c8a9e45ab5623aeb8e569414`. See [the fitted coefficient table](FITTED_ALGORITHM.md), [artifact manifest](FITTED_ARTIFACT_FREEZE.json) and [implementation](IMPLEMENTATION.md). Independent augmented fixed-effects and explicit all-pair calculations agree with the relative fit; the fixed-effects maximum coefficient difference is 2.75×10⁻¹³.

Evaluation uses the two previously reserved source episodes: pair 17 is episode 3428, start 25; pair 18 is episode 4454, start 2. Each controller starts a fresh simulator and replans at its own visited states. Only the identical initial NGC search is reused, with input-hash and saved RNG checks. The complete optional L2 pair was funded after the eight principal episodes, under the [resource decision](L2_RESOURCE_GATE.json) committed at `e62cf19` before either L2 outcome. No case was replaced or added.

## Actual native performance

The evaluator uses the source joint pusher/block position error p and wrapped T-angle error a. The normalized margin is M=max(p/20,a/(π/9)); native success is exactly M<1. The proof is a standard order identity, documented in the [native-goal note](../../mathematics/DAC2_NATIVE_GOAL_AND_COVERAGE.md). Terminal M and the minimum over the actual trajectory are different endpoints. All ten episodes exhausted 200 steps, with no first hit.

| Controller | Native success | Pair 17 terminal / minimum M | Pair 18 terminal / minimum M |
|---|---:|---:|---:|
| NGC-best | 0/2 | 8.071 / 4.034 | 7.206 / 4.674 |
| Pointwise correction | 0/2 | 7.514 / 3.496 | 5.602 / 4.685 |
| Pointwise upper score | 0/2 | 7.277 / 3.783 | 5.695 / 4.685 |
| Relative-regret | 0/2 | 2.443 / 2.418 | 6.244 / 4.685 |
| L2-best reference | 0/2 | 7.325 / 3.773 | 5.388 / 4.804 |

Relative-regret is closest on pair 17; L2 is closest at the end of pair 18. Pointwise correction also finishes closer than relative-regret on pair 18. The relative trajectory's smaller terminal margin on both cases is worth preserving, but neither a success improvement nor superiority over the strongest comparator follows. On pair 18, substantial angular error remains even where positional error decreases. Position, angle, path length, workload proxy and exact per-episode compute are retained in [all measured outcomes](RESULTS.md) and the raw episode records. The workload proxy is secondary throughout.

![Actual native-margin trajectories](../../results/DAC2/10-native-trajectory-figure/native-margin-trajectories.png)

## Prediction, ranking and uncertainty

All 16 candidates were independently replayed at every visited planning query. The eight principal episodes generated 64 queries, comprising **55 distinct saved NGC pools** after exact deduplication: 29 on pair 17 and 26 on pair 18. Repeated initial and later pools are not counted again in the following tables. These are dependent within-episode diagnostics, not 55 experimental replications. L2's 16 separate query pools are retained but excluded from these NGC-pool aggregates.

| Diagnostic, mean across distinct pools | Pair 17 | Pair 18 |
|---|---:|---:|
| Raw / pointwise NGC-cost RMSE | 0.812 / 37.250 | 13.139 / 20.087 |
| Raw / relative pair-difference RMSE | 1.175 / 3.199 | 13.817 / 13.464 |
| Raw / relative mean-score sign accuracy | 0.592 / 0.623 | 0.685 / 0.634 |
| NGC / relative selected latent regret | 0.142 / 0.828 | 2.922 / 3.419 |
| NGC / relative normalized elite-mean regret | 0.188 / 0.150 | 0.099 / 0.126 |
| Pointwise simultaneous coverage | 29/29 | 24/26 |
| Relative all-pair coverage | 29/29 | 26/26 |
| Mean pair-band radius / realized pool cost span | 58.804 / 3.103 | 69.292 / 23.230 |

The pointwise fit is markedly worse than the uncorrected costs on both source episodes. Relative fitting has mixed predictive and ranking results, while the final relative-regret choice has larger average realized latent regret than NGC on each episode's common pools. The pointwise-upper alternative has lower average selected latent regret than relative-regret on both (0.176 versus 0.828; 1.231 versus 3.419). These are matched counterfactual choices on observed pools, not additional deployed trajectories or causal population estimates. The table's elite diagnostic is the normalized top-three mean-cost regret; its definition follows the established AD-WM diagnostic, with this study's smaller fixed shortlist.

Relative robust selection differs from simply minimizing its fitted relative mean on 22/29 and 18/26 pools. It chooses first-CEM-iteration candidates on 26/29 and 10/26 pools, respectively. The uncertainty term therefore materially changes the decision; the method did not silently reduce to nominal correction. However, that observation does not prove the changes are beneficial exploration. The observed physical-margin gains cannot be attributed to consistently improved latent ranking or selected latent regret.

Both initial pools are covered by both uncertainty constructions. On the 53 distinct later pools, pointwise coverage is 51/53 and relative coverage 53/53. The bands are broad compared with observed within-pool cost differences; relative-selected upper regret averages 64.148 and 75.024, versus actual selected regrets 0.828 and 3.419. Coverage therefore does not establish a sharp decision certificate. These empirical fractions also do not establish nominal 90% population or repeated-replanning coverage. The effective calibration sample is nine contexts, and source-order splitting, checkpoint overlap and feedback-induced context changes do not establish exchangeability.

## What the failure evidence does and does not identify

**Predictive calibration:** the fixed features and eight-context ridge fit do not transfer reliably to the observed evaluation queries. Development fitting reduces pair-difference RMSE on every development context, whereas evaluation improvements are mixed. This is evidence of inadequate predictive generalization of this fitted instance. It does not isolate small sample size, feature insufficiency, linear misspecification, regularization or distribution shift as the unique cause. No evaluation tuning or retraining was used to choose among those explanations.

**Readout alignment:** realized-NGC and native-terminal-margin oracle indices differ on 16/29 and 21/26 pools. Realized-NGC oracle terminal M averages 5.269 versus the native oracle's 4.821 on pair 17, and 5.617 versus 5.134 on pair 18. Thus exact realized latent costs do not automatically produce the best physical-margin decision within these candidate sets. The oracles are diagnostics, never deployed controllers; no full-episode oracle success is inferred.

**Candidate coverage and horizon:** none of the 55 distinct NGC shortlists contains a native-success trajectory within its 25-step replay, including later replans. Hence no selector could choose an immediate native hit from those particular pools. This is a limitation of observed finite-pool coverage, not a proof of physical unreachability, an impossible 200-step task, or a need to weaken the benchmark. An alternative earlier choice changes all later states, so retrospective pool coverage is not a counterfactual full-episode impossibility argument.

**Uncertainty and representation:** broad calibrated bands cover the relative errors but do not yield useful success improvements. No representation collision, sufficient-state impossibility or necessity for a new encoder is established. Residual latent prediction norms are recorded for every selection; cost calibration leaves the latent predictor itself unchanged. Linear sufficiency and performance-difference results cannot be transferred into nonlinear physical guarantees without their additional assumptions.

## Verification, provenance and resources

The [independent numerical audit](../../results/DAC2/09-independent-outcome-verification/verification.json) recomputes selector arithmetic separately, extracts the pinned source `PushT.eval_state`, checks 35,290 stored states, verifies all 80 actual executed prefixes against complete-contact replays, and checks the fitted artifact and frozen source hashes. All checks pass; the largest independent selection-score discrepancy is 1.42×10⁻¹³. This is an independent calculation inside this study, not independent laboratory replication.

The [targeted prior-art register](../../literature/DAC2_TARGETED_VERIFICATION.md) rechecks Conformal Regret Sets' Theorem 1 and conditional rank proof, AD-WM's planning-facing diagnostics, and the inherited uncertainty-aware/NGC comparisons. Centered ridge, max-score conformal calibration, best retention and minimax-regret selection are established ingredients. No novel theorem, architecture or algorithm is claimed. Exact scope and assumptions remain in [mathematical provenance](../../literature/MATHEMATICAL_PROVENANCE.md).

The study used **1,423.558320 / 1,800 scientific CPU seconds**, in ten successful recorded runs, with one worker and one numerical thread. The fit/calibration worker used 0.106 seconds including imports. Evaluating all four selection rules on a 16-candidate pool averaged approximately 0.395 ms in the small CPU profile. An NGC episode's standalone logical planner cost was approximately 124–142 CPU seconds; L2's was 103–112 seconds. Actual episode timings include evaluator replay/recording, so they are not deployment-only latency. The resource ledger separately accounts for shared initial searches, simulator diagnostics, model imports and every run. No GPU, paid service or world-model training was used; the storage reserve was maintained.

All prior scientific artifacts, including DAC1's failed gate, remain unchanged. The [evidence guide](../../results/DAC2/README.md), [resource ledger](../../results/DAC2/RESOURCE_LEDGER.md) and [final integrity record](../../results/DAC2/FINAL_INTEGRITY.json) locate every outcome and preservation check. Source-rendering differences, CPU dependency versions, source-mirror verification limits and graph reconstruction distinctions from DAC1 still apply. The two source episodes are not certified checkpoint-training holdouts. No confidence interval, broad benchmark superiority or external replication is claimed.

## Scientific decision

The original hypothesis has now received the requested fitted, actual-controller test. Its primary success benefit is **not demonstrated**, and a stronger claim that this implementation consistently improves relative latent decisions is contradicted by the two common-pool selected-regret comparisons. Preserve the pair-17 physical-margin improvement as a descriptive positive signal, alongside the negative success and latent-regret evidence.

**Do not advance this unchanged prototype to a larger efficacy campaign or a paper-contribution claim.** If the research program continues after review, the specific unresolved requirement is evidence that a proposed correction generalizes across new source episodes and preserves a useful relationship to native physical decisions under the existing information interface. Current results do not distinguish whether that should be addressed through data, features, uncertainty geometry or readout. Choosing and implementing such a revision needs a new scientific decision; no new architecture, target, experiment, benchmark search or foundational branch starts in DAC2. Stop after authorized private-main delivery for scientific review.

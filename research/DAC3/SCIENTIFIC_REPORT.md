# DAC3 — native-goal-aligned decision calibration

**Decision: conclude the current DAC formulation. Native-goal supervision did not produce a useful improvement in the completed matched evaluation, and DAC4 is not recommended on this evidence.** All four controllers ran both new PushT offset-100 episodes to the original 200-action limit. Every method achieved **0/2 native successes**. Both relative variants finished farther from the goal than NGC-best on both episodes. On the common saved candidate pools, every learned selector had higher mean physical candidate regret than NGC-best on each source episode.

The uncertainty term modestly improved some decisions relative to nominal relative regression, but did not rescue the method. Pointwise prediction finished slightly closer than NGC on one episode and much farther away on the other. Preserve these qualifications alongside the negative primary result. This is a bounded result for one frozen feature map, linear fitting rule and shortlist-selection formulation; it does not disprove task-aware learning or the broader control-oriented world-model program.

## Frozen experiment and actual fitting

Accepted DAC2 is `a1746cbb6b91c6e025e66dcd39b0924433edb925`. The [contract](EXPERIMENTAL_CONTRACT.md) was committed at `4b4bb9e9baf2ab1badcb96eaf34c6c44461953fc`. The [fitted artifact and source freeze](FITTED_ARTIFACT_FREEZE.json) was committed at `9469a96a9fe4102a2c87acf01b2f23ec62a937e0` before new future outcomes. Neither was altered after evaluation.

The new target is native terminal margin M=max(p/20,a/(π/9)), where p is the source joint pusher/block position error and a is wrapped T-angle error. M<1 is exactly native success. Physical simulator states supply historical offline labels, but never deployed features or action choices. This explicitly changes DAC2's supervision from encoded-outcome residuals to physical-cost labels. Terminal M is not an optimal long-horizon value function.

All old pairs 0–18 became historical development evidence. Ten source episodes supply 79 distinct fit pools and 1,264 labels; nine other source episodes supply nine calibration pools. Both regressions use the same 28 deployable features and ridge penalty 1, with equal total weight per fit episode. Relative regression centers within each pool. Leave-one-episode-out validation recomputes standardization and fits without the held source episode; it does not tune the method. The final pointwise and relative calibration multipliers are 11.14308378291619 and 4.844658514076911. [Coefficients](FITTED_ALGORITHM.md), [development findings](DEVELOPMENT.md) and [full method boundaries](METHOD_AND_VALIDATION.md) retain the details.

The frozen official LeWM encoder/predictor, full reconstructed NGC graph, effective-action interface, best retention including the returned mean, source history and original PushT task remain unchanged. CEM uses 300 samples × 30 iterations, 30 elites and seed 42; each solve scores 9,001 sequences and supplies the same 16-plan shortlist. Plans span 25 primitive actions, with own-state replanning and the native 200-action limit. Later queries use three real history frames and two executed action blocks. No world-model retraining, additional architecture, favorable oracle gate, fifth controller or extra case was introduced.

New local test pair 19 is source episode 4932/start 36; pair 20 is episode 4961/start 48. They were the first two unused source-order cases under the frozen rule. They are graph-excluded but **not certified checkpoint-training holdouts**. Only identical initial searches are shared, with input-hash and RNG restoration checks. Every controller otherwise executes and replans independently. Every selected index is recorded before evaluator replay.

## Actual physical outcomes

All eight episodes executed 200 actions; none had a native first hit. Lower M is better.

| Controller | Native successes | Pair 19 terminal / minimum M | Pair 20 terminal / minimum M |
|---|---:|---:|---:|
| NGC-best | 0/2 | 6.697 / 6.193 | 12.077 / 8.703 |
| Pointwise-native | 0/2 | 10.864 / 7.742 | 11.144 / 8.776 |
| Relative-native | 0/2 | 8.403 / 6.255 | 27.094 / 8.776 |
| Relative-regret-native | 0/2 | 8.773 / 6.255 | 24.143 / 8.776 |

The relative-regret uncertainty term improves the terminal margin over nominal relative regression on pair 20, but worsens it on pair 19. Neither relative arm improves NGC's terminal or minimum margin on either case. Pointwise prediction's small terminal improvement on pair 20 does not extend to its minimum trajectory margin or native success. Separate position/angle errors, exact trajectories, path lengths and CPU are in [all measured outcomes](RESULTS.md) and the raw episode records.

![Actual native-margin trajectories](../../results/DAC3/09-native-trajectory-figure/native-margin-trajectories.png)

## Matched decisions, ranking and uncertainty

All 16 candidate plans were physically replayed at each of 64 visited queries. Exact deduplication gives 55 distinct pools: 28 for pair 19 and 27 for pair 20. Each selector is evaluated on the same saved pools within a source episode. These are dependent diagnostics of the union of visited contexts, not 55 experimental replications or additional deployed episodes.

Physical candidate regret is terminal M minus the minimum terminal M in that exact pool. Elite regret compares the selected top-three mean with the true best-three mean, divided by the pool's M range.

| Method | Pair 19 mean physical regret | Pair 20 mean physical regret | Pair 19 mean-score sign accuracy | Pair 20 mean-score sign accuracy |
|---|---:|---:|---:|---:|
| NGC-best | 0.623 | 0.798 | 0.602 | 0.715 |
| Pointwise-native | 1.087 | 1.396 | 0.496 | 0.605 |
| Relative-native | 1.011 | 4.573 | 0.458 | 0.348 |
| Relative-regret-native | 0.828 | 3.885 | 0.458 | 0.348 |

Relative and relative-regret share the same mean predictor. Their final decision-score sign accuracies differ slightly: robust selection gives 0.460 and 0.367. Its normalized elite-mean regrets are 0.338 and 0.537, versus NGC's 0.207 and 0.138. The uncertainty term changes the nominal-relative choice on 8/28 and 8/27 pools and reduces average selected physical regret relative to that weak comparator on both. It still performs worse than NGC on the matched physical-regret, sign and elite-mean diagnostics. These descriptive comparisons do not establish a beneficial exploration mechanism.

Selected latent prediction norms are smaller for relative-regret than for NGC on these pools (3.622 versus 6.338; 3.037 versus 5.957), despite worse physical decisions. This is another descriptive separation between prediction accuracy and decision quality, not proof that representation loss caused the failures.

| Coverage/sharpness diagnostic | Pair 19 | Pair 20 |
|---|---:|---:|
| Simultaneous pointwise coverage | 28/28 | 26/27 |
| Simultaneous pair-difference coverage | 26/28 | 18/27 |
| Mean relative band radius / observed native-cost span | 6.716 / 2.588 | 6.289 / 5.636 |
| Relative-regret upper bound / actual selected regret, means | 6.785 / 0.828 | 6.174 / 3.885 |
| Relative-regret bound covers selected regret | 28/28 | 22/27 |
| Relative-regret bound smaller than observed pool range | 1/28 | 6/27 |

The pair bands fail on one of the two initial pools and cover 43/53 distinct later pools. Point bands cover both initial pools and 52/53 later pools. All-query point coverage holds on seven of eight actual trajectories; all-query pair coverage holds on only one. These are separate descriptive events, not a nominal 90% closed-loop guarantee. In particular, five pair-20 pools violate the selected relative-regret upper estimate itself. Broad average bands and occasional undercoverage can coexist.

The calibration groups contain historical initial pools, whereas the evaluation includes feedback states under different selectors. The regret-aware policy also depends on the calibrated radius, so its later query distribution depends on calibration data. Grouping and adaptive-CEM pool aggregation do not establish exchangeability or a calibration-independent full scoring map. The [mathematical note](../../mathematics/DAC3_NATIVE_DECISIONS.md) states the exact conditional finite-pool bound and the missing statistical premises.

## Development evidence and the old early-sample question

Episode-equal leave-one-source-out mean selected physical regret is 0.455 for NGC, 0.335 for pointwise and 0.560 for relative prediction. Mean sign accuracy is 0.713, 0.739 and 0.728, respectively. Thus even grouped development evidence did not show a consistent relative advantage. It was preserved rather than used to stop, tune or replace the required new evaluation.

The saved DAC2 attribution separates nominal-relative, radius-only and fixed-first-early-CEM choices. On old pair 17, the DAC2 robust selector chooses early samples 26/29 times, agrees with radius-only 18/29 times and with the fixed first early sample 0/29 times. On old pair 18, these counts are 10/26, 5/26 and 4/26. The uncertainty term influences selection, but the policy is not simply identical to a fixed early-sample rule. These are development counterfactuals, not independently executed alternative baselines. They do not establish useful exploration.

The raw development NGC `pair_rmse` field compares different units and is excluded from native prediction-quality claims. Undefined constant-pool Spearman values and their warnings are preserved; aggregate correlation summaries omit unavailable values. Neither issue affects fitted coefficients or evaluation choices. See [the development assessment](DEVELOPMENT.md).

## Residual attribution and limits

**Prediction and selection:** the fixed native-cost regressions fail to generalize usefully to these new queries. Their worse ranking and matched physical regret directly contradict efficacy for this fitted instance. The evidence does not uniquely separate inadequate data, linear misspecification, fixed-feature limitations, regularization or distribution shift. No post-outcome tuning is used to choose among them.

**Readout alignment:** realized-NGC and terminal-M oracle indices differ on 28/28 and 23/27 pools. Mean terminal M under the realized-NGC oracle is 8.263 versus 7.516 for the native oracle on pair 19, and 11.051 versus 10.589 on pair 20. Index differences can include ties; the mean physical gaps show that exact latent-cost ranking is not sufficient for best native-margin selection on these saved sets. The supervised correction fails to exploit that headroom reliably. Oracles never choose deployed actions.

**Candidate coverage and horizon:** none of the 55 distinct shortlists contains a native hit during its 25-step replay. No selector could choose an immediate hit from those particular pools. This does not prove the 200-step task impossible, characterize all feasible action sequences, or justify another horizon/search modification. Earlier choices change later states. Even perfect terminal-M ordering would not automatically be an optimal long-horizon control law.

**Representation and uncertainty:** no representation collision, impossibility result or necessity for a new encoder is established. The uncertainty construction has both broad estimates and actual failures; it is not a validated certificate. Existing linear sufficiency and regret mathematics clarifies what is missing but does not certify these nonlinear contact dynamics.

The same CEM proposer and shortlist were deliberately preserved. The result concerns selection within those candidates, not learned-cost search over all possible actions. Comparisons with DAC2 are not target-only causal ablations, because data, weighting and evaluation episodes also changed. Two source episodes and one planner seed support a bounded descriptive conclusion, not a universal rejection or a population-level superiority statement.

## Prior art, correctness and resources

The [targeted register](../../literature/DAC3_TARGETED_VERIFICATION.md) checks task-cost representation learning, VAML, AD-WM, trajectory reachability metrics and conformal regret at the stated method/theorem locations. TRM's fixed-world-model, task-state-supervised PushT scoring is particularly close method-level art; its checkpoint, horizon, cost and search differ, so its results are not pooled here. VAML and cost-driven LQG guarantees require substantive model, sampling and system assumptions absent from this frozen nonlinear experiment. Conformal regret's fixed-map/exchangeability premise does not follow from source grouping.

Weighted fixed-effects/pairwise equivalence, direct physical-cost regression, max-score calibration and finite-set minimax-regret selection are established mathematics. Independent calculations verify their implementation; they do not establish originality. No new theorem, architecture or paper contribution is promoted. [Mathematical provenance](../../literature/MATHEMATICAL_PROVENANCE.md) classifies the exact statements and their significance.

The [outcome audit](../../results/DAC3/08-independent-outcome-verification/verification.json) independently recomputes selection arithmetic, extracts the pinned source `PushT.eval_state`, checks 28,232 stored states and all 64 actual executed prefixes, and verifies frozen source/artifact hashes. All checks pass; the largest selector-score difference is 1.07×10⁻¹⁴. Weighted augmented least squares, fixed-effects elimination and explicit all-pair references separately agree with the fits. These are local independent calculations, not external experimental replication.

Nine successful scientific runs used **1,069.360536 / 1,800 CPU seconds**, one scientific worker and one numerical thread. The historical-data fitting/validation worker used 0.524 seconds including imports. All four selectors together averaged 0.434 ms per 16-plan pool in the bounded profile. A standalone logical episode's planner cost is approximately 135–139 CPU seconds. Actual episode clocks also include diagnostic replay and recording, so they are not deployment-only latency. All extra scoring, diagnostics, imports and source access are charged in the [resource ledger](../../results/DAC3/RESOURCE_LEDGER.md).

The 5 GiB reserve was maintained; no GPU, paid resource or world-model retraining was used. Source rendering/dependency differences, selective mirror-attestation limits, graph-reconstruction distinctions and unresolved checkpoint overlap remain explicit in the unchanged source audit. All earlier scientific files, failed gates and historical repositories remain preserved; [final integrity](../../results/DAC3/FINAL_INTEGRITY.json) records the checks.

## Scientific stopping decision

The authorized native-goal revision has received actual fitting, grouped development validation and a complete matched new-case evaluation. It does not demonstrate meaningful improvement over the strong existing baseline. **Close the current DAC formulation; do not scale it, retune its radius/features, introduce another architecture, or launch DAC4 from unused resources.**

Retain the verified planner, simulator replay, native-goal diagnostics, grouping and conditional regret analysis as reusable infrastructure. The broader world-model research program remains open, but this study does not isolate a specific independently supported mechanism sufficient to justify another variant. A future direction requires a separate scientific decision, not another automatic calibration tweak. Deliver the complete private-main evidence and stop for scientific review.

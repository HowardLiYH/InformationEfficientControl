# DAC3 method and validation boundaries

DAC3 makes one authorized revision: learn the native terminal goal margin instead of correcting NGC-cost residuals. The comparison asks whether this target produces better physical decisions with the same frozen information interface. It is an application of established regression and robust selection, not a claimed new algorithm.

## Supervision and deployed inputs

For the native T task, let p denote the joint pusher/block position error and a the wrapped angular error. The target is M=max(p/20,a/(π/9)). Source success is exactly M<1. Training labels use offline simulator states; deployed features use current/goal images, executed action history, frozen-model predictions, NGC scores and action summaries only. This is stronger physical supervision than DAC2's encoded-outcome residual labels and is stated explicitly rather than treated as equivalent information.

The 28 features, world model, full reconstructed NGC graph and proposer remain unchanged. Pointwise regression predicts M with an intercept. Relative regression predicts within-pool differences by centering features and labels before fitting. Both use ridge penalty 1, the same labels and the same development-only standardization. Relative-regret uses exactly the relative comparator's coefficients and adds the frozen pairwise uncertainty radius. Thus the nominal-relative versus relative-regret comparison isolates selection with that radius within DAC3.

The uncertainty scales are inverse-Gram feature distances, not probabilistic posterior variances. Their calibration scores are maxima over an episode's available candidates and pools. The final pointwise and relative multipliers are 11.14308378291619 and 4.844658514076911. No coefficient, radius, feature, target or controller rule changes after evaluation.

## Source-episode grouping

All previously inspected source pairs 0–18 are historical development evidence. Pairs 0–7 and 17–18 supply the ten fit groups; pairs 8–16 supply nine separate calibration groups. The collector includes every eligible old initial pool and later DAC2 pool from NGC-based and L2-based controllers, deduplicating identical inputs/plans/features without outcome filtering. It finds 88 distinct pools: 79 fit pools with 1,264 labels, and nine calibration pools.

Each candidate in a source episode with C saved pools receives weight 1/C, so each of the ten fit episodes has the same total weight 16. Leave-one-source-episode-out validation recomputes normalization and both fits without the held group. It is descriptive validation, not a hyperparameter sweep or a gate. The two old evaluation episodes are not counted as fresh tests. See [development findings](DEVELOPMENT.md).

New local evaluation is fixed to source-order pair 19 (episode 4932, start 36) and pair 20 (episode 4961, start 48). The contract was committed at `4b4bb9e9baf2ab1badcb96eaf34c6c44461953fc`; coefficients, source hashes and input provenance were committed at `9469a96a9fe4102a2c87acf01b2f23ec62a937e0` before new future outcomes. Both source episodes are excluded from the existing graph. Neither is certified excluded from checkpoint training. Mirror train/eval labels do not resolve original checkpoint overlap.

## Matched physical evaluation

All four controllers use offset 100, the original 200-action limit, 25-action planning/execution blocks, CEM 300 samples by 30 iterations with 30 elites and seed 42, effective-action consistency and best retention including the final mean. The proposer retains the same 16 distinct effective plans. The published history convention uses three real frames and two executed action blocks after the initial query. Each controller then replans at its own visited state.

Only an identical initial search is reused, under exact input-hash and RNG-state checks. Each solve represents 9,001 logical scoring sequences. A selected index is recorded before any future simulator replay. All 16 plans are subsequently replayed from the full contact history for evaluator diagnostics; the actually executed selected prefix is checked against that replay. Future physical outcomes never choose the deployed action.

The four arms are NGC-best, pointwise-native, relative-native and relative-regret-native. Counterfactual choices by these selectors on a common saved pool are useful matched diagnostics, but are not additional controller episodes. A different earlier action changes future states. Candidate queries, action pairs and replans are not independent experimental replications.

## What can be inferred

The finite-pool regret inequality is valid conditionally on simultaneous true cost-difference bounds. It now bounds terminal native-M regret directly. It does not bound regret relative to an optimal long-horizon policy, establish reachability, or guarantee native first-hit success. Terminal M is distinct from minimum trajectory M and from an optimal value function.

Nine exchangeable calibration episode objects would support the usual nominal 90% rank argument for a fresh exchangeable object, given an independently fitted full scoring map. The historical calibration groups provide only initial pools; evaluation includes feedback-dependent states under new selectors. In particular, the regret-aware rollout policy uses the calibrated radius, so its later visited states also depend on calibration data. Whole-source grouping does not remove this dependence. That premise is unverified here. Empirical initial, later, selected-row and whole-episode coverage must therefore be reported separately from a formal guarantee. High coverage with broad bounds is not evidence of useful uncertainty-aware decisions.

Within-DAC3 comparisons match physical supervision and candidate access. Comparisons with DAC2 are not target-only causal ablations: development data, episode weighting and evaluation cases also changed. Negative results cannot uniquely identify sample insufficiency, feature misspecification, representation loss or a myopic target as the cause. The frozen linear head does not test a new encoder or prove nonlinear representation sufficiency.

The source rendering discrepancy, CPU-library differences, selectively accessed mirror's attestation limits and source-recipe graph reconstruction distinction remain as documented in the unchanged [DAC1 protocol audit](../DAC1/SOURCE_AND_PROTOCOL_AUDIT.md). No complete official benchmark reproduction, independent laboratory replication or population-level efficacy claim follows from two source episodes.

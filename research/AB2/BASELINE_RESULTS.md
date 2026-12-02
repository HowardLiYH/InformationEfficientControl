# AB2 matched baseline results

**Action-consistent scoring improves the prospective cases, but neither correction uniformly resolves the development fixture.** No representation learner, original planner or theorem is established. The strongest directly isolated residual is that returning the fitted CEM mean can discard an already scored, physically successful sequence.

The fixed [contract](MATCHED_BASELINE_CONTRACT.md) was committed at `336c3076fb52428f968373844aa6d5de7d05c5fa`; the development fit and evidence were committed at `ef65f2f5a8b068373836648fdeaead8aff454bf0` before any prospective cell. Accepted AB1 remains `e158036fad35a61f6b5258cf4f8e2e041935075b`. All results use the same frozen official LeWM checkpoint, TwoRoom simulator, observation interface, 300/30/30 budget, 25-step planning horizon and 50-step episode limit. All five source slices pass the predeclared fidelity gate. The first B0 solve reproduces AB1's9,000 actions and costs exactly.

## Full-episode and initial-horizon outcomes

An episode stops at its first physical success (<16px), or after 50 steps. “Initial horizon” instead replays the initial returned sequence for all 25 steps and asks whether any step succeeded. The second replan, when needed, uses a new real image. These endpoints must not be interchanged.

| Scope | B0 original | B1 effective-action scoring | B2 PETS bounded sampling |
|---|---:|---:|---:|
| Development pair 0, full episode |1/2|0/2|0/2|
| Prospective pairs 1–4, full episode |7/8|8/8|6/8|
| All five pairs, full episode (descriptive only) |8/10|8/10|6/10|
| Prospective pairs 1–4, initial horizon |3/8|8/8|4/8|
| All five pairs, initial horizon |3/10|8/10|4/10|
| Number of actual CEM solves |17|12|16|

The unchanged planner reaches the original AB1 goal at step 31 under seed 42, after replanning. AB1's initial25-step failure is preserved, but is **not** a full-episode failure. Seed 43 fails the full episode. B1's improvement on the four new pairs coexists with both development failures; 8/8 is not a population guarantee or a checkpoint-training holdout result. The five pairs and two seeds are dependent within pair. No significance or universal superiority claim is made.

Each entry below is `success/failure; steps; final error in px`:

| Pair / seed | B0 | B1 | B2 |
|---|---|---|---|
|0 /42 (development)|S; 31; 14.90|F; 50; 43.79|F; 50; 59.12|
|0 /43 (development)|F; 50; 59.74|F; 50; 43.57|F; 50; 43.16|
|1 /42|S; 45; 15.65|S; 21; 14.35|S; 17; 15.04|
|1 /43|S; 25; 13.88|S; 21; 15.09|S; 16; 15.92|
|2 /42|F; 50; 50.35|S; 21; 12.51|S; 41; 15.60|
|2 /43|S; 27; 13.97|S; 20; 14.03|S; 25; 15.28|
|3 /42|S; 25; 15.86|S; 22; 12.17|F; 50; 52.28|
|3 /43|S; 25; 10.81|S; 21; 13.68|F; 50; 52.10|
|4 /42|S; 49; 12.55|S; 22; 11.09|S; 22; 5.07|
|4 /43|S; 49; 11.95|S; 20; 15.74|S; 44; 13.49|

![Matched results](../../results/AB2/15-matched-evidence-analysis/matched-results.png)

## Action and prediction measurements

Across all sampled coordinates, B0 proposes 23.16% outside the physical bounds after inverse normalization; B1 proposes 24.72%. B1 is permitted to sample outside the bounds: it supplies their **effective applied** values to the model. B2's sampled and returned actions have zero strict saturation in these runs. Magnitudes, tolerance-aware counts and actual executed-prefix counts are in [episodes.csv](../../results/AB2/15-matched-evidence-analysis/episodes.csv), with all sample-wise counts/actions/costs retained per iteration. Different solve counts arise from stopping at success; pooled coordinate rates describe actual computation, not independent replications.

Across the ten B0 initial returned plans, querying the **same actions** with the effective input reduces mean latent error 16.1046→4.0018. This is the matched interface diagnostic. The corresponding errors for each method's own initial returned plans are 16.1046 (B0), 3.9997 (B1), 5.6217 (B2), but these compare different selected sequences and cannot alone identify causality. Smaller prediction error does not guarantee a physically successful choice.

All 910,809 finite recorded source actions lie within[-1, 1]. Reconstructed original-training versus evaluation normalization differs by at most 8.34465e-7 on those actions. That numerical convention difference is distinct from large command saturation. No normalization statistics were changed to favor a baseline. See [interface audit](ACTION_INTERFACE_AUDIT.md).

## Common-pool ranking, regret and bounds

Each initial-state common pool has 11 sequences: eight prospectively fixed commands and all three returned plans. It is shared across methods at the same state/goal. Raw and effective predictions, actual latents, physical states and full 25-step success flags are saved. Every solve also has its fixed first-three-candidates-plus-returned physical subset. Returned predicted residual against all 9,000 sampled costs is reported separately. Full sampled-pool **physical** regret is unmeasured; no simulator evaluation of all 405,000 sequences occurred.

The calibrated [analysis.json](../../results/AB2/15-matched-evidence-analysis/analysis.json) contains all Spearman correlations, strict pairwise concordance/ties, finite-subset regrets and separate common-pool comparisons. For example, development pair 0/seed 42 has predicted-versus-realized rank correlation-0.0455 with raw inputs and 0.9273 with effective inputs; realized-latent versus physical correlation remains0.3364. This isolates an improved prediction ordering without establishing a calibrated physical readout. A different case, prospective pair 1/seed 42, has effective prediction/actual rank correlation 0.4545, so improvement is not uniform across every pool.

Calibration was fitted **only** on 22 development common-pool records, then frozen before prospective execution:

\[
\widetilde C=0.0006228207674346506\,C+0.0421512512262108,
\qquad J=\mathrm{terminal\ distance}/224.
\]

This positive affine map changes units, not rankings. Raw-unit bounds are vacuous. After calibration, only 3/30 method/common-pool envelopes fall below the trivial observed pool range: B1 pair 2/42 (bound 0.31942, range 0.35410), B1 pair 4/42 (0.21033 versus 0.27092), and B2 pair 4/42 (0.21241 versus 0.27092). The other 27 remain vacuous under the prespecified criterion. Even the three smaller envelopes are retrospective finite-set statements: their maximum calibration/prediction errors are measured on that pool. They are not generalization, safety, success, or globally optimal-control certificates. No evaluation data were used to refit the calibration.

## Residual diagnostic and verification

The [post-hoc amendment](RESIDUAL_DIAGNOSTIC_AMENDMENT.md) replays each solve's already saved minimum-scored candidate and returned mean, without new search. It exposes physically consequential lost candidates, but also cases where a better predicted score is physically worse. This is detailed in [residual analysis](RESIDUAL_FAILURE_ANALYSIS.md); it does not replace the episode results above or constitute a fourth controller.

All 17 scientific runs completed successfully. 45 solves produced 405,000 stored action/cost records; these are search queries, not replications. Frozen source arithmetic, PETS recurrence, full trajectory prefixes, common/own returned replays, cost reconstruction and all 29 original-CEM returned-mean reconstructions pass. Maximum float64 reconstruction discrepancy for common-pool latent scores is 4.81790e-5. Model and simulator imports, extraction, plotting and final numerical checks are included in **557.160866 /1,800 scientific CPU seconds**. One worker/thread; no GPU, learner training or paid compute. Maximum observed scientific RSS 782,630,912 bytes; all recorded free-space checkpoints exceed 5GiB. The [resource ledger](../../results/AB2/RESOURCE_LEDGER.md) gives every reservation and charge.

NGC and iCEM remain important established comparators, not executed additions. The lack of a verified NGC node/checkpoint artifact limits what these results establish against the strongest existing latent readout. No conclusion about learned representation insufficiency follows.

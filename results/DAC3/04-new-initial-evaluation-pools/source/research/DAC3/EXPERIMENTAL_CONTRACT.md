# DAC3 prospective experimental contract

Accepted DAC2: `a1746cbb6b91c6e025e66dcd39b0924433edb925`. This is one authorized revision of the supervised target. No favorable oracle gate precedes fitting. Preserve all DAC1/DAC2 files and negative findings.

## Fixed platform and information

Keep the official frozen LeWM encoder/predictor, full reconstructed NGC graph, original PushT dynamics and native strict success rule, action consistency, all-iteration best retention including the final mean, and published executed-history convention. Offset100, horizon5×5 actions, execute25 then replan, original200-action episode limit, CEM300 samples×30 iterations/30 elites, variance1 and seed42 are unchanged. Preserve the16 distinct effective-action shortlist (eight global best, mean if distinct, iteration0 fill). The NGC proposer is unchanged for all four controllers.

Retain DAC1's exact28 deployable features: predicted NGC and squared L2 scores, predicted displacement from current latent, action summary statistics/saturation, and16 fixed latent projections. No state, native metric, oracle outcome or future image enters deployment features. The new supervision is explicitly different: true terminal native margin M=max(p/20,a/(π/9)), obtained from offline physical replay state, replaces DAC2's realized-NGC residual target. No log transform, threshold modification, target clipping or physical-feature access is introduced. Predictions can be negative; do not clip scores or alter their ranking after observing results.

## Existing episodes and grouped learning

All19 previously inspected episodes are historical development evidence, never independent test data. Retain whole-source grouping. Fit groups are old pairs0–7 and17–18 (10 episodes); calibration groups are old pairs8–16 (9 episodes). Calibration labels are reused historical evidence, not claimed newly untouched data. The allocation follows existing splits plus the explicit reassignment of old evaluation to development; no native-performance filter.

Use all available candidate replay pools from these groups, including later NGC and L2-controller contexts from DAC2. They provide off-policy supervised examples to every learned comparator equally. Deduplicate identical input/plan/feature pools within each source episode without using outcome quality. Do not treat replay candidates, pair differences or replans as independent episodes.

Give each source episode equal total regression weight. If episode e has C_e distinct pools of K=16 candidates, each candidate receives weight1/C_e; thus each episode has total weight16. Compute feature means/variances with those weights. Pointwise regression minimizes weighted squared error to terminal M with an unpenalized intercept and coefficient ridge penalty1. Relative regression centers features and M within each pool, uses the same weights and penalty1, and predicts within-pool differences. No NGC-cost residual is added back. This fixed weighting prevents episodes with many saved replans dominating the ten episode groups.

Perform leave-one-source-episode-out validation on the10 fit groups, recomputing normalizers and coefficients without the held episode. Report per-episode error, physical candidate regret and ranking for both regressions. The validation is descriptive, not a tuning sweep; no hyperparameter, feature, target or method selection follows from it in DAC3. Final coefficients use all10 fit groups.

Use inverse weighted-Gram matrices from fitting only. Point scale is sqrt(1+xᵀV_p⁻¹x); pair scale is sqrt(1+(x_i−x_j)ᵀV_r⁻¹(x_i−x_j)) for i≠j, zero for i=j. For each calibration episode take the maximum normalized absolute error over all its available pools/candidates, or all ordered differences. The maximum of9 episode scores defines each nominal90% radius. Keep separate point and pair context coverage and selected-row coverage. No evaluation tuning, radius shrinkage or alternative calibration construction.

The conditional conformal argument requires exchangeability of whole episode-level objects under a fixed data-generation/score map. The9 historical calibration episodes have initial pools, whereas evaluation controllers visit feedback-dependent later states. This does not establish the premise for closed-loop episodes or new policies. Report empirical coverage and sharpness, never a certified90% closed-loop guarantee.

## New evaluation and resource allocation

Select the first two source-order offset100/seed0 pairs not among old0–18: **pair19, episode4932/start36; pair20, episode4961/start48**. Identities are in SPLIT.json, frozen before source-input retrieval and local future outcomes. They are excluded by the existing source graph recipe. They are new local evaluation episodes, not certified checkpoint-training holdouts. Previously audited published project-checkpoint aggregate records do not select or stratify these cases.

Commit this contract before new local outcomes and commit all fitted coefficients, standardizers and radii before evaluating either episode. Compare NGC-best, pointwise-native, relative-native, and relative-regret-native. The last chooses argmin_i max_j(s_i−s_j+q_r scale_ij), with self term0; relative-native chooses argmin_i s_i. All learned comparators share features, physical supervision, frozen fit groups and equal candidate budgets. No optional fifth arm or additional episode in DAC3.

Run both complete four-method cells, each controller at its own visited states. Identical initial searches may be shared under exact input hash and RNG restoration; charge once actually and report9,001 logical scores per solve. Subsequent searches are real independent closed-loop replans. Write each selected index before future candidate replays; check actual executed prefixes against complete-contact replays.

At every visited replan0–7, diagnose all16 candidate25-step physical replays. Retain native success/first hit, terminal and minimum trajectory M, separate position/angle, raw latent prediction error, terminal-M candidate regret, sign/Spearman ranking, top3 elite regret, empirical uncertainty coverage, bound sharpness, candidate source iteration and CPU. Full episodes stop at native first hit or200 actions. Candidate replays continue25 steps, so terminal target and any-hit outcomes remain distinct. Oracles are evaluator-only. Queries are not independent replications.

Assess saved DAC2 relative-regret choices against nominal-relative, uncertainty-radius-only and fixed first-CEM-iteration choices using existing records only. This is development attribution, not a new deployed baseline or test result. High coverage alone is not useful uncertainty evidence.

Fresh maximum1,800 scientific CPU seconds, one worker/numerical thread and5GiB free reserve. Reserve up to80s source-only selective access,40s data assembly/grouped fitting,45s initial evaluation queries,750s per complete cell and80s closing checks; actual total and every failed attempt count. No world-model training, GPU, paid resource or broad search. Only lightweight28-feature regression is fitted. If access or execution fails, retain the failure and exact limitation; no favorable replacement case or benchmark weakening.

## Interpretation and stopping

Terminal M is native-goal-aligned but is not an optimal long-horizon value function. Relative-cost bounds now concern terminal physical-margin regret on a fixed shortlist, not full-episode regret or success. Established direct-cost prediction, centered ridge, split max-score calibration and robust regret optimization are not novel. Complete targeted provenance before promoting any contribution.

Native full-episode success is primary. A method that does not improve it may still show a descriptive margin/ranking signal, but that is not efficacy validation. A consistent meaningful improvement can motivate an independently authorized DAC4; no DAC4 executes here. Otherwise conclude the current DAC formulation unless a specific independently supported mechanism justifies a proposal. Commit/push private main and stop for scientific review.

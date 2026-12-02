# AB1 scientific report — actual planning queries

**A real decision mismatch was observed in one prospectively selected TwoRoom development pair. The strongest immediate lead is action-interface consistency, not demonstrated representation loss or NGC discontinuity.** The published frozen LeWM planner returned a sequence that missed the goal while a fixed comparison candidate succeeded. Source-defined action saturation explains a large part of the returned sequence's apparent prediction error in a controlled diagnostic of that same sequence. It does not establish a general failure rate or a validated remedy.

## Executed experiment

Used the official frozen LeWM TwoRoom checkpoint and the original CEM 300/30/30 settings, horizon 5 × action block 5. Pair seed 0/offset 25/pair 0/source episode 26/start 50 and planner seed 42 were selected before inference, independently of outcomes. Saved all 9,000 sampled action sequences, predicted terminal latents and scores. Replayed only candidates 0–3 of iteration 0 and the returned final mean. The final mean is not necessarily one of the 9,000 sampled candidates. This is one initial planning solve and a finite diagnostic subset, not the complete 50-step closed-loop evaluation or a benchmark success-rate estimate.

[Execution readiness and input fidelity](EXECUTION_READINESS.md) · [prospective contract](DIAGNOSTIC_CONTRACT.md) · [raw pilot](../../results/AB1/08-actual-planning-query-pilot/diagnostics.json) · [independent arithmetic audit](../../results/AB1/09-evidence-and-source-arithmetic-audit/audit.json).

| Sequence | Predicted latent score | Realized latent score | Terminal physical error (px) | Success at any step | Saturated action entries /50 |
|---|---:|---:|---:|---|---:|
| Iteration 0 candidate 0 |399.777|389.310|65.225|No|0|
| Iteration 0 candidate 1 |444.813|419.970|60.120|No|12|
| Iteration 0 candidate 2 |337.747|376.884|10.133|Yes, first at step 24|9|
| Iteration 0 candidate 3 |500.008|432.836|77.973|No|16|
| Returned mean |10.377|476.115|18.025|No|7|

Success requires physical distance **strictly below 16 px**. Candidate 2 also succeeds at the terminal step. The returned mean never succeeds within the 25-step candidate horizon. No statement is made about a second replan or the full 50-step published budget.

![AB1 actual-query diagnostics](../../results/AB1/11-review-figure-layout/planning_diagnostics.png)

## What the interface diagnostic establishes

The source CEM draws unbounded normalized action candidates. The policy applies inverse standardization; the source TwoRoom simulator clips each raw action coordinate to [-1,1]. The predictor originally sees the pre-saturation commands. That map is part of the existing implementation, not a new disturbance introduced here.

Holding the same candidate sequence and realized simulator trajectory fixed, re-evaluate the frozen predictor with the effective clipped actions, converted back to model coordinates. This is a diagnostic query; it does not change the executed planner or optimize a new sequence. For the returned mean:

- Original predicted/realized squared latent costs: 10.3768 / 476.1147.
- Effective-action predicted cost: 467.1904.
- Terminal latent error: 21.4238 becomes 2.6730, an 87.52% reduction in this norm for this sequence.

The input intervention directly demonstrates sensitivity of this frozen prediction to the action-coordinate/execution mismatch. It does **not** identify a population causal effect on control, or prove that saturation-aware planning solves the task. Indeed, rescoring only the five existing candidates using effective-action predictions favors candidate 0, which fails, rather than successful candidate 2. Residual prediction/cost-ranking issues remain in this finite subset.

The diagnostic is not a new algorithm or an originality claim. The [PETS reference CEM](https://github.com/kchua/handful-of-trials/blob/77fd8802cc30b7683f0227c90527b5414c0df34c/dmbrl/misc/optimizers/cem.py) already accounts for action bounds using a constrained variance and truncated sampling. No bounded-CEM intervention was executed in AB1.

## Component separation and status

| Component | Evidence in AB1 | Scientific status |
|---|---|---|
| Prediction and action interface | Very optimistic returned-score prediction; same-sequence effective-action query sharply reduces latent error | Observed/descriptive on this pair; a concrete component to verify first |
| Readout calibration | Among the five, the realized latent-score minimizer and physical-error minimizer are both candidate 2; some other pairwise rankings differ | Mixed finite evidence; no general calibration guarantee |
| NGC branch/anchor instability | No original NGC graph was executed in this fallback | Untested; AB0 synthetic discontinuity is not practical evidence |
| Representation information loss | No ambiguity/sufficiency test, matched image estimator or reconstruction identifiability argument | Untested; cannot infer it from prediction error |
| Optimization | Returned score10.3768 versus best sampled predicted score9.45827; gap0.91853; global optimum unknown | Descriptive sampled-pool residual; not a global optimality certificate |
| Existing methods resolve the problem | No bounded-CEM, NGC or matched classical controller intervention in this pilot | Unresolved; existing solutions must be tested before proposing a method |

The [NGC paper § 5.4 and Appendix A.5](https://arxiv.org/html/2610.25013v1) already separates predictor and cost effects by replaying candidates and encoding terminal simulator frames. Our finite-subset diagnostic follows this established distinction; it is not claimed as a novel evaluation concept. Its main-protocol checkpoint and full oracle study differ from this official-checkpoint development pilot. Its performance numbers are not pooled with ours.

## Existing mathematics applied to actual records

Let $g,z_i,\widehat z_i\in\mathbb R^{192}$ be the goal, actual and predicted terminal latents for each of the five fixed sequences. The L2 fallback uses $C(z)=\|z-g\|_2^2$. The elementary norm expansion gives

$$
|C(\widehat z_i)-C(z_i)|\le2\|z_i-g\|_2\|\widehat z_i-z_i\|_2+\|\widehat z_i-z_i\|_2^2.
$$

This standard consequence holds for all five recorded inputs. It is not a global1-Lipschitz assertion about squared norm, and it is not an NGC branch-margin test. See [mathematical provenance](../../literature/MATHEMATICAL_PROVENANCE.md#applicationbridge-ab1--applied-results).

For the existing AB-M2 finite-candidate comparison, use physical terminal distance divided by 224, with no fitted normalization of the latent score. Across the five candidates, measured calibration envelope $\alpha=476.03425$, score-prediction envelope $e=465.73791$, and within-subset optimization residual $\delta=0$. The observed normalized regret is 0.0352321; the bound $2(\alpha+e)+\delta=1883.5443$ is valid but uninformative. It is a retrospective finite-set calculation, not an uncertainty-calibrated population certificate. This exposes why a formal inequality alone is not a useful performance guarantee.

## Limits and retained failures

The development pair is not independent held-out evidence. Only five candidates were physically evaluated, so their best physical outcome is not the best across all 9,000 or globally. No success-rate interval is appropriate. One small CPU-port rendering discrepancy and arithmetic conformance limits are documented in the readiness report. These latents are not noiseless ground truth about all physical state; they are actual frozen-encoder outputs on simulator images.

A broad remote metadata traversal was intentionally stopped; an incorrect manifest key was repaired; a strict RGB equality assertion failed and was transparently amended before any planner outcome. All scientific runs and their exact sources remain. One raw JSON field, `clipped_action_entries`, inadvertently includes float32 rounding changes; **do not interpret it as a saturation count**. The correct pre-existing `strictly_outside_action_bounds` field and the independent source-scaler audit give0,12,9,16,7. Raw evidence was not overwritten.

The strongest conclusion is practical: the actual-query workflow is CPU-feasible for the selected fallback, and an implementation-level action/prediction inconsistency deserves examination before attributing the returned decision error to a deficient latent representation. AB1 stops here for scientific review.

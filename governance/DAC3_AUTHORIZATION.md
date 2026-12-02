# DAC3 — Native-Goal-Aligned Decision Calibration

Accept DAC2 at `a1746cbb6b91c6e025e66dcd39b0924433edb925`.

Continue directly on private main. Preserve all previous scientific evidence and negative results.

## Scientific decision

DAC2 completed the actual fitted-controller evaluation. It did not demonstrate native success improvement. Its relative-regret controller produced a positive physical-margin signal, but latent-ranking improvement was inconsistent and the uncertainty bands were excessively broad.

Do not scale the unchanged DAC2 prototype.

Authorize one focused methodological revision within the same research program and PushT environment.

## Principal hypothesis

Investigate whether learning relative differences in native physical goal quality, rather than correcting realized NGC-cost differences, produces more reliable control decisions.

The motivating limitation is that accurate latent-cost comparisons do not necessarily preserve physically meaningful candidate ordering.

## 1. Preserve the experimental platform

Retain the frozen LeWM encoder and predictor, full NGC graph, effective-action transformation, best-candidate retention, executed-history convention, CEM budget, candidate shortlist, native dynamics and 200-step episode limit.

Do not retrain the world model or change the physical benchmark.

## 2. Revise the learning target

Use the verified native goal margin:

M = max(position_error / 20, angular_error / (pi/9)).

Investigate predicting candidate-level terminal M and within-context differences M_i − M_j.

Retain position and angle measurements separately. Acknowledge that terminal margin is not an optimal long-horizon value function.

Physical outcomes may supply offline supervised training labels, but physical state, realized future outcomes and simulator oracle information must not enter deployed candidate selection.

Explicitly document this change in supervision relative to DAC2.

## 3. Use the accumulated evidence

Reuse DAC1 and DAC2 candidate replays as development evidence, including later planning contexts.

All previously inspected evaluation episodes are now development-only. Do not reuse them as independent test episodes.

Keep source-episode grouping throughout fitting, model selection and calibration. Do not treat candidate pairs or replans as independent physical contexts.

Assess generalization using episode-grouped development validation.

Freeze feature definitions, fitting rules and uncertainty construction before new evaluation outcomes.

## 4. Compare matched methods

Prioritize:

- Established NGC-best planning.
- Pointwise native-goal prediction.
- Relative native-goal prediction.
- Relative native-goal prediction with calibrated regret-aware selection.

Use equivalent physical supervision and feature access for the learned comparators.

Separate the effect of relative regression from the effect of uncertainty-aware selection.

Use saved DAC2 records to investigate whether uncertainty-dominated selection behaves primarily like selecting early CEM samples. Treat this as development evidence, not independent validation.

Do not claim a useful uncertainty mechanism merely because its empirical coverage is high.

## 5. Execute a bounded actual evaluation

Select new source episodes prospectively and freeze the complete evaluation contract.

Allocate resources to complete matched controller evaluations. Do not require another favorable oracle-headroom gate before fitting.

Measure native full-episode success, terminal and minimum goal margin, position and angular errors, physical candidate regret, ranking quality, empirical uncertainty coverage, bound sharpness and computational cost.

Include actual closed-loop executions with each controller replanning at its own visited states.

Any statistical uncertainty guarantee must state its exchangeability and distribution-shift assumptions. Do not claim finite-sample closed-loop guarantees from marginal or retrospective coverage.

## 6. Prior-art verification

Continue targeted comparisons against task-aware and cost-driven representation learning, value-aware model learning, action-discriminative world models, trajectory reachability metrics and conformal regret calibration.

Direct physical-cost prediction, relative regression and robust optimization are established techniques. Do not claim originality without a specific verified distinction.

## 7. Resource and stopping decision

Maximum additional scientific CPU: 1,800 seconds, one worker and numerical thread. Maintain the existing storage reserve. No GPU, paid resources or world-model retraining.

This is one bounded methodological revision, not permission for an indefinite architecture or hyperparameter search.

If DAC3 demonstrates meaningful improvements, propose independent validation in DAC4.

If it does not, report the negative result and conclude the current DAC formulation unless a specific, independently supported mechanism warrants further investigation.

Commit and push directly to private main, with complete fitted artifacts, experimental results, provenance and scientific decision.
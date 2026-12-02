# Interpreting residual errors after baseline consolidation

This framework reuses [the ApplicationBridge readout audit](../../mathematics/ApplicationBridge/LATENT_READOUT_AUDIT.md), §§2–6, and AB2's frozen calibration. It introduces no new theorem, representation or uncertainty estimator. Final measured results belong in `RESIDUAL_FAILURE_ATTRIBUTION.md`.

## Quantities and information access

For a fixed observed image, source goal and action sequence U, write q(U) for the frozen predictor's terminal latent and z(U) for the encoder applied to the simulator's terminal image. The simulator and its physical state are available only to the evaluator. Write p(U)=C(q(U),g) and c(U)=C(z(U),g). The deployed controller minimizes recorded p over its sampled sequences plus final mean; it never uses c or the physical endpoint.

There are three different comparison sets. The complete 9,001-score set establishes the return-selection residual. A fixed five-sequence subset has physical replays and supports candidate-level attribution. Actual closed-loop episodes establish success after replanning at each arm's own visited state. Evidence about one set cannot silently be substituted for evidence about another.

## Separate mechanisms

| Mechanism | Observable evidence | What it does not establish |
|---|---|---|
| Action-interface mismatch | Predicted action differs from the action the physical simulator applies | A representation or learned-dynamics defect; AB2 already corrects the interface |
| Return-selection loss | Returned mean has higher recorded cost than a sampled sequence | Global optimizer failure; best retention removes only this finite-pool residual |
| Search coverage | Another established sampler finds a lower-cost physically successful sequence from the same initial context | That all remaining failures are coverage failures, or that the other sampler is uniformly better |
| Latent prediction error | q(U) differs from independently realized z(U), potentially reversing candidate scores | An online uncertainty bound, or proof that reducing average latent MSE improves control |
| Readout misalignment | Realized latent costs rank sequences differently from a specified physical criterion | Information loss in the encoder; an invertible representation can still have a poorly calibrated Euclidean metric |
| Planning-query uncertainty | An estimator provides a validated error/coverage statement on adaptively selected queries | Observed prediction errors alone are not such an estimator |
| Representation ambiguity | Equal or demonstrably indistinguishable available representations require incompatible reliable decisions | A ranking reversal, failed Lipschitz sufficient condition or large prediction error alone is insufficient |

Euclidean terminal distance and any-step 16-pixel success are distinct. A full 25-step diagnostic replay can reach the goal and then leave it; the actual controller stops when success is first reached. Around the wall, a larger Euclidean distance can also accompany progress toward the doorway. Accordingly, the pre-NGC attribution amendment adds the author's doorway-distance proxy without changing the original success criterion. That proxy is not the exact finite-thickness constrained optimal-control value.

## Existing finite-subset comparison

Let J(U) be terminal distance divided by 224, and let h(U)=a c(U)+b, with a>0 and b fixed by AB2's development calibration. For the replay subset D, define

$$\alpha_D=\max_{U\in D}|J(U)-h(U)|,\quad
e_D=\max_{U\in D}|a(c(U)-p(U))|,\quad
\delta_D=a\{p(\widehat U)-\min_{U\in D}p(U)\}.$$

Adding and subtracting the predicted and realized scores at the selected sequence and the physical comparator gives the established inequality

$$J(\widehat U)-\min_{U\in D}J(U)\le2(\alpha_D+e_D)+\delta_D.$$

The analysis uses a nonnegative residual and reports whether the upper bound is smaller than the subset's observed physical range. These maxima are computed retrospectively on the very same small subset. They are not a prospective certificate for unexecuted samples, a distributional guarantee, or a closed-loop safety theorem. Float32 re-query differences are checked separately from the original recorded-score argmin. We do not fit a new affine calibration for NGC merely to make its bound look favorable.

## Existing local NGC condition on actual queries

For fixed graph nodes V, graph distances D and goal g, let d_(j)(q) be the jth nearest-node distance. The existing AB-M4 result defines

$$f(q)=\|q-g\|-\min\{d_{(15)}(q),d_{(15)}(g)\},\qquad
r(q)=\tfrac12\min\{|f(q)|,d_{(5)}(q)-d_{(4)}(q)\}.$$

If the actual latent error eta=||q-z|| is strictly below r(q), the exact-arithmetic readout changes by at most eta. This follows from reverse triangle inequalities, order-statistic stability and the minimum of a fixed set of 1-Lipschitz routes. AB3 evaluates the existing condition on saved queries using float64 Euclidean distances and the fixed reconstructed graph distances. It separately retains the unchanged source float32 costs.

Failure of this sufficient condition says the condition is inconclusive. It does not prove a discontinuity was crossed, that the chosen action is unreliable, or that smoothing the cost would help. An anchor change can leave the cost stable; route changes within a fixed anchor set are already covered. The measured eta is retrospective, not known to the controller. No real-query measurement upgrades the earlier synthetic discontinuity into a general causal explanation.

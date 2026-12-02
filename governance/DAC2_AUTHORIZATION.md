# DAC2 — Actual Prototype Fitting and Native-Goal Evaluation

Accepted DAC1 commit:
`a82e981159e5e5e94bcf3ed236f8b135b30b32b0`

Continue directly on private main. Preserve all historical evidence, including the failed DAC1 gate.

## Strategic decision

DAC1 did not evaluate the proposed calibration algorithm. Its prospectively frozen workload-proxy gate failed, but the subsequent native-goal audit established that this proxy is not an adequate substitute for native goal attainment.

We therefore authorize one bounded exploratory prototype-fitting and evaluation study.

Do not retrospectively declare DAC1's gate passed. This is a separately authorized scientific contract motivated by the identified evaluation limitation.

Do not require another successful oracle-headroom gate before fitting the existing inexpensive prototype.

## 1. Preserve the proposed method

Keep the frozen LeWM encoder and predictor, source-verified PushT simulator, full NGC graph, action consistency, best-candidate retention and published planning settings.

Use the existing 16-candidate shortlist construction.

Preserve the implemented pointwise ridge, centered-relative ridge, uncertainty scales and minimax-regret selection rule.

Do not redesign the algorithm or change its training target before evaluating the existing hypothesis.

## 2. Establish native-goal evaluation

Primary endpoint: native full-episode success within the original 200-step budget.

Retain position error, wrapped angular error, first-hit time, prediction error, latent regret and computational cost.

Add the evaluator-only normalized goal margin:

M = max(position_error / 20, angular_error / (pi/9)).

M < 1 is equivalent to the native success criterion under the verified source definitions.

Report terminal margin and minimum margin across the evaluated trajectory separately.

Retain the published workload proxy as a secondary diagnostic. Do not use it as the decisive physical-performance criterion.

Freeze these evaluation definitions before accessing new outcomes.

## 3. Fit and calibrate the existing prototype

Use the eight completed DAC1 development contexts for the prespecified pointwise and relative residual fits.

Use the nine previously reserved calibration contexts to estimate context-level simultaneous uncertainty bounds.

Preserve the source-episode separation and existing feature definitions.

Freeze all fitted coefficients, normalizers and uncertainty radii before evaluation.

Do not treat individual candidates or candidate pairs as independent calibration contexts.

Report the limited effective sample size, exchangeability assumptions and potential closed-loop distribution shift.

## 4. Execute the actual algorithm

Compare the four matched shortlist-selection methods:

- Uncorrected NGC best retention.
- Pointwise residual correction.
- Pointwise uncertainty-aware selection.
- Relative-cost calibration with minimax-regret selection.

Retain the separate L2 controller as an established reference where the resource budget permits, without weakening the four principal matched comparisons.

Use the untouched evaluation contexts already reserved in DAC1.

Measure actual selected-plan outcomes, empirical uncertainty coverage, candidate-ranking accuracy, native-goal margin and full closed-loop performance.

Ensure that each closed-loop controller replans at its own visited states.

Do not use privileged simulator outcomes or physical-state features in deployed selection.

If resources permit additional evaluation contexts, specify their identities and complete comparison budget before accessing outcomes.

## 5. Distinguish prediction and readout limitations

For evaluator-only diagnostics, compare predicted NGC selection, realized NGC selection and native-goal-margin oracle selection on the same candidate set.

Where feasible, include prospectively specified later replanning contexts, not exclusively the initial planning state.

Determine whether the limitation is prediction error, readout misalignment, insufficient search coverage, uncertainty calibration or another supported mechanism.

An oracle minimizing realized NGC cost does not necessarily minimize physical cost.

Do not reinterpret retrospective oracle results as deployed algorithm performance.

## 6. Maintain research discipline

Continue targeted prior-art verification, particularly Conformal Regret Sets, AD-WM and existing uncertainty-aware latent planning.

Do not claim that centered ridge, conformal calibration or minimax-regret selection is intrinsically novel.

If DAC fails, identify whether the failure originates from insufficient predictive features, uncertainty calibration, latent readout mismatch or lack of physical improvement.

Do not launch another broad problem-discovery study.

## Resources and deliverables

Maximum additional scientific CPU: 1,800 seconds, one scientific worker and one numerical thread. Maintain the existing storage reserve.

Permit the lightweight prototype fitting and actual evaluation. No world-model retraining, GPU or paid resources.

Preallocate resources to the complete matched comparison rather than spending the majority of the budget on additional exploratory audits.

Report the fitted algorithm, actual experimental outcomes, all negative results, mathematical assumptions, resource usage and a specific scientific decision.

Commit and push directly to private main.

The essential deliverable is actual evidence about DAC's effectiveness, not another unfitted prototype or exclusively diagnostic report.
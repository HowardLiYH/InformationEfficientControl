# AB2 — Action-Interface Consistency and Matched Baseline Diagnostics

## Starting point

Accepted AB1 commit:
`e158036fad35a61f6b5258cf4f8e2e041935075b`

Accept AB1 as a completed development diagnostic.

Continue within the existing private InformationEfficientControl repository. Preserve all historical evidence, source pins, failed checks and prior scientific conclusions.

## 1. Principal scientific objective

Maintain our agreed research direction: control-relevant decision reliability in latent world models.

The immediate question is whether a consequential decision error remains after correcting action-interface inconsistency and accounting for strong existing planning methods.

Do not assume representation loss, NGC discontinuity or a need for new learning architecture.

## 2. Action-interface verification

Audit the complete action pipeline:

- Training-data action convention.
- Action normalization and inverse transformation.
- CEM sampling coordinates.
- Action block construction.
- Physical action bounds and simulator saturation.
- Effective executed actions.
- Action history supplied to the predictor during replanning.

Verify the transformations independently.

Distinguish numerical conversion differences from actual saturation. Preserve the AB1 raw-field correction.

Derive the corresponding feasible bounds in normalized model coordinates rather than assuming those bounds are also [-1,1].

## 3. Matched baseline comparison

Compare three configurations:

B0: unchanged original LeWM/CEM.

B1: action-consistent scoring using the effective actions that will actually be executed. Preserve the original sampling mechanism as far as possible to isolate the scoring-interface correction.

B2: established bound-respecting CEM, using an attributed published implementation or faithfully adapted bounded-sampling procedure.

Keep the frozen model, encoder, observations, physical dynamics, goal criterion, horizon, CEM sample count, iterations and elite count matched.

Clearly document any differences in candidate distribution and optimizer implementation.

Do not introduce a novel planning method.

## 4. Prospective experimental contract

Retain the AB1 pair as a development fixture, not independent validation.

Select additional source-verified pairs and planner seeds independently of observed outcomes. Assess training-data overlap and label the evidence accordingly.

Include multiple physical goal configurations.

Determine an affordable fixed sample size from measured AB1 runtime before executing the comparison. Preserve the full original episode budget and replanning convention where feasible.

Distinguish one-step planning, one-horizon replay and full closed-loop evaluation.

Do not count thousands of CEM candidates as independent experimental replications.

## 5. Scientific measurements

Record:

- Saturation frequency and magnitude.
- Predicted versus realized terminal latents.
- Predicted versus realized latent costs.
- Physical goal error and task success.
- Candidate ranking agreement.
- Returned-plan optimization residual.
- Computational cost.

Use a prospectively defined common candidate pool where feasible to isolate prediction and readout effects from differences in search.

For each planner, distinguish its own sampled-pool regret from regret against the common diagnostic pool.

Include returned action sequences explicitly.

Use physical state and simulator replay only for evaluator-side diagnostics.

## 6. Investigate residual decision errors

After evaluating the action-consistent and bounded baselines, determine whether remaining failures are attributable to:

- Action-interface mismatch.
- Latent prediction error.
- Latent-cost calibration.
- Representation ambiguity.
- Optimization limitations.

Do not infer representation insufficiency solely from prediction error or incorrect action ranking.

Assess NGC only if a source-verified TwoRoom graph and checkpoint pairing can be established. Otherwise retain it as an unexecuted comparator and explain the limitation.

Evaluate whether existing performance-comparison bounds become informative after justified calibration. Any fitted calibration must use separate development and evaluation data.

## 7. Scientific decision

If established bounded/action-consistent planning resolves the observed limitation, retain that finding and do not claim a novel clipping solution.

If a consequential residual failure remains, identify one specific mechanism that can motivate AB3.

Continue within the same latent decision-reliability research question. Do not restart broad problem discovery.

## 8. Resources and deliverables

Maximum additional scientific CPU: 1,800 seconds.

One scientific worker and one configured numerical thread. No GPU, paid resources, new learner training or historical-project modifications. Maintain the existing storage reserve.

Produce:

- ACTION_INTERFACE_AUDIT.md
- MATCHED_BASELINE_CONTRACT.md
- BASELINE_RESULTS.md
- RESIDUAL_FAILURE_ANALYSIS.md
- SCIENTIFIC_DECISION.md
- Complete raw evidence, numerical checks and resource ledger.

Update the README and AB0–AB5 roadmap.

Maintain continuous targeted literature and mathematical provenance verification.

Commit the authorized AB2 investigation and return for scientific review before beginning original method development.
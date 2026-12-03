# Integrated study: decision reliability across repeated world-model planning

Scientific review draft, 2026-12-02. Historical base: `69f2e1964e75af0202a0002589f1e18dcf8c5323`. **Planning only: no new scientific execution, fitting or controller implementation.**

## Recommendation

Study **when short-horizon latent planning preserves the ability to complete a physical task after subsequent replanning**. The principal contribution target is a decision-level characterization of *closed-loop recoverability loss*, supported by interventions that distinguish prediction, readout, search and objective-horizon errors. A subsequent method should address the largest reproducible, recoverable source of failure using deployable information. Another adaptive allocator is not the recommended next mechanism.

This is a research problem and proposed contribution, not an established novel result. Generic bottleneck attribution, simulator substitution, longer horizons, value tails, subgoals and success classifiers already have close precedents. Our originality assessment remains provisional: see the [primary-source comparison](../../literature/INTEGRATED_STUDY_PRIMARY_SOURCES.md), including the remaining StopTheDream PDF access limitation and an unresolved closely related workshop reference.

The scientific gap in our own evidence is concrete. We have repeatedly measured finite-horizon candidate margins at initial contexts, but have not established how their ordering relates to the success of the *remaining closed-loop task*. LGP5's actual validation ended after one query. A candidate that moves closer now may leave poor contact geometry; an initially less direct action may enable later progress. Conversely, longer prediction may simply amplify error. Neither explanation is established by the pilots.

## What the completed programme establishes

The [evidence synthesis](EVIDENCE_SYNTHESIS.md) retains each phase's denominator and protocol. AB resolved action-interface and plan-return defects and closed the bounded TwoRoom investigation. DAC/LGP1 did not validate lightweight learned replacement scores. PRISM provides context-dependent proposal benefits. LGP4/5 show both productive computation and physically harmful predicted progress, but little demonstrated benefit from the tested allocator. These findings justify investigating the *decision objective across replans*, not assuming an encoder, allocator or value network must be changed.

Reuse the frozen official LeWM, verified action transformation, native PushT restoration, executed-history NGC, PRISM mean prior, best retention, source access and independent calculation audits. Preserve U/G as principal controls and UU/UG as restart/diversity controls. All historical Gaussian-fusion results remain available; fusion is not retuned. Earlier linear sufficiency, performance-difference and informativity results guide definitions, without transferring linear guarantees to contact dynamics.

## Scientific objects and competing explanations

Let `h_t` contain the goal image, observed images, executed actions, time remaining and planner memory. Let `x_t` be the evaluator's complete simulator state, including contact state. A proposal/search procedure produces a finite set `C(h_t)` of action sequences; a score selects one. The controller executes a prefix and replans. The physical task remains the original offset-100 start/goal task, at most 200 primitive actions, with the original strict native success test. Source offset, planning horizon and execution prefix are different quantities.

| Bottleneck | Operational question | Diagnostic intervention | What it cannot establish |
|---|---|---|---|
| Candidate availability | Does the inspected pool contain a physically useful sequence/prefix? | Replay a prospectively defined diverse pool; compare pool minima and native hits | Failure of 16 or 64 replays is not absence among all 9,001 candidates or all admissible actions |
| Search capacity | Would greater depth, wider search or a different existing proposal expose useful candidates? | Matched U/G/UU/UG; fixed-search-depth records and independent seed repeats | Better predicted minima do not imply physical improvement; fixed-pool reranking says nothing about changed search trajectories |
| Selection reliability | Does the score select the useful candidates already present? | Predicted score, realized-encoding score and physical-score selectors on the identical pool | The privileged selector is not deployable; one-query improvement is not full-episode improvement |
| Prediction fidelity | Does replacing prediction with actual encoded outcomes change a decision beneficially? | Frozen encoder/readout with evaluator simulator rollouts | A negative correction can expose readout/objective error; average latent MSE is not a causal ranking explanation |
| Representation limitation | Can permitted image/history information support control-relevant distinctions that the frozen representation cannot? | Matched history/representation probes and targeted ambiguity witnesses | A bad metric or failed linear probe is not proof of information loss; near-neighbours are not exact aliases |
| Horizon/objective limitation | Is a locally attractive prefix poor for completing the remaining task? | Fixed-prefix continuations, true-physics versus learned rollouts, longer lookahead and legitimate intermediate targets | Expert future subgoals are privileged; finite-budget physics search is not an optimal-control oracle |

Attribution is conditional on the intervention, pool, policy, horizon and visited-state distribution. Mechanisms can coexist and interact. Do not force a mutually exclusive label on every failure or add signed intervention effects into percentages of a single causal total.

## One integrated experimental contract

### Cohort and information contract

Propose **200 new source episodes: 40 development, 40 calibration, 120 locked evaluation**, with planner seeds **442, 443, 444**. All seeds are repeated measurements within an episode. No local outcomes will be accessed before the exact episode/start/goal and split manifest is committed.

Metadata-only inspection finds 18,685 source episodes; the three pinned pair files exclude 297 distinct episodes from the current graph. Removing all 43 previously used offset-100 source episodes leaves 254 graph-excluded episodes; **204 have more than 100 frames**. These are an outcome-independent feasible sampling frame, not 204 untouched published offset-100 pairs. Only **57** unused pairs are in the original offset-100 file. Only **8** of the 204 lie outside the published prior-gradient-fitting range, and even these may have influenced checkpoint selection/normalization. No certified checkpoint-training holdout is claimed.

Proposed sampling: include the 57 unused original offset-100 pairs as a reported replication stratum; select 143 of the other 147 eligible excluded episodes by a committed hash ordering independent of observations/outcomes. Draw valid offset-100 starts using the pinned source sampling rule and a new committed sampling seed. Stratify the three splits by original-file provenance and prior-recipe exposure. Inspect the exact sampler before freezing; if its eligibility differs from `length > 100`, correct the metadata contract before outcomes, not the benchmark. Audit every historical input manifest for exposure beyond the 43 known episodes. Report all access failures and predeclare replacements only for verified source corruption, never controller failure.

This preserves the existing graph and avoids test-node leakage. The resulting cohort is conditional on the legacy graph-exclusion frame, not an unqualified random sample of the full dataset. If broader population inference or more than 204 fresh episodes is required, draw a separate source-defined cohort and reconstruct one graph excluding *all* its episodes before any outcomes; version it and rerun all methods with that graph. Do not silently mix graph versions or change the native task.

Split independence concerns new diagnostic/calibration supervision, not historical world-model/prior training. Development and calibration episodes become permanently exposed. The evaluation manifest is inaccessible to fitting/threshold selection. Offline supervision and oracle simulations have separate ledgers from model pretraining and deployed computation.

### Work package A — population baselines and repeated-query evidence

Run unchanged U, G, UU and UG on all 200 episodes and all three seeds: **2,400 actual controller episodes**, up to eight replans each. Native early success terminates normally. No outcome-dependent truncation and no post-hoc replay substituted for control. Retain the full executed-history convention, action block size five, baseline horizon 25 primitive actions, execution prefix 25, 9,001 sequence scores including final means, prior inference accounting and unchanged NGC selection.

Record native success, first hit, terminal/minimum native margin, pusher/block position and wrapped angle error, path length, contact/motion/stall descriptions, query count, prediction residuals, NGC branches/anchors, sampled diversity and runtime. Failure first-hit times are right-censored at 200; do not compare success-only mean times as an unconditional efficiency measure. Report restricted mean time-to-hit through 200 as a separate native-time summary, with censoring explicit. Physical trajectory efficiency is descriptive relative to a specified reference, not a globally shortest path.

Build a common-context bank from a preselected 24-episode development/calibration subset, three seeds, and times 0, 25, 75, 125 under the fixed U reference. At most 288 contexts; early-success absence is structural and reported, not filled with a harder replacement. Branch U/G/UU/UG from exactly restored snapshots and independently chosen search seeds. Keep this common-context comparison separate from each controller's later, policy-dependent trajectory.

At every actual query, save deployable search summaries and executed-prefix residuals. For fixed diagnostic times, replay 64 action-distinct candidates: 16 predicted elites, final means/prior mean if not already included, and the remainder selected by predeclared iteration/proposal strata without physical outcomes. Record inclusion probabilities for random strata. The mandatory elite strata are biased; report their availability separately. A known successful source sequence is evaluator-only and must first succeed from the exact rest-start state; it is not automatically a valid reference.

### Work package B — controlled attribution, including future consequences

For the same sampled pool compute:

1. **P:** original predicted NGC score.
2. **E:** NGC evaluated on actual encoded simulated outcomes, with compatible history/graph conventions.
3. **J:** native physical terminal margin and within-prefix native success.
4. **Q:** remaining-task outcomes after executing a fixed prefix and then following a frozen continuation controller.

Use U and G as two separately reported continuation policies. Continue until the original 200-action budget or success; keep time, history and complete physical state consistent. Estimate success probabilities and terminal margins separately across two continuation seeds. `Q` is policy-dependent recoverability, **not** the optimal value function. Two seeds yield noisy values; report paired intervals and winner-selection bias. Use one continuation-seed half for diagnostic selection and the other for assessment where possible; do not market these tiny estimates as calibrated probabilities.

The expensive continuation bank is prospectively bounded: 12 development/calibration episodes × 2 query seeds × 3 times × 6 prefixes × 2 continuation policies × 2 continuation seeds, at most **1,728 remaining-task rollouts**. Prefixes include P-selected, E-selected, physical-terminal-selected and proposal-stratified alternatives, with duplicates removed transparently. Selection with evaluator labels is allowed only within this diagnostic. Report immediate-versus-continuation order reversals and their dependence on time, contact and proposal. Do not infer population rates from this enriched diagnostic subset.

Add an evaluator-only true-physics search on eight preselected development/calibration episodes, two seeds, horizons 25 and 50: **32 initial-context searches**. Optimize the same frozen NGC readout on rendered/encoded simulated endpoints and, separately where affordable under a frozen sub-contract, the native physical objective. Use the same admissible actions and explicit candidate budgets. This distinguishes a prediction effect from a terminal-objective/search limitation. It is a finite-budget privileged comparator, not an attainable baseline or proof of global optimality. Native physical access may make the oracle more expensive than learned prediction; profile it rather than assume it is cheap.

P→E changes prediction conditional on a pool. E→J changes the readout. J→Q changes the decision target and continuation. These are paired diagnostic contrasts, not interchangeable regrets or additive causal effects. Recompute full closed-loop outcomes for any privileged selection intervention used to claim episode rescue. Replanning changes future states.

### Work package C — horizon and intermediate-objective interventions

Predeclare a controlled learned-model grid with planning horizons **25, 50 and 75 primitive actions**, while the execution prefix remains **25**, the history window remains the published one, and the native budget remains 200. U is the clean horizon reference. PRISM outputs only a 25-action sequence: do not tile it or present an invented long prior as published PRISM. A prefix-guided longer search would be a separately labelled adaptation, not part of the initial horizon contrast.

The frozen LeWM rollout code autoregresses with a bounded three-frame context, so longer rollout length is structurally expressible. The present diagnostic harness hard-codes 25-action reshapes; it is **not yet verified** for longer horizons. Generalize and independently audit the harness prospectively, including history prepend, predicted endpoint indexing, action clipping and executed-prefix alignment. This is contract work, not new predictor training.

Use two explicitly different resource comparisons:

- **Equal model-transition budget:** adjust sequence count so total predicted future transitions, including scored means and audits, matches the H=25 reference as closely as integers permit. Keep the CEM update rule and report elite fraction and population changes. A smaller population is an unavoidable search-capacity confound, not a hidden matching claim.
- **Equal candidate/iteration budget:** preserve 300×30 plus final mean and charge the increased transitions and CPU. This reveals whether added lookahead helps when paid for. Do not call it equal compute.

On the common bank, use shared action prefixes and independently sampled tails to separate the effect of evaluating a longer continuation from changing the search pool. Do not evaluate one truncated plan against incomparable endpoints and call the difference prediction accuracy.

Intermediate objectives have two levels. The deployable reference uses an existing training-graph route/anchor, with fixed graph-only waypoint and switching rules specified on development data. Compare against full NGC, which already uses graph geometry; an extra waypoint is not automatically a new capability. An expert-future intermediate image is an **evaluator-only upper-information diagnostic**, obtained from the same source episode and never used to train/tune a deployed evaluation policy. Its benefit cannot justify a deployable hierarchy without solving waypoint availability. No hierarchy or value network is introduced by this plan.

Propose three additional controller arms (H50, H75 and graph-waypoint H25) on all 40 calibration and 120 evaluation episodes, three seeds: **1,440 full episodes**, with the primary resource mode fixed from development profiling before calibration. The second resource mode is a preselected development sensitivity, not an outcome-selected test arm. Freeze all interventions before evaluation; keep unfavorable arms in the table.

### Work package D — representation and information sufficiency

Only if attribution leaves a specific ambiguity, use the already collected bank for matched frozen-latent, permitted image/history and evaluator-state probes. All probes are analysis tools; no encoder is trained. Compare prediction of current geometry and continuation outcomes, with source-group splits and matched probe capacity. Preserve goal/time/history/controller-memory conditioning. A successful latent probe is evidence against information absence for that target; a failed probe establishes only failure of its function class and data. Exact conflicting-control aliases would be a stronger mathematical witness, but approximate visual neighbours do not supply one automatically.

This work is bounded within the same question. It does not authorize another representation architecture or revive Options A–D.

## Analysis, validation and contribution selection

Primary endpoint: episode-level native success difference against U and G, averaged over the three prespecified planner seeds. Report source-cluster bootstrap intervals and paired episode effects; pool neither candidate queries nor seeds as independent episodes. Secondary measures: first hit/censoring, terminal/minimum margin, physical/continuation regret in named pools, availability, and actual resource use. Use a prespecified multiplicity procedure for the three intervention-versus-reference comparisons; show all effects and intervals, not only significance.

120 locked episodes do not guarantee power for a ten-percentage-point difference. Worst-case paired 95% half-width is approximately 0.18; actual paired variability may be lower. Use development/calibration variance to estimate required source count before unlocking evaluation. If the desired precision requires a larger cohort, review a single coherent expansion with graph/source accounting, rather than repeatedly adding favourable cases. Report an inconclusive estimate honestly if resources cannot support it.

Independent implementation checks must cover simulator state/contact restoration, action composition, source goal criterion, model/history indices, candidate retention, identical-pool selectors, prefix/continuation boundaries, score counts, CPU ledgers, split leakage and all horizon changes. Implement reference arithmetic independently of production helpers where feasible. An external reproduction of the frozen evaluation manifest is a separate validation goal; internal audits are not external replication.

A single frozen model on PushT cannot establish a general law of world-model control. Before promoting a broad contribution, seek an independent reproduction and either a verified compatible second released checkpoint or a mathematical result with scope extending beyond this implementation. That transfer study is not included in the current compute estimate and needs its own source/compatibility accounting; it is not an automatic benchmark search or download. The present proposal can establish a consequential mechanism within its declared setting, not universality.

Complete the baseline/diagnostic/horizon package even if an intermediate signal is negative. Correctness failures, access failures and resource exhaustion justify a pause; lack of a positive intermediate result does not. Conversely, no individual mechanism receives unlimited tuning because the broader objective remains open.

Select **one** contribution after the complete package:

| Evidence pattern | Consequential target | Required disconfirmation before promotion |
|---|---|---|
| True-physics terminal planning remains myopic; longer/continuation-aware objectives rescue episodes | Decision-relevant horizon/terminal-objective validity, the principal proposed target | Full NGC or established graph waypoints already remove the effect; gains vanish under matched resources or independent source episodes |
| E reliably rescues P decisions/episodes at fixed target and pool | Prediction errors on actual planning queries | Improvements are explained by history/action defects, readout change or privileged state; aggregate MSE alone is insufficient |
| Physically good candidates remain available but E also ranks them badly | Readout/decision sufficiency for continuation outcomes | A standard graph/terminal-value reference resolves the problem; failed simple probes do not justify new representations |
| Larger established search alone resolves failures at affordable cost | Search support under the existing objective | Return an established-method resolution, not another allocator contribution |
| No robust, deployably addressable mechanism survives | Negative integrated attribution result and reusable infrastructure | Do not invent a method or automatically start Stage 6 |

The preferred contribution must explain a consequential share of full-episode failures, survive multiple seeds/episodes and matched resources, have a feasible nonprivileged intervention, and differ at theorem/method level from the closest literature. A ten-point success improvement is a proposed practical target for review, not an automatic gate or a claim of statistical detectability. A strong negative or structural result can matter, but a larger table of local tweaks alone is not a doctoral contribution.

## Resources, execution boundary and outputs

The [compute plan](COMPUTE_PLAN.md) estimates **about 220–505 single-core CPU hours** for the proposed full package, including overhead and costly counterfactual continuations. This is a planning range, not a measured quote or a newly authorized budget. CPU-only operation is possible in principle; source access, long-horizon harness and physical-search rates still require a bounded implementation/profiling contract. One worker/thread, no GPU, paid service or world-model training is assumed. Stage 6 remains conditional; no implementation is launched now.

Outputs would be one preregistered manifest, an immutable full-episode evidence table, common-context counterfactual bank, time-resolved attribution, mathematical/provenance report, audited compute/storage ledger and one contribution decision. The current output is the plan plus read-only source/evidence analysis. Its administrative commit goes directly to private main under standing authorization, followed by scientific review.

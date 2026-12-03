# Proposed integrated execution contract

**Status: scientific-review proposal. This document does not authorize the larger campaign, new fitting or evaluation access.** The accepted planning snapshot remains intact; this contract narrows its priorities using bounded development profiling. The final measured cost table and profiling report accompany this document.

## One question and one potential contribution

The principal question is whether a latent planner's terminal ranking preserves **policy-conditioned remaining-task success** at the decisions it actually executes. The candidate contribution is a verified account of continuation-value ranking failures across repeated replanning, together with a correction justified against established terminal-value and reachability methods. A new encoder, value head, hierarchy or allocator is not presumed necessary.

For a fixed physical/history/controller configuration y, executed prefix a and specified remaining controller π, the target is Qᵖⁱ(y,a): probability of native success by action 200. Its finite-pool regret is max_C Qᵖⁱ−Qᵖⁱ(a_selected). P_H, E_H, native margin J_r, aligned prediction error and optimal-control value remain distinct. See CONTINUATION_MATHEMATICS.md. U/G continuation policies and budgets are reported separately. A probability under a weak continuation policy is not intrinsic physical reachability.

## Cohort and estimands

Keep COHORT_LOCK.json unchanged: 40 development, 40 calibration and 120 evaluation episode identities. Only three development inputs have been accessed in profiling. The 120 evaluation reservations contain 33 original published offset-100 pairs and 87 proposed extended source-protocol tasks. Report these strata separately; a pooled result, if presented, refers only to the explicitly defined mixture. All non-published starts still require the source's nontrivial-start eligibility check. If an episode has no eligible start, record structural ineligibility without outcome-based replacement; do not silently claim 120 valid tasks.

All are new relative to the earlier local experiments, not certified world-model/prior-training holdouts. Preserve gradient-fitting, validation/model-selection and full-data normalization qualifications. The released prior's episode-end goal training also differs from intermediate-frame goals. Stratify that property descriptively; do not restrict the benchmark to favorable endpoints.

U/G receive the complete native task, existing action map, history, checkpoint, graph and best retention. Use planner seeds 442/443/444. The primary outcome is source-averaged native success over those three seeds; report first-hit/censored completion time, minimum/terminal margin, position/angle errors and actual episode cost. Queries, candidates and seeds are dependent measurements within a source episode, not additional independent cases.

## Prioritized experimental blocks

| Priority | Fixed proposed scale | Purpose |
|---|---|---|
| 1. Main U/G trajectories | Up to 120 evaluation sources × 3 seeds × 2 controllers; retain full repeated-replanning traces | Broad reference performance and visits to later configurations |
| 2. Continuation attribution | Four predetermined development initial contexts and eight predetermined evaluation contexts at action 50; four candidate prefixes, 32 continuation seeds, π=U | Distinguish terminal rankings from remaining-task value with repeated continuations |
| 2a. Policy sensitivity | Two of those development and two evaluation contexts, same four prefixes/seeds, π=G | Test whether conclusions depend on the continuation controller; never pool Q values |
| 2b. Single-decision rescue assessment | Same 12 contexts, 16 fresh paired seeds for the selected prefix and baseline prefix under U | Assess a privileged one-decision intervention using actual complete suffix trajectories |
| 3. Cadence controls | Eight fixed evaluation sources × 2 planner seeds; U/H25/r5 with full per-query budget and with matched maximum episode score budget; reuse U/H25/r25 | Separate feedback frequency from the additional computation and lost per-query search capacity |
| 3. Horizon controls | Same eight sources × 2 seeds; U/H50 and U/H75 with r25, plus an equal-transition-budget H75 reference | Test horizon effects while exposing increased model cost and optimization dimension; do not tile the PRISM prior |
| 4. Restart/diversity controls | Sixteen fixed evaluation sources × 2 seeds × UU/UG | Control for extra restarts and proposal diversity without repeating both across the full cohort |
| 4. Repeated privileged selectors | Eight fixed evaluation sources × 2 seeds × E/J selectors; reuse U reference | Test actual episode consequences of replacing prediction/readout rankings at every query |
| 4. True-physics references | Two fixed evaluation sources, one seed, physical-model CEM at H25/r25 with realized NGC and with native terminal margin; 9,001 scores per query including the final mean | Separate physical prediction from the terminal readout through actual repeated replanning; not global optimal control or deployable methods |

Nested sources are selected from original published-pair reservations by their existing frozen order, before outcomes: first four development profiling sources; first eight original-pair evaluation reservations; the first two of each for G sensitivity; first sixteen original-pair evaluation reservations for UU/UG. Use the first two evaluation nested sources for true physics. No failed-case replacement. If the baseline has already succeeded before action 50, record an absorbing completed case and omit a nonexistent later query; this changes the active-context count, not the source cohort.

Calibration reservations remain unopened unless a separately reviewed fitting contract needs them. Completing attribution does not itself authorize a new learner.

## Exact continuation protocol

At each context, retain the actual U-selected prefix and its saved CEM pool/RNG state. Generate G candidates at the identical context using the saved query-start RNG state. Form the fixed union of the two eight-candidate diagnostic pools. Replay that union only in the evaluator. The four continuation prefixes are the actual U selection, the G selection, the lowest realized-encoding NGC candidate, and the lowest native terminal-margin candidate. Deduplicate identical executed prefixes. Prefix success is absorbing; a deterministic already-successful prefix needs no stochastic suffix.

Generate 32 fresh paired continuation streams per nonabsorbing prefix, with the entire remaining native task and repeated replanning. Freeze estimation seeds 9000–9031. For a later context, reconstruct the full preceding physical/contact and observation/action history; do not reset from pose alone. Preserve all four value estimates and pairwise outcomes, including failures and intermediate physical trajectories.

For the one-decision privileged intervention, choose the best estimated prefix using only those estimation runs, then compare it with the original U-selected prefix on fresh seeds 10000–10015. Reconstruct the common past, execute the chosen prefix, and run unchanged U for the remaining task. This supports only a **single-decision intervention followed by repeated U replanning**. It is not a controller that consults a Q oracle at every future query. Such an oracle would require a separately costed nested continuation campaign and is not included by default.

E/J selectors instead intervene at every query and must complete their actual trajectories. An initial replay success is never counted as a rescued controller episode. True-physics search likewise needs complete repeated-replanning execution for any rescue claim. The realized-NGC physical search preserves the readout; the native-margin version changes that readout as a second controlled intervention. Retain finite-pool and finite-search qualifications for all privileged references. Profiling currently exercises only the native-margin recurrence with both costs instrumented; it does not reproduce either full-budget physical controller.

J is the native **terminal-margin** selector, not an oracle for the first-hit event. Diagnostic full-plan replays continue after a hit to measure the endpoint; actual controllers stop at the first native hit. Record whether any candidate reaches the goal during its executed prefix and whether J/P/E select it. A J failure despite an available earlier hit would diagnose this terminal convention; it would not establish the failure of native-event-aware physical planning. No success threshold or episode stop is changed.

The equal-transition H75 arm has 3,000 total sequence scores, including its final mean: 3,000 × 15 = 45,000 future latent transitions, versus 9,001 × 5 = 45,005 at H25. Allocate the 2,999 samples over the same 30 CEM iterations (29 populations of 100 and one of 99; elite count 10). Encoder/history overhead remains separately reported, so this is approximate transition matching, not exact CPU matching. This proposed arm is not executed in the profiling cycle.

## Statistical design

Use source-clustered paired intervals for controller contrasts, with the three seeds retained inside each source. Do not estimate power from the profiling case's zero empirical success variance. For orientation only, the paired binary approximation n≈(1.96+.84)²d/δ² gives about 105 independent sources to detect a 15-percentage-point effect when discordance d=.30; with 120 sources the approximate detectable effect ranges from 8 to 18 points as d ranges .10–.50. These are sensitivity calculations, not a power guarantee for clustered three-seed averages or the conditional cohort.

At a fixed continuation context, use exact binomial intervals and paired-seed differences. With 32 independent streams and zero successes, the one-sided 95% upper bound is approximately .089; simultaneous comparisons require wider bounds. Report uncertainty in finite-pool regret through simultaneous candidate intervals, not just a selected empirical maximum. The 32 estimation streams and 16 rescue-assessment streams have different roles. Source-level continuation evidence remains limited to 12 contexts; do not convert thousands of suffix runs into thousands of source replications.

Use the full native first-hit curve and restricted completion time as supporting outcomes, without changing success thresholds or introducing a favorable weighted reward. Missing/uncompleted runs are reported, not scored as successes or omitted after outcomes.

## How the controls support attribution

- P versus E on the same physical candidate pool isolates a predictor-dependent ranking change conditional on the frozen encoder/readout. E versus J tests that readout's physical alignment; it does not by itself prove representation insufficiency.
- J versus Q asks whether immediate geometric progress predicts success under the specified remaining controller. A flat Q floor can mean both prefixes are poor under that controller, not that the physical states are unreachable.
- U/G/UU/UG compare inspected availability and selected performance, with restart and search-depth effects kept separate. They are controls, not a reopening of adaptive allocation.
- H25/r25 versus H25/r5/full changes feedback and total computation. The episode-capped r5 arm exposes the feedback/search-capacity tradeoff. Neither contrast alone is a pure feedback effect.
- H50/H75 at fixed sequence count changes lookahead, transition cost and optimization dimension. Equal-transition controls expose the opposing loss of candidate-search capacity. Interactions with cadence remain limited by the chosen factorial coverage.
- A physical-model CEM failure is not an impossibility proof. A successful physical-model intervention also uses privileged information and does not establish a deployable method.

## Contribution selection and existing solutions

First compare classical terminal rollout/value ideas, full NGC, and legitimate geometric waypoint/directed-reachability references. SoRB requires a learned goal-conditioned policy/value; the existing NGC graph alone does not reproduce it. A new outcome head may target exactly the same conditional success quantity as StopTheDream. Resolve that paper's label/continuation protocol and the workshop manuscript before an originality claim.

Select a methodological intervention only when a consequential repeated-trajectory mechanism survives the applicable established controls, its information contract is deployable, and the evidence distinguishes it from alternatives. Negative results complete parts of the attribution argument; they are not automatic gates that terminate the whole study. Conversely, if shorter-prefix control or existing terminal/reachability methods resolve the tested failures, retain that result and do not invent an architecture. No original theorem, new scoring head, allocator or Stage6 training is authorized by this proposal.

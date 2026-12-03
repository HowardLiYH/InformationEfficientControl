# Proposed integrated execution contract

**Status: scientific-review proposal. This document does not authorize the larger campaign, new fitting or evaluation access.** The accepted planning snapshot remains intact; this contract narrows its priorities using bounded development profiling. The final measured cost table and profiling report accompany this document.

[Completed profiling report](SCIENTIFIC_REPORT.md) · [measured-input budget and precision table](../../../results/IntegratedStudyProfile/23-prospective-cost-design/BUDGET.md) · [machine-readable costs](../../../results/IntegratedStudyProfile/23-prospective-cost-design/forecast.json) · [fixed proposed sources/seeds](../../../results/IntegratedStudyProfile/23-prospective-cost-design/proposed_design.json).

## Resource recommendation for review

Recommend a **180 scientific CPU-hour ceiling**, one worker and one numerical thread, for the complete prioritized attribution study below. The measured-input forecast is 179.96 hours including a 25% reserve. This replaces the earlier unprofiled 220–505-hour range as the recommended scope; neither estimate is authorization. The completed profiling cycle used 5,818.112951 of its separately bounded 7,200 seconds.

| Proposed block | Maximum scheduled trajectories | CPU hours before reserve |
|---|---:|---:|
| Main U/G references, 120 sources × 3 seeds × 2 | 720 | 29.97 |
| U continuation estimates, 20 contexts × 4 prefixes × 32 | 2,560 | 67.71 |
| G continuation sensitivity, 4 contexts × 4 prefixes × 32 | 512 | 14.45 |
| Fresh-stream one-decision assessment, 20 contexts × 2 prefixes × 16 | 640 | 16.93 |
| Shorter execution-prefix controls | 32 | 3.91 |
| Longer-horizon controls | 48 | 3.12 |
| Selected UU/UG restart/diversity controls | 64 | 3.07 |
| Actual repeated E/J selectors | 32 | 1.27 |
| Full physical-model continuation references | 4 | 1.43 |
| Input/eligibility, pool generation, analysis allowance | — | 2.10 |

Continuation measurement and its fresh-stream assessment dominate the allocation. Schedule those blocks after only their necessary reference trajectories; do not run all 720 broad-cohort references first. Counts assume no early success, absorbing-context omission or identical-prefix reuse; do not spend such savings on unplanned cases. The 4,612 total trajectories are workload units, not independent experimental replications.

The measured source hardware is Apple M2 with 16 GiB RAM and peak profiling worker RSS 1.248 GiB. A complete H25 U/G episode costs about 150 CPU seconds; a fixed-prefix continuation costs about 116–121 seconds in the observed initial contexts. Horizon and later-start rates are extrapolated explicitly in forecast.json. Physical search encoding dominates the measured replay cost; the proposed native-margin-only optimization is not yet measured. Rates from three development sources do not guarantee whole-cohort timing. Monitor actual costs against this whole-study ceiling and stop safely if its reserve is exhausted; do not silently truncate unfavorable comparisons.

Type-weighted results are forecast at 2.84 GiB, 3.55 GiB with record reserve. Including conservative Git/temporary packing and transport gives **10.96 GiB incremental storage**, separate from the existing **5 GiB raw-free reserve**. Keep raw-free and macOS reclaimable availability separate. Reuse checkpoint/prior/graph and selective observations; no full dataset, video archive, GPU or paid resources. Long jobs require verified atomic checkpoints and charged interruption recovery before evaluation access. Observed compute-heavy wall/CPU ratios range 1.03–2.00; CPU hours are not a calendar-time promise.

**Optional precision, not part of the recommendation:** a fixed two-evaluation-context extension from 32 to 128 continuation seeds adds 19.04 pre-reserve CPU hours, raising the total to 203.76 (round 204). It improves local uncertainty but adds no source replication. **Separate scope alternative:** restricting the main U/G breadth to all 33 already locked original published evaluation pairs while retaining all 16 continuation contexts and controls gives 152.80 hours (round 153). The remaining 87 reservations stay unopened. This option changes the target cohort and power; it requires a prospective review decision, never an outcome-based fallback.

## One question and one potential contribution

The principal question is whether a latent planner's terminal ranking preserves **policy-conditioned remaining-task success** at the decisions it actually executes. The candidate contribution is a verified account of continuation-value ranking failures across repeated replanning, together with a correction justified against established terminal-value and reachability methods. A new encoder, value head, hierarchy or allocator is not presumed necessary.

For a fixed physical/history/controller configuration y, executed prefix a and specified remaining controller π, the target is Qᵖⁱ(y,a): probability of native success by action 200. Its finite-pool regret is max_C Qᵖⁱ−Qᵖⁱ(a_selected). P_H, E_H, native margin J_r, aligned prediction error and optimal-control value remain distinct. See CONTINUATION_MATHEMATICS.md. U/G continuation policies and budgets are reported separately. A probability under a weak continuation policy is not intrinsic physical reachability.

## Cohort and estimands

Keep COHORT_LOCK.json unchanged: 40 development, 40 calibration and 120 evaluation episode identities. Only three development inputs have been accessed in profiling. The 120 evaluation reservations contain 33 original published offset-100 pairs and 87 proposed extended source-protocol tasks. Report these strata separately; a pooled result, if presented, refers only to the explicitly defined mixture. All non-published starts still require the source's nontrivial-start eligibility check. If an episode has no eligible start, record structural ineligibility without outcome-based replacement; do not silently claim 120 valid tasks.

All are new relative to the earlier local experiments, not certified world-model/prior-training holdouts. Preserve gradient-fitting, validation/model-selection and full-data normalization qualifications. The released prior's episode-end goal training also differs from intermediate-frame goals. Stratify that property descriptively; do not restrict the benchmark to favorable endpoints.

U/G receive the complete native task, existing action map, history, checkpoint, graph and best retention. Use planner seeds 442/443/444. The primary outcome is source-averaged native success over those three seeds; report first-hit/censored completion time, minimum/terminal margin, position/angle errors and actual episode cost. Queries, candidates and seeds are dependent measurements within a source episode, not additional independent cases.

## Prioritized experimental blocks

Execute the nested continuation block first: obtain the necessary U/G reference trajectories for its fixed sources, then run the repeated continuations and fresh-stream assessments. Do not spend the entire broad-cohort baseline budget before measuring the central estimand. Finish the remaining U/G breadth and the discriminating controls within the subsequently approved whole-study contract, without intermediate efficacy gates. The priority labels below describe scientific roles, not permission to discard a predeclared unfavorable comparison.

| Priority | Fixed proposed scale | Purpose |
|---|---|---|
| 1. Main U/G trajectories | Up to 120 evaluation sources × 3 seeds × 2 controllers; retain full repeated-replanning traces | Broad reference performance and visits to later configurations |
| 2. Continuation attribution | Four predetermined development initial contexts and sixteen predetermined evaluation contexts at action 50; four candidate prefixes, 32 continuation seeds, π=U | Distinguish terminal rankings from remaining-task value with repeated continuations |
| 2a. Policy sensitivity | Two of those development and two evaluation contexts, same four prefixes/seeds, π=G | Test whether conclusions depend on the continuation controller; never pool Q values |
| 2b. Single-decision rescue assessment | Same 20 contexts, 16 fresh paired seeds for the selected prefix and baseline prefix under U | Assess a privileged one-decision intervention using actual complete suffix trajectories |
| 3. Cadence controls | Eight fixed evaluation sources × 2 planner seeds; U/H25/r5 with full per-query budget and with matched maximum episode score budget; reuse U/H25/r25 | Separate feedback frequency from the additional computation and lost per-query search capacity |
| 3. Horizon controls | Same eight sources × 2 seeds; U/H50 and U/H75 with r25, plus an equal-transition-budget H75 reference | Test horizon effects while exposing increased model cost and optimization dimension; do not tile the PRISM prior |
| 4. Restart/diversity controls | Sixteen fixed evaluation sources × 2 seeds × UU/UG | Control for extra restarts and proposal diversity without repeating both across the full cohort |
| 4. Repeated privileged selectors | Eight fixed evaluation sources × 2 seeds × E/J selectors; reuse U reference | Test actual episode consequences of replacing prediction/readout rankings at every query |
| 2c. Stronger physical continuations | Two fixed evaluation sources, one seed, execute the saved U prefix at action 50, then continue with physical-model CEM at H25/r25 using realized NGC or native terminal margin; 9,001 scores per query including the final mean | Test whether stronger privileged continuations recover the same reached configurations; not global optimal control or deployable methods |

Nested sources are selected from original published-pair reservations by their existing frozen order, before outcomes: first four development profiling sources; first sixteen original-pair evaluation reservations for continuation attribution; the first eight for horizon/cadence/E/J controls; the first two of each for G sensitivity; first sixteen original-pair evaluation reservations for UU/UG. Use the first two evaluation nested sources for true physics. No failed-case replacement. If the baseline has already succeeded before action 50, record an absorbing completed case and omit a nonexistent later query; this changes the active-context count, not the source cohort.

Calibration reservations remain unopened unless a separately reviewed fitting contract needs them. Completing attribution does not itself authorize a new learner.

## Exact continuation protocol

At each context, retain the actual U-selected prefix and its saved CEM pool/RNG state. Generate G candidates at the identical context using the saved query-start RNG state. Form the fixed union of the two eight-candidate diagnostic pools. Replay that union only in the evaluator. The four continuation prefixes are the actual U selection, the G selection, the lowest realized-encoding NGC candidate, and the lowest native terminal-margin candidate. Deduplicate identical executed prefixes. Prefix success is absorbing; a deterministic already-successful prefix needs no stochastic suffix.

The Q-regret pool C_Q is this set of at most **four** prefixes, not the full sixteen-plan replay union. Values of the other prefixes are unmeasured. Regret over C_Q can be smaller than regret over the larger union, so a small estimated C_Q regret does not certify that the whole search lacks useful alternatives. The present profile has only two Q prefixes. The main Q block also concerns H25-generated U/G prefixes; H50/H75 controller outcomes do not supply Q estimates for every longer-horizon candidate.

Generate 32 fresh paired continuation streams per nonabsorbing prefix, with the entire remaining native task and repeated replanning. Freeze estimation seeds 9000–9031. For a later context, reconstruct the full preceding physical/contact and observation/action history; do not reset from pose alone. Preserve all four value estimates and pairwise outcomes, including failures and intermediate physical trajectories.

For the one-decision privileged intervention, choose the best estimated prefix using only those estimation runs, then compare it with the original U-selected prefix on fresh seeds 10000–10015. Reconstruct the common past, execute the chosen prefix, and run unchanged U for the remaining task. This supports only a **single-decision intervention followed by repeated U replanning**. It is not a controller that consults a Q oracle at every future query. Such an oracle would require a separately costed nested continuation campaign and is not included by default.

Resolve ties in estimated success by the fixed order U, G, E, J, preserving U when tied. If the chosen and baseline executed prefixes coincide, record their identical intervention and reuse the same fresh-stream trajectory; do not pay for a redundant duplicate or count it as a new independent run. Cost estimates assume no such savings. Optional precision adds seeds 9032–9127 only at the first two fixed evaluation continuation contexts, yielding 128 streams there; it is separately costed and is not selected by observed success or disagreement.

E/J selectors instead intervene at every query and must complete their actual trajectories. An initial replay success is never counted as a rescued controller episode. True-physics continuation likewise needs complete repeated-replanning execution for any rescue claim. Reconstruct the U baseline history to action 50, execute its actual selected prefix, and start the privileged continuation at action 75, with the same remaining 125 actions. A success is a feasibility witness from that reached configuration and evidence about a different continuation policy; one physics seed does not estimate its success probability. If native success already occurred, record absorption without substituting a harder source. The realized-NGC physical search preserves the readout; the native-margin version changes that readout as a second controlled intervention. Retain finite-pool and finite-search qualifications for all privileged references. Profiling currently exercises only the native-margin recurrence with both costs instrumented; it does not reproduce either full-budget physical controller.

J is the native **terminal-margin** selector, not an oracle for the first-hit event. Diagnostic full-plan replays continue after a hit to measure the endpoint; actual controllers stop at the first native hit. Record whether any candidate reaches the goal during its executed prefix and whether J/P/E select it. A J failure despite an available earlier hit would diagnose this terminal convention; it would not establish the failure of native-event-aware physical planning. No success threshold or episode stop is changed.

The equal-transition H75 arm has 3,000 total sequence scores, including its final mean: 3,000 × 15 = 45,000 future latent transitions, versus 9,001 × 5 = 45,005 at H25. Allocate the 2,999 samples over the same 30 CEM iterations (29 populations of 100 and one of 99; elite count 10). Encoder/history overhead remains separately reported, so this is approximate transition matching, not exact CPU matching. This proposed arm is not executed in the profiling cycle.

**Finite-task boundary:** in the proposed full horizon/cadence controls, use H_t = min(H, 200−t), in five-action blocks. Thus the H75/r25 arm has six H75 queries, one H50 and one H25 if no earlier hit. Its equal-transition counterpart uses 3,000, 4,500 and 9,001 scores respectively. The r5 arm needs H20/H15/H10/H5 near the end. Verify this boundary handling before evaluation. The current frozen profiling contract instead keeps its declared H25 at every r5 query, including imagined steps beyond the final action budget; it measures that fixed-horizon implementation's cost, not a clean causal feedback effect at the task boundary. No existing profile or historical controller is retroactively relabelled as using horizon clipping. The cost projection deliberately retains full-horizon query costs and therefore does not assume savings from this future clipping.

## Statistical design

Use source-clustered paired intervals for controller contrasts, with the three seeds retained inside each source. Do not estimate power from the profiling case's zero empirical success variance. For orientation only, the paired binary approximation n≈(1.96+.84)²d/δ² gives about 105 independent sources to detect a 15-percentage-point effect when discordance d=.30; with 120 sources the approximate detectable effect ranges from 8 to 18 points as d ranges .10–.50. These are sensitivity calculations, not a power guarantee for clustered three-seed averages or the conditional cohort.

At a fixed continuation context, use exact binomial intervals and paired-seed differences. With 32 independent streams and zero successes, the one-sided 95% upper bound is approximately .089; simultaneous comparisons require wider bounds. Report uncertainty in finite-pool regret through simultaneous candidate intervals, not just a selected empirical maximum. The 32 estimation streams and 16 rescue-assessment streams have different roles. Development and evaluation contexts are reported separately; the four development sources never become prospective replication evidence. Source-level continuation evidence remains limited to four development and sixteen evaluation contexts; do not convert thousands of suffix runs into thousands of source replications.

With paired discordance .3, the same normal approximation gives a local 80%-power detectable difference of about .27 with 32 streams and .38 with 16. These counts support detection of large local effects, not a claim of ten-percentage-point precision at each state. Even the distribution-free four-candidate Hoeffding regret bound at n=32 is about .56. Report exact marginal and multiplicity-adjusted intervals, paired discordance, and fresh-assessment uncertainty. The optional fixed 128-stream subset improves local precision; it does not supply additional source replication. For family-wide claims, adjust across the predeclared contexts as well as candidates. Do not use a zero-width bootstrap interval as a certainty claim when observed outcomes are all identical.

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

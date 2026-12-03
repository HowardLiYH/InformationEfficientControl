# LGP4 contribution decision — retain the allocation question

**Do not claim a validated new algorithm. Retain U/G as principal baselines and UU/UG as fixed-budget references. Recommend a focused investigation of deployable allocation signals within the same planning question; do not implement an adaptive controller automatically.**

The fixed portfolio is mixed rather than a blanket failure: native success ties1/2, UG reaches pair97 at23 actions versus UU24 and U/G25, and its inspected initial pool contains7 hits versus UU5. Pair96 remains unresolved and UG trades lower terminal M for worse minimum M/path than UU. Two episodes cannot establish a reliable average advantage.

The depth supplement supplies substantive motivation independent of fixed-split efficacy. At development94, full guided search needs additional depth for its successful retained candidate; at development95, additional guided search improves the model objective while changing a hit to a non-hit. On prospective97, guided seed42 needs more depth, whereas seed43 succeeds with the shorter search. Thus depth, initialization and stochastic realization interact. These candidate observations are reproducible from stored records, not a cross-seed generalization result.

## One focused next question

Can information available to the deployed planner identify the physical value of additional search within a fixed budget, when predicted-score improvement and physical improvement can disagree?

Let h be current/goal images and executed observation/action history. Search p in {U,G} has independent distribution state theta_p and a dedicated random stream. The planner observes only history h, sampled action sequences, frozen-model predictions, NGC scores and search statistics, collected in information set F_t. No evaluator simulator state, native margin or future source action belongs to F_t. An allocation rule chooses the next search p_t as a function of F_t. Let S_t be the evaluated candidate set and let

    a_t = argmin_{a in S_t} J_hat_h(a).

Retain this same NGC selector. All sequence scoring, probes and final means count toward N_U+N_G+M=9001; prior inference time is separately measured. Physical candidate cost C_h(a) can be labeled by evaluator replays, but is unavailable for deployed allocation. The relevant diagnostic target is the change in physical quality after extra computation,

    Delta_p(F_t) = E[C_h(a_t) - C_h(a_after_extra_work_on_p) | F_t].

This conditional quantity is a research target, not an estimator supplied by LGP4 or an identification theorem. It can be negative even while the retained predicted score decreases. Actual native-success and first-hit outcomes remain the primary closed-loop validation; terminal-margin improvements alone are insufficient. A finite-pool regret label is not a global control-value certificate.

## Signals and closest solutions

Current best-score gaps, improvements per scored sequence and prior/search agreement are inexpensive and deployable. They are defensible candidates for predicting optimization progress, but **not established physical allocation signals**. LGP4 contains explicit counterexamples to interpreting any one of them as a guarantee. Covariance contraction and prediction errors on genuinely executed transitions are additional possible observable diagnostics; their physical allocation usefulness was not tested here. No candidate signal or threshold is fitted using these outcomes.

The closest established references are adaptive CE's progress-driven sampling, non-stochastic best-arm identification and classical multistart/algorithm portfolios. TD-MPC2's policy slots and POPLIN's initialized searches supply proposal mechanisms, not this benchmark's physical allocation certificate. Read [targeted verification](../../literature/LGP4_TARGETED_VERIFICATION.md) for exact inspected assumptions/source sections. Use existing allocation techniques first. An original mathematical or algorithmic contribution would require an explicit originality/correctness audit and evidence that these references leave a consequential limitation.

## Proposed evidence requirement and falsification

A bounded next investigation may test whether a predeclared deployable signal predicts the *incremental* physical benefit of additional work, rather than simply identifying the current lowest model cost. Separate already inspected development contexts from prospective validation; retain fixed total scoring and matched supervision. Protect an initial probe budget for both starts, count probing/final means, and compare against all four LGP4 references without tuning on evaluation outcomes. This is a proposed research contract for review, not authorization or implementation of a new rule.

Reject a particular signal/rule if it cannot distinguish productive depth from model-objective overoptimization on separated contexts, or if matched-budget actual control fails to improve after accounting for random restarts. Preserve that negative finding without treating it as proof that all adaptive allocation is impossible. Conversely, do not infer justification for a more elaborate allocator merely from context-dependent physical oracle labels: those labels must be linked to deployable information.

No evidence here establishes horizon length as the consequential bottleneck. Do not advance to stage6, reopen DAC scoring, tune portfolio ratios, or add unrelated methods. Return the completed LGP4 evidence for review, with the allocation research question preserved and its unresolved signal requirement explicit.

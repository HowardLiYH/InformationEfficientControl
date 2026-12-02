# Literature-guided options after DAC3

Date: 2026-12-02. Evidence base: completed DAC3 at `d233553492aad178f9d29ebcfc21cc01f1729ff4`. **Literature and source inspection only. No experiment, model fitting, simulator execution, algorithm change or new phase.**

The user's request is to learn from researchers facing similar difficulties before designing another improvement ourselves. This review recommends established reference methods and identifies where they differ from our implementation. It neither reopens DAC3 nor concludes that the broader research direction has failed.

## What needs improving in our implementation

The [completed evidence](DAC3/SCIENTIFIC_REPORT.md) establishes a negative result for one fitted configuration: all four controllers achieved 0/2 native successes, and all learned selectors had higher average physical candidate regret than NGC on each of the two source episodes. This small evaluation does not identify a unique cause.

Four implementation facts narrow the reading:

1. **The fit objective was squared error.** Relative fitting centered the targets and features; it did not optimize the downstream decision loss. The robust selector acted after fitting. Calling the selection rule regret-aware did not make its training objective decision-focused.
2. **The learned score only reranked 16 plans.** NGC generated the CEM search distribution. Our head could change the returned plan but could not redirect earlier search iterations toward a different region of action space.
3. **The supervised target was short-horizon terminal margin.** Native margin M measures current goal error, not remaining effort or an optimal cost-to-go. A temporarily larger margin could be necessary for a successful contact maneuver; that possibility is not established by our two episodes.
4. **Calibration and deployment contexts differed.** The nine calibration episodes supplied initial pools; deployed decisions visited later feedback-dependent states. Grouping by episode did not itself establish exchangeability or informative uncertainty.

No native hit appeared in the 55 distinct saved shortlists during their 25-action replays. This limits what an immediate-hit selector could achieve on those pools. It does **not** establish that useful progress was absent, that an oracle closed-loop controller would fail, or that the representation discarded necessary information. These distinctions prevent a premature move to a new encoder.

## Closest primary literature and what it actually supports

### TRM: closest frozen-world-model reference

[Trajectory Reachability Models, v3](https://arxiv.org/html/2605.22164v3) fits endpoint–goal scores and uses them within CEM, including hybrid scoring. Appendix G separates candidate availability from ranking. PushT offset-75 success rises from 16% to 22% for one task-supervised hybrid; this is not a matched NGC comparison. Its state-pair supervision differs from our within-pool action comparisons. The November 30 revision adds material beyond the v2 read during DAC3. **Priority:** examine this published search/readout integration before inventing another selector. Protocol and supervision differ; public implementation availability was not established in this review.

### SPO/SPO+: closest established training-objective alternative

[Smart “Predict, then Optimize”](https://arxiv.org/pdf/1710.08005v5) is the direct reference for replacing prediction-error training with decision-focused training. Exact mathematical scope and reading status are recorded in [LF-M1](../literature/MATHEMATICAL_PROVENANCE.md#lf-m1--spo-loss-properties). Author solver code was inspected. No local efficacy follows from that inspection.

### OWM/AWM: planning queries can differ from training data

[Closing the Train-Test Gap, v2](https://arxiv.org/html/2512.09929v2) compares planner-generated data aggregation (OWM) and adversarial predictor fine-tuning (AWM). OWM leaves reported PushT success at 76%; AWM reaches 92%, matching the reported CEM baseline. The gap metric concerns encoded outcomes, not native physical regret. AWM regularizes with perturbed inputs and retained targets; it does not obtain true simulator outcomes for every perturbed example. Both approaches update the predictor and primarily address gradient-based planning. They therefore motivate examining distribution shift, but do not validate an improvement over our frozen LeWM/NGC/CEM stack. The [official repository](https://github.com/qw3rtman/robust-world-model-planning/tree/c97ac5f6113347e5ecc93ffb01220c05d686748b) documents both methods; only its README was inspected.

### TD-MPC2: short predictions can be combined with longer-term value

[TD-MPC2](https://arxiv.org/pdf/2310.16828v2) combines predicted rewards with a terminal value and mixes policy-generated trajectories into planning. Those are concrete mechanisms for horizon and proposal limitations. They require learned value/policy/model components; a distance head is not automatically a value function. Its Appendix J uncertainty penalty is supplemental, with deterioration at the largest tested penalty—not a universal cure or a default main-result component. The [inspected planner](https://github.com/nicklashansen/tdmpc2/blob/332f19e4aba4bffe2dc736f45ea7f7bdc585903a/tdmpc2/tdmpc2.py) contains the terminal-value and policy-proposal mechanisms. Official training requirements include a GPU. This is a conditional longer-term reference, not a CPU-feasible replacement established for our setting.

### AD-WM: predictions should distinguish the consequences of actions

[AD-WM, v2](https://arxiv.org/html/2609.30264v2) trains predicted transitions to retain recoverable action information, with auxiliary action-recovery losses. This addresses weak counterfactual discrimination. Its reported hard Cube result improves strongly, but its PushT result is 92% versus the matched LeWM baseline's 94%. That evidence does not establish a PushT fix. It updates the latent predictor, unlike our frozen-head setup. It becomes relevant if evidence specifically implicates predicted action consequences; a poor learned cost head alone does not demonstrate that failure.

### COMs: selection can exploit errors in a learned objective

[Conservative Objective Models](https://proceedings.mlr.press/v139/trabucco21a/trabucco21a.pdf) penalizes overly optimistic predictions on optimizer-generated inputs while fitting observed outcomes. This is an established response to exploiting a learned proxy, rather than adding uncertainty after an ordinary fit. Its reward-maximization conventions require care when discussing costs. Proposition 1 concerns an expected bound under restrictive smoothness, model and distribution assumptions; it is not a simultaneous physical guarantee for arbitrary plans. Our CEM did not optimize the learned DAC3 head, so the relevant analogy is final selection among inaccurate scores, not evidence of head-driven CEM exploitation. The guarantee's supplementary proof was not independently checked.

### Conformal regret: useful uncertainty needs the right geometry and sampling premises

[Beyond Prediction Residuals, v1](https://arxiv.org/html/2611.11973v1) calibrates decision regret and uses SPO+ geometry for robust contextual linear optimization. Its Proposition 1 shows why exact SPO sublevel sets can yield degenerate refinement; a coverage statement alone does not guarantee a useful robust decision. Theorem 1 requires an independently fitted map and calibration/test exchangeability. These are not automatically satisfied by our policy-dependent later states. The paper supplies existing machinery to reuse if uncertainty remains the limiting issue; it does not explain away DAC3's inaccurate ranking or establish native closed-loop improvement.

## Which options deserve priority

These are **recommendations for scientific discussion**, not an authorized experimental contract. Rankings concern fit to our observed implementation, not demonstrated superiority on PushT.

| Priority | Reference to learn from | Relevant change relative to DAC3 | What remains unknown |
|---|---|---|---|
| 1 | TRM | How a learned readout interacts with the complete search process | Whether a faithful, affordable comparison with full NGC and our native protocol would improve decisions |
| 2 | SPO/SPO+ | How the same supervised head can be trained for selection quality | Whether the existing features/data support any useful decision boundary on new source episodes |
| Conditional | TD-MPC2 | What a genuine long-term value and informed proposal contribute | Whether short-horizon supervision or search coverage is the actual bottleneck, and whether new training resources are justified |
| Conditional | OWM/AWM and AD-WM | How to improve prediction at planner-relevant inputs | Whether the predictor, rather than the head or proposal, needs changing |
| Supporting | COMs and conformal regret | How to address selection errors and uncertainty with established methods | Whether uncertainty is informative enough to improve nominal choices under the deployment distribution |

My recommendation is to use **TRM as the closest world-model planning reference and SPO+ as the established learning-objective reference**. Treat them as separate comparisons before considering any combination. We should not create a composite architecture from every paper in this list.

The first substantive correction is conceptual: separate the quality of the proposals, the quality of their scores, and the way those scores are learned. Our current result does not show which change will work. It does show that another arbitrary adjustment to the same robust radius would have a weak evidential basis.

The CPU implications are also different. Replacing the loss of a small linear head is plausibly inexpensive, but has not been timed or fitted. Using a head throughout CEM would involve many more score evaluations than 16-plan reranking. Reproducing larger heads or updating world models requires a new resource assessment; no feasibility promise follows from paper-level performance. Existing storage and execution limits remain in force.

## Evidence boundaries for any later discussion

- Keep full NGC, action consistency, best retention and executed history as the strong reference. A paper's comparison with raw latent distance does not establish improvement over this reference.
- Keep native success and full closed-loop behavior separate from candidate regret, temporal proximity, latent loss and terminal distance. None is an interchangeable endpoint.
- Match offline physical supervision, source-episode separation and computation. Temporal labels, simulator-native labels and new policy interactions are different information budgets.
- Changing the score inside CEM also changes the visited queries. Performance cannot then be attributed to ranking alone, nor can old calibration coverage be carried over automatically.
- Preserve all negative results. No new theorem, novel loss, representation necessity or successful method is claimed by this review.

The [reading register](../literature/DAC_LITERATURE_READING_REGISTER.md) records exact versions, inspected sections, proof limits and source pins. Historical DAC3 reports retain their original version references. **No experiments have been started; no new scientific execution is authorized by these recommendations.**

[Administrative preservation check](DAC_LITERATURE_FOLLOWUP_INTEGRITY.json): 10,357 earlier tracked blobs unchanged; historical text retained in all seven updated indices; no changed algorithm, fitted artifact, result or scientific resource ledger.

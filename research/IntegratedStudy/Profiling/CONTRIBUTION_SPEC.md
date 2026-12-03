# Candidate scientific contribution and decisive comparisons

**Candidate, not established contribution:** an independently verified account of when terminal-cost ranking loses **policy-conditioned continuation value** in learned receding-horizon control, and whether correcting that particular ranking changes complete physical trajectories. The proposed study tests a causal decision mechanism, rather than introducing another score or allocator in advance.

The precise question is: at a fixed observation/contact history, remaining action budget and continuation controller, does the prefix preferred by the learned terminal objective have lower probability of completing the native task than another available prefix? If so, does a prospective intervention using that information improve subsequent repeated-replanning trajectories on fresh random streams?

## Estimand and falsifiable claims

Use the definitions in CONTINUATION_MATHEMATICS.md. Let C be the frozen finite set of executable prefixes and let π be the declared U or G continuation. The primary local effect is

\[
\Delta^\pi(y;a,b)=Q^\pi(y,a)-Q^\pi(y,b).
\]

The primary intervention effect is the fresh-stream success difference between the prefix selected from the estimation continuations and the actual baseline prefix, followed by the *same* π for the remaining native task. It is not an estimate of globally optimal control. It is also not the value of an oracle that intervenes at every later query.

| Claim to test | Required evidence | What would weaken or refute it |
|---|---|---|
| Terminal ranking loses substantial continuation value | Paired Q estimates distinguish prefixes at the same restored configuration; finite-pool uncertainty is reported | Scores disagree but Q differences remain small or unresolved; all observed successes/failures alone are insufficient |
| This loss has episode consequences | Independent assessment streams execute the chosen prefix and all subsequent replans to the native stop/budget | An estimation-set maximum fails to improve fresh-stream outcomes; an initial imagined or physical endpoint is not a rescue |
| Prediction is the consequential component | Repeated E selection changes complete outcomes compared with P on the same candidate protocol | Corrected endpoint encodings leave the failure; E still optimizes an imperfect latent readout |
| Immediate geometric cost is inadequate for recovery | J-favored prefixes have lower Q, and repeated J intervention fails where a supported continuation intervention helps | Native-margin selection or shorter-prefix established control resolves the observed failure |
| Lookahead matters beyond feedback/search capacity | Longer horizons help under explicit sequence/transition/episode accounting, with the shorter-prefix controls reported | Improvement is explained by more computation or more frequent observations; a horizon increase alone cannot isolate the cause |

These are coordinated tests of one explanation. Failure of one does not cancel every remaining test. Conversely, a flat continuation floor with wide intervals is not evidence for a new value learner, a representation deficit or physical impossibility.

## Mathematical contribution boundary

The terminal continuation identity, finite-pool perturbation bound, concentration statements and repeated-decision telescoping identity in this repository are established consequences. Classical rollout already explains how an accurate base-policy cost-to-go can improve a decision; classical MPC supplies stronger stability results under terminal assumptions that have not been verified here. Value equivalence already formalizes preservation of Bellman operators. Naming these ideas differently creates no new theorem.

The possible research contribution is the **experimentally supported choice of the relevant value and policy class**, a reproducible method for distinguishing its ranking errors from endpoint prediction/readout/search errors at later replans, and a correction that survives strong existing references. A theorem would require a further result beyond those established ingredients; none is promised or asserted by this profiling cycle.

For a later, separately authorized deployable method study, the first reference is a small terminal continuation estimator with frozen representation and declared remaining policy/budget, or a legitimate goal-conditioned reachability reference. Its input would be permitted observation/action history and the candidate prefix; privileged simulator state would be label-generation information only. It would require episode-separated training/calibration, correction for query-distribution changes, and an evaluation under the policy that actually continues. This document does **not** authorize that fitting or presume it will be necessary.

Conditioning on a base policy does not itself invalidate repeated rollout improvement: classical policy improvement can use exact Q of that base policy while executing a different improved policy. The substantive obstacles here are approximate values, a restricted candidate pool, retention of the base-policy action, and errors at the configurations visited by the changed controller. Therefore a first established rollout reference should preserve the base candidate and keep its generation contract explicit. A good offline estimate on the old policy's queries is not a guarantee for a score optimized inside CEM or used repeatedly on new states. The present one-decision/fixed-continuation assessment deliberately avoids claiming that stronger guarantee.

## Closest established alternatives

1. **Classical rollout / terminal-value MPC:** already evaluates decisions by a specified continuation. Reuse it and preserve its assumptions instead of claiming generic rollout improvement.
2. **NGC / directed reachability / SoRB:** geometric graph attachment and a policy-conditioned goal-reaching graph represent different information. The current NGC graph is available; the learned policy/value required for faithful SoRB is not. A graph waypoint experiment must name its information and control semantics.
3. **StopTheDream:** if its labels represent candidate-prefix execution followed by a fixed continuation, it already targets Q. The unread label-generation protocol prevents an originality judgment. A success head alone is not a defensible contribution.
4. **The Planning Limits of Latent World Models and related attribution work:** horizon changes, frequent replanning and privileged expert subgoals already appear in the literature. The contribution cannot merely repeat those controls under new labels.
5. **The unresolved Haoran Li workshop manuscript:** may overlap the attribution study itself. Its title is not sufficient evidence either of novelty or duplication. Obtain the primary manuscript before promoting a paper claim.

## Selection decision after the proposed study

Retain a continuation-aware intervention only if the evidence identifies a consequential ranking loss, fresh-stream trajectories support its physical consequence, and the proposed deployable information can address it with an explicit supervision/computation contract. Compare against established terminal-value/reachability methods before claiming a methodological advance.

If existing cadence, graph or terminal-cost controls explain the failures, the study should report that result and preserve the validated attribution infrastructure. If the remaining uncertainty is statistical, name the missing precision and its cost. If all inspected candidate prefixes have low value under both U and G, distinguish limited candidate support from weakness of the continuation policies; do not call that a representation impossibility result. These conclusions keep the doctoral question coherent without requiring every pilot mechanism to succeed.

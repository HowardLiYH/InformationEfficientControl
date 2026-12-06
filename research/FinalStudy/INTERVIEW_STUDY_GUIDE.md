# From an image prediction to a physical decision

## Start with one push

Imagine two candidate sequences that place the block equally close to its goal. One leaves the pusher on the useful contact face. The other leaves it on the opposite side. Comparing their last images answers a geometric question. Asking whether the controller can finish from each resulting configuration answers a decision question. These become different experimental targets as soon as the robot observes again.

**Which state is fixed?** The evaluator restores the same contact state, goal, elapsed time and executed image/action history. The policy receives its permitted observations. Elapsed time matters because the same pose with only five actions remaining may have a different chance of success. The exact physical state matters for a faithful counterfactual even though the deployable policy cannot see it.

**Where does probability come from?** For a given context and prefix, physics and the prefix are fixed. CEM draws candidate sequences when the controller replans. Under a law for the suffix random stream, let X equal one if the first native hit occurs by action 200. Then Q equals E[X]. For a Bernoulli outcome E[X] = 1 Pr(X=1) + 0 Pr(X=0), hence Q is a completion probability. The 16 seeds estimate this probability conditional on a particular policy. A deterministic list of pseudorandom seeds needs the independent-stream idealization to support an exact binomial interval.

**Why does a prefix hit simplify the problem?** Condition on whether a hit occurs before the fixed prefix ends. On a hit, future success is certain for this event. Otherwise take the expectation of the remaining policy's value given the state reached. The weighted sum is the identity in the manuscript. If two labels yield the same effective commands, the restored state and future policy inputs agree under a common suffix seed. The paired difference is then exactly zero even when both individual values are uncertain.

## Reconstruct the principal number

1. Lock all 24 source reservations. Four reference trajectories had already succeeded before the intervention. The active cohort contains 20 fixed contexts.
2. Use only estimation seeds to choose a prefix in U/G/E/J order on ties. E and J require evaluator-only simulation. Preserve all 16 unchanged choices in the effect of applying this decision rule.
3. At source 10422 the selected E prefix finished on 11 of 16 fresh streams, versus one for the U prefix. The paired difference is (11−1)/16 = 0.625. This is evidence on one physical context.
4. The other changed sources contributed +7, −1 and +5 net hits. Sum the four contributions, divide by 16 streams per context, then divide by 20 equally weighted active sources. The result is 21/(16×20) = 0.065625. Equal denominators make the pooled arithmetic match the average of paired source means. Equal arithmetic does not make the 320 rows independent sources.
5. Reinsert the four absorbed contexts only for the scheduled-intervention estimand. A controller that has already succeeded receives no intervention. The difference over the original schedule is 21/(16×24) = 0.0546875.

## Regret and uncertainty, one step at a time

The four labelled choices have at most four physically distinct prefixes. Let p_a denote the true completion probability for each. If the baseline is u, finite-pool regret is max_a p_a − p_u. It is nonnegative since u is present. It concerns only the labelled value-tested prefixes and the same subsequent policy. Maximizing over the whole 16-plan replay bank, over unconstrained trajectories, or over suffix controllers would answer different questions.

To see why estimation can exaggerate available gain, imagine two independent fair candidates with one trial each. The larger of the two observed hit indicators is zero only if both fail. Its expectation is 1−(1/2)²=3/4, while the maximum true success probability is 1/2. Shared randomness changes the numerical example but not the general convexity inequality. Conditioning on a winner and then using the very same observations rewards favorable noise. This is why an independent execution bank is central.

For zero successes in 16 trials, an ordinary two-sided 95% interval has upper endpoint 1−0.025^(1/16)≈0.206. The one-sided 95% value is about 0.171. Widening an interval for many simultaneous comparisons changes the tail probability again. If L_a≤p_a≤U_a holds simultaneously, then p_a−p_u lies between L_a−U_u and U_a−L_u. Take the maximum over alternatives, retaining zero for the self-comparison. Average across configurations only after applying the correct within-context bounds.

For the fresh effect, condition on all values used to select the prefix. There are at most two uncertain probabilities per active context. Allocate 0.05/(2×20) per marginal interval, then combine opposite endpoints. The conservative 95% interval [−6.26,+14.36] percentage points allows uncertainty across suffix streams in this finite cohort. The source bootstrap resamples complete source rows and produces [−0.31,+15.00] points conditional on the fixed seeds. These methods answer different questions. A simple pooled binomial or McNemar test on all 320 pairs would understate source clustering.

## Questions a supervisor might ask

**1. Did the latent world model fail?** In specific contexts its returned action left less empirically measured recoverability than an available alternative under the same suffix policy. The design cannot establish that the encoder lost information, that all terminal rankings fail, or even that the expected active-cohort gain has a known positive sign.

**2. Did the single-decision rescue persist after subsequent replanning?** Yes on three changed contexts in the fresh bank, with +10, +7 and +5 net hits. The fourth produced −1. The overall gain was 6.56 points. An initially favorable estimated gap is not itself a trajectory-level rescue.

**3. Why not just look at how many original U episodes failed?** A failure gives no alternative action from the same context. The experiment needs a common restored physical state, a frozen pool and common suffix inputs. Otherwise it confounds state visitation, action selection, stochastic search and controller strength.

**4. Could the apparent gains reflect favorable source selection?** The 24 source reservations were fixed before evaluation and ended early only for native success. The active target conditions on reaching action 50 under U/442. Reporting both 20 and 24 denominators makes this selection explicit. The resulting cases still form a narrow slice of the physical state distribution.

**5. Did more source coverage help?** Broad U/G comparisons use 120 distinct source episodes and two fixed seeds. G won 41 discordant source–seed comparisons and lost 12; its paired advantage was 12.08 points. The broad reference set cannot increase the denominator for continuation values observed on 20 active contexts.

**6. Would perfect predictions solve the problem?** Realized NGC evaluates the same readout on real outcomes. Repeated E control hit in 3/16 compared with 4/16 for matched U. FE searches exact physics with encoded endpoint scoring and can still miss the goal. Perfect dynamics give no guarantee for an unsuitable objective or finite search.

**7. Why not conclude FN is better than U?** Exact physical search is privileged, energetically more expensive, and compared on selected sources and seeds. Four FN-only and one U-only matched hits supply constructive witnesses. They are too sparse for a precise general recovery-frequency claim. A matched witness is stronger evidence of possibility than a failed trial is of impossibility.

**8. Is guidance a new contribution?** No. PRISM introduced the goal-conditioned prior. Our G adaptation retained the established NGC score and measured performance on our source contract. The larger number of G successes is an empirical result about this evaluation.

**9. Which mechanism would you fix next?** The data do not isolate a unique one. An observable estimator of bounded-time success conditional on the remaining planner would be worth studying only with matched supervision, breadth and fresh assessment. Other possibilities include a stronger suffix policy or improved candidate availability. These are future questions.

**10. Does MPC theory already answer your question?** It supplies rollout and terminal-value principles under assumptions on a model, continuation policy, invariant set or cost decrease. The empirical question is whether this particular terminal surrogate orders physical prefixes in the same way as later success under a particular sampled planner. An MPC stability proof cannot supply that ordering from these observations.

**11. What did the resource amendment change?** It cut the primary FN/FE job schedule from 80 to 32 after launch, preserving the preselected sources and deterministic seed retention. Five completed excluded jobs remain supplemental. An excluded partial and 42 unstarted jobs are visible. Frequency estimates for the physical controllers lost precision; their outcomes did not select the retained cases.

**12. Could the simulator results transfer to a robot?** The experiment verifies a simulator-level mechanism on a frozen checkpoint and a particular distribution of contacts. Real friction, sensing, control latency and training exposure may change the ranking and the attainable set. No hardware transfer was measured.

**13. What is the difference between learning allocation and planning computation allocation?** The earlier Learning Allocation study distinguished nominal capacity from realized and retained competence. Here we apply its insistence on functional tests and independent validation. The allocator experiments concerned how many search evaluations to spend on each proposal, while the principal continuation study concerns the value left after acting. None requires a mixture-of-experts architecture.

**14. What would falsify a strong reading of the study?** A claim of universally reliable latent ranking is already inconsistent with observed physical alternatives under matched execution. A claim that our selector reliably improves average success would require precision across new source and seed banks. The current intervals permit zero, and a supervisor should reject any wording implying an established deployable improvement.

**15. Where does information efficiency enter?** Only a subset of candidate pairs justifies expensive continuation measurement. The study quantifies the cost and consequence of obtaining that privileged information. It does not establish an optimal data-acquisition policy. The earlier result that one informative exact transition can identify a single unknown actuator shows why a claim about learning efficiency must specify what is unknown and which observations are available.

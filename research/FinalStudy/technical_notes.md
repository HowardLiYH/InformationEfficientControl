# Speaker notes for the technical talk

Planned duration 28.3 minutes. Times include walking through figures and calculations.


## 1. The decision after the prediction (1.0 min)

Open with a physical decision: if a push puts the block closer to the pictured goal but leaves the robot on the wrong side, would you execute it? The answer depends on the robot that must finish. I studied that distinction with a frozen world model, using the simulator only to evaluate interventions. The study ends with a heterogeneous result; three contexts improve under independent assessment and one worsens.

Ask the listener to imagine two visually similar block placements. Draw the pusher on opposite sides. Even with equal position and angle errors, the next contact can change dramatically. This drawing is intuition, not a claim about a specific experimental frame.


## 2. What the planner can see (1.6 min)

Explain how the first imagined trajectory ceases to be the actual future once new observations arrive. U initializes search without a prior. G seeds the mean with a pretrained goal-conditioned policy. Both use identical action transformations, retained-best selection and NGC readout. The proposed diagnostic changes an executable prefix once; it gives the suffix planner no access to future observations.

Sketch the frozen encoder, predictor, search and action return. Draw a vertical line between the deployed controller and our evaluator. On the evaluator side put exact physical restoration, realized future encodings and the goal margin. On the deployment side put past images, actions, graph and proposed sequence. If asked about cost, distinguish the 9,001 sequence evaluations from native physics execution.


## 3. Six quantities at one decision (1.6 min)

A predicted endpoint can be wrong while its ranking is correct. An exact endpoint can be ranked poorly by the task readout. Even a correct physical margin only describes the end of a candidate. Define the native hit using joint position and orientation requirements. A path can cross the goal before its endpoint. This is why the first-hit label matters for the engineering definition as well as for the mathematics.

Point to the difference between time of first hit and the last frame. Give an example with an early hit followed by motion away from the target. Then use two suffix policies to illustrate why the same endpoint can receive different continuation values. Add that H50 predictions and a trajectory replanned after 25 actions have different futures.


## 4. Define what it means to recover (2.1 min)

Read this as a conditional probability. The randomness is in the planner's sampling rather than injected physical noise. If success occurs during the prefix, every suffix receives credit. Otherwise the state and the controller at the end of the prefix decide the remaining probability. A privileged successful suffix gives a witness that this particular configuration can recover in the simulator. A failed suffix provides much less information.

Derive the identity on a board: success during prefix or survival of prefix followed by later success. These are disjoint. Taking the expectation gives the hitting probability. For intuition, if an already fixed prefix hits deterministically, the value is one for every suffix seed. Otherwise the continuation controller must still solve the task.


## 5. Two banks answer different questions (2.2 min)

At action 50 restore the reference U trajectory including the contact and observation history. E chooses the lowest realized encoded score, J the lowest terminal native margin. They are evaluator-only. If two actions are identical after transformation they share a trajectory. Ties go to U, G, E, then J. Fresh assessment executes the prescribed prefix physically, then U observes and replans through success or deadline. It tests a decision, not a cached terminal prediction.

Draw U/G/E/J as four columns above a 16-row seed matrix. Cross out a physically identical column. Circle the largest estimation count, applying U first on ties. Draw a second matrix with just the chosen prefix and U, using completely different seed indices. The selected prefix can alter the entire subsequent physical trajectory.


## 6. Why the empirical maximum is optimistic (1.7 min)

This follows from convexity, or from the pointwise fact that a maximum is at least any component. Taking expectations and then maximizing the right side gives the inequality without assuming independent candidates. Conditional on the estimation bank the choice is fixed. Fresh paired assessment now targets the chance of completion for that choice relative to U. It still has Monte Carlo variation.

Use two equally good fair coins with one observation each. The maximum observed success is one unless both are zero, giving expectation 0.75 for a true value of 0.5. With identical coins driven by perfectly shared draws the bias can disappear. This illustrates why our inequality is weak and why we do not simply subtract a universal optimism penalty.


## 7. Most decisions stayed the same (1.8 min)

Walk the audience down the four changed decisions. The changes give ten, seven, minus one, and five net hits. The 16 unchanged choices remain in the denominator because this is the effect of applying the specified selector to the whole cohort. Thirteen active contexts had tied empirical maxima; some had multiple different actions with zero observed hits. Neither a tie nor zero hits proves equal physical value. Source 13660 completes in the chosen prefix. At 10422 and 12224 both choices still need a suffix: these two gains genuinely survived subsequent planning.

Have the listener calculate 10+7-1+5. Then divide by 20 times 16. If we divided by four changed sources we would answer a different post-selection question. Compare the 16 unchanged decisions with a hypothetical unknown action that happened to fail 16 times; the former has a known zero contrast, the latter an uncertain absolute probability.


## 8. Fresh gains concentrate in three sources (2.0 min)

The orange squares show selection-bank gains and the circles show fresh differences. The overall fresh effect is 6.56 percentage points. The simultaneous finite-cohort interval spans minus 6.26 to plus 14.36. The two banks happened to give similar means, but this does not remove selection bias as a design issue. The results support case-level evidence of misranking and do not pin down the sign of the expected average effect.

Orient the listener to the zero line and all 20 source IDs. Discuss the case choosing E with 11 versus one fresh success. Then discuss J with zero versus one, and why one negative observation does not establish the true harm on that source. The figures are paired physical completions, not latent-loss units.


## 9. Two uncertainty questions (2.0 min)

For each changed decision, invert two binomial intervals at a family-adjusted level. Difference opposite endpoints, then average paired source bounds. Identical actions cancel exactly. This protects against unknown cross-source dependence induced by shared streams. Resampling entire sources instead asks how the observed result would vary across exchangeable sources conditional on these same seeds. Neither interpretation certifies a new task distribution.

For a zero count with 16 streams, evaluate the two-sided marginal upper endpoint at about 0.206. Explain why many simultaneous comparisons widen it. Contrast that with the exactly zero change for identical prefixes. The fact that 22 discordant paired runs favor the chosen action does not license treating 320 observations as 320 independent sources.


## 10. A broader test of proposal guidance (1.9 min)

U reached the goal in 48 of 240 episodes; G reached it in 77. Across the two fixed seeds the 12.08-point gain has a source-bootstrap interval of 5.83 to 18.33 points. The CDF includes failures at every time. Conditional first-hit medians among successes alone are misleading here because G succeeds on a different set. Prior fitting or model-training exposure prevents calling these independent training holdouts.

Walk from 41 G-only and 12 U-only successes to the difference 29/240. Explain that a source gets equal weight with both its seeds retained. Published and extended strata are kept during the bootstrap. The majority of reserved sources belong to the original prior-fitting range. More useful candidate proposals and better success under G are compatible with terminal misranking in some U contexts.


## 11. Exact endpoints have limited explanatory power (1.8 min)

The 87 comparisons are correlated and rely on noisy estimates. They are a diagnostic, not an inferential sample of 87 tasks. Across complete replay pools, the median rank correlation between predicted and realized NGC was 0.631. Thus correlated immediate scores can coexist with poor evidence of continuation alignment. We have no representation-sufficiency test that would prove the encoder discarded the relevant information.

Compare a 0.631 median within-source ranking correlation for two endpoint scores with roughly balanced empirical ordering on the much smaller set against continuation. They do not estimate the same thing. The first uses full sampled pools, the latter only unique value-tested prefixes. Tied estimated values and restricted pools can make a strong underlying relationship hard to detect.


## 12. Recovery depends on the suffix controller (2.1 min)

The units here are distinct matched prefix trajectories. FN and FE share some but not all sources; their aggregate rates cannot be directly ranked. The focused post-launch amendment cut 80 physical controller jobs to 32 while retaining the assigned sources. That lets us identify concrete recovery witnesses, but it limits precision for their frequency. Neither failure under U nor failure under FN proves physical impossibility.

Work through FE at source 13091. Every tested prefix had zero U estimation successes there, yet FE provides a matched witness. This establishes feasibility with a stronger controller. It does not show an observable deployed signal, a gain from uncertainty modelling, or the optimal value. Small numbers and the exact objectives belong beside every result.


## 13. Longer lookahead and faster feedback (2.0 min)

Each comparison uses the same eight sources and two seeds. The full shorter-prefix controller spent about 335 thousand scores per episode, versus roughly 70 thousand when capped. A fixed per-query budget is different from fixed episode computation. Horizon changes search dimensionality, truncation near the deadline and model depth together. These experiments weaken an isolated monotonic-horizon story and motivate treating cadence and compute as coupled.

Compare 9/16 full short-feedback outcomes with 5/16 capped outcomes. These arms change the distribution of later queries. Discuss why a higher solve count and more expensive queries may both be true. Then compare H50 and H75, and the budgeted H75 result; informal comparisons across arms do not establish a general horizon optimum.


## 14. What earlier approaches already establish (1.7 min)

Explain the strongest competing explanation first: an existing terminal-cost or success-value idea could already motivate the experiment. The contribution here lies in the measurement design and actual counts rather than ownership of that idea. The StopTheDream author discussion documents candidate success supervision and bounded extra search; the exact training-label suffix is unresolved. Avoid claiming priority over that manuscript or the unresolved workshop attribution paper.

Contrast geometric and value-based edges on a directed contact task. In SoRB a learned policy grounds the distance estimate. A waypoint obtained from our geometric graph is cheaper to specify but its distance has no verified interpretation as a hit probability. Explain why a classical MPC theorem would require a terminal invariant set and decrease condition.


## 15. What pressure tests change the conclusion? (1.5 min)

Ask whether the study would still matter if the expected average effect were zero. Yes: it identifies concrete states where the terminal decision and restored physical outcomes disagree and quantifies the evidence against broad generalization. For a paper, provide all source rows, prespecified comparisons and the exact post-launch disclosure. For the next question, look for an observable signal at a state where the discrepancy actually matters.

Invite an interviewer to challenge the unit of replication, the exposure ledger, or the consequence of removing privileged repetitions. Answer each using the design, and name the specific evidence that would change your interpretation. Keep future methodological ideas explicitly separate from completed evidence.


## 16. What belongs to this study (1.3 min)

Close by distinguishing personal research decisions from inherited techniques. I revised the hypothesis when allocation pilots showed little exploitable signal. I fixed a policy, restoration history and seed split so that a decision could be falsified. I retained a source where the intervention hurt. Independent validation of an observable continuation estimator on another task would be interesting future work; the present evidence cannot promise that such a method will generalize.

Conclude with the three levels of evidence: a paired observed physical result, an estimate of the expected effect under fresh seeds, and a claim about an unseen task distribution. Only the first is observed without a statistical model. Emphasize that the central scientific choice was to keep these three levels separate.

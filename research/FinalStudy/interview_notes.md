# Speaker notes for the interview talk

Planned duration 11.6 minutes. Times include walking through figures and calculations.


## 1. The decision after the prediction (0.8 min)

Open with a physical decision: if a push puts the block closer to the pictured goal but leaves the robot on the wrong side, would you execute it? The answer depends on the robot that must finish. I studied that distinction with a frozen world model, using the simulator only to evaluate interventions. The study ends with a heterogeneous result; three contexts improve under independent assessment and one worsens.

Ask the listener to imagine two visually similar block placements.


## 2. What the planner can see (1.3 min)

Explain how the first imagined trajectory ceases to be the actual future once new observations arrive. U initializes search without a prior. G seeds the mean with a pretrained goal-conditioned policy. Both use identical action transformations, retained-best selection and NGC readout. The proposed diagnostic changes an executable prefix once; it gives the suffix planner no access to future observations.

Sketch the frozen encoder, predictor, search and action return.


## 3. Define what it means to recover (1.4 min)

Read this as a conditional probability. The randomness is in the planner's sampling rather than injected physical noise. If success occurs during the prefix, every suffix receives credit. Otherwise the state and the controller at the end of the prefix decide the remaining probability. A privileged successful suffix gives a witness that this particular configuration can recover in the simulator. A failed suffix provides much less information.

Derive the identity on a board: success during prefix or survival of prefix followed by later success.


## 4. Two banks answer different questions (1.6 min)

At action 50 restore the reference U trajectory including the contact and observation history. E chooses the lowest realized encoded score, J the lowest terminal native margin. They are evaluator-only. If two actions are identical after transformation they share a trajectory. Ties go to U, G, E, then J. Fresh assessment executes the prescribed prefix physically, then U observes and replans through success or deadline. It tests a decision, not a cached terminal prediction.

Draw U/G/E/J as four columns above a 16-row seed matrix.


## 5. Most decisions stayed the same (1.4 min)

Walk the audience down the four changed decisions. The changes give ten, seven, minus one, and five net hits. The 16 unchanged choices remain in the denominator because this is the effect of applying the specified selector to the whole cohort. Thirteen active contexts had tied empirical maxima; some had multiple different actions with zero observed hits. Neither a tie nor zero hits proves equal physical value. Source 13660 completes in the chosen prefix. At 10422 and 12224 both choices still need a suffix: these two gains genuinely survived subsequent planning.

Have the listener calculate 10+7-1+5.


## 6. Fresh gains concentrate in three sources (1.6 min)

The orange squares show selection-bank gains and the circles show fresh differences. The overall fresh effect is 6.56 percentage points. The simultaneous finite-cohort interval spans minus 6.26 to plus 14.36. The two banks happened to give similar means, but this does not remove selection bias as a design issue. The results support case-level evidence of misranking and do not pin down the sign of the expected average effect.

Orient the listener to the zero line and all 20 source IDs.


## 7. A broader test of proposal guidance (1.3 min)

U reached the goal in 48 of 240 episodes; G reached it in 77. Across the two fixed seeds the 12.08-point gain has a source-bootstrap interval of 5.83 to 18.33 points. The CDF includes failures at every time. Conditional first-hit medians among successes alone are misleading here because G succeeds on a different set. Prior fitting or model-training exposure prevents calling these independent training holdouts.

Walk from 41 G-only and 12 U-only successes to the difference 29/240.


## 8. Recovery depends on the suffix controller (1.2 min)

The units here are distinct matched prefix trajectories. FN and FE share some but not all sources; their aggregate rates cannot be directly ranked. The focused post-launch amendment cut 80 physical controller jobs to 32 while retaining the assigned sources. That lets us identify concrete recovery witnesses, but it limits precision for their frequency. Neither failure under U nor failure under FN proves physical impossibility.

Work through FE at source 13091.


## 9. What belongs to this study (1.1 min)

Close by distinguishing personal research decisions from inherited techniques. I revised the hypothesis when allocation pilots showed little exploitable signal. I fixed a policy, restoration history and seed split so that a decision could be falsified. I retained a source where the intervention hurt. Independent validation of an observable continuation estimator on another task would be interesting future work; the present evidence cannot promise that such a method will generalize.

Conclude with the three levels of evidence: a paired observed physical result, an estimate of the expected effect under fresh seeds, and a claim about an unseen task distribution.

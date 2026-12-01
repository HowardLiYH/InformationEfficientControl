# R1 novelty assessment

**Decision: no defensible original theorem or algorithm gap established by this review.** This is a bounded conclusion about the present evidence, not a claim that the field is solved.

The broad direction remains scientifically meaningful and aligned with the doctoral proposal: control-oriented world models should retain information that supports physical decisions while representing uncertainty and respecting constraints. That alignment does not establish novelty.

The strongest disconfirming evidence is mathematical:

- Informativity already distinguishes complete identification from sufficient data for stabilization and satisfactory control, including noisy-data certificates.
- Bombois already minimizes identification cost subject to a control-quality requirement.
- TOPLE already derives task-specific information geometry and local statistical limits.
- Active Informativity already designs inputs to improve noisy-data control certificates.
- Safe Learning, adaptive/dual MPC, finite-hypothesis stopping, Bayesian stopping and shortest-experiment work already answer important portions of the safety/acquisition/stopping question.

The [prior-art matrix](../literature/PRIOR_ART_MATRIX.md) assigns every considered contribution one of the requested classifications. Current classification counts are conceptual, not a novelty score: several claims are already established or equivalent reformulations; a joint physical contract is partially addressed but insufficiently grounded. No claim is promoted as a verified new contribution. No plausible gap is elevated merely because all desired assumptions do not appear together in one inspected paper.

## Recommendation and ranking

There is only one retained study question, S1 in [REVISED_OPEN_QUESTIONS](REVISED_OPEN_QUESTIONS.md). It is not ranked against invented alternatives.

| Criterion | Assessment |
|---|---|
| Genuine unresolved need | Broad motivation credible; exact application limitation unestablished |
| Distinctiveness | Currently weak/undetermined because of close informativity, OED and stopping prior art |
| Mathematical depth | Potentially substantial; correct-answer sets, safe reachability and finite-confidence termination interact |
| Doctoral alignment | Strong thematic alignment with uncertainty-aware control-oriented models |
| Tractability/CPU | Elementary LTI fixtures feasible; full proposed result and experiment not demonstrated tractable |
| Independent validation | Possible after source-complete reproduction and an externally motivated application contract; not yet realized |

**Principal recommendation:** continue the selected specialization through mathematical reproduction of informativity and scientific/supervisor review. Do not initiate an original method-development phase. The TOPLE numerical reproduction remains a proposal with missing settings, not an executed or fully specified experiment.

## What R1 does and does not establish

Established mathematics is attributed to its source. Educational derivations and arithmetic fixtures are labeled separately. No published experiment is claimed reproduced. No theorem is claimed independently verified merely because its statement was read. The proof dependencies and two Lu–Cannon audit questions remain visible. The reader's personal understanding is not asserted on their behalf.

The five historical projects remain concluded; their stopping decisions are evidence of the importance of strong classical baselines, not a universal theorem against learning-based control.

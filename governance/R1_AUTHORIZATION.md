# Information-Efficient Learning and Control — Foundational Research Phase R1

## Scientific positioning

We have completed Learning Allocation, the four A–D feasibility investigations, and the Joint Research Review and Application-Driven Problem Discovery report.

Preserve all existing repositories and stopping decisions.

Select Q1, constrained information acquisition for control, as our principal study direction. This is a research specialization and learning objective, not an established novelty claim or authorization for new method development.

## Objective

Build a rigorous mathematical and computational understanding of information-efficient system identification, task-optimal experiment design and constrained adaptive control.

The purpose is to develop sufficient domain expertise to identify a precise, consequential research question rather than automatically generating another proposed algorithm.

## Task 1 — Close reading of foundational literature

Study the following primary papers:

1. Bombois et al. (2006), Least Costly Identification Experiment for Control.
   https://doi.org/10.1016/j.automatica.2006.05.016

2. Wagenmaker, Simchowitz and Jamieson (2021), Task-Optimal Exploration in Linear Dynamical Systems.
   https://proceedings.mlr.press/v139/wagenmaker21a.html

3. Lu and Cannon (2023), Robust Adaptive Model Predictive Control with Persistent Excitation Conditions.
   https://doi.org/10.1016/j.automatica.2023.110959

For each paper, explain the problem from first principles, define every mathematical object, derive the central equations and identify the exact assumptions and conclusions of the principal theorems.

Distinguish what has been fully read and understood from abstract-only or incomplete inspection. Do not invent missing proofs.

## Task 2 — Mathematical foundations

Prepare detailed, self-contained mathematical notes on:

- Closed-loop identifiability.
- Persistent excitation.
- Least squares and recursive least squares.
- Information matrices and estimator uncertainty.
- Optimal experiment design.
- Task-weighted information geometry.
- Finite-horizon LQR and controller sensitivity.
- Robust and constrained MPC.
- Sequential stopping and confidence guarantees.

Derive the results carefully, with explicit assumptions and small numerical examples.

In particular, distinguish complete parameter identification from identification sufficient for a specified control task.

Study observationally indistinguishable plants that admit either overlapping or incompatible sets of acceptable controllers. Explain when passive observation can suffice and when additional information is necessary.

Do not characterize established mathematical identities or standard impossibility arguments as original theorems.

## Task 3 — Numerical reproduction proposal

Identify one tractable published numerical experiment, preferably from the TOPLE paper or its supplement.

Determine whether its original implementation is available, document the exact experimental specification and assess reproducibility on CPU.

Prepare a minimal reproduction plan with analytical fixtures, source requirements, classical baselines, expected outputs and resource measurements.

If the original experimental specification is incomplete, disclose the limitation and distinguish faithful reproduction from an independently constructed demonstration.

Do not initiate a full reproduction experiment without separate approval.

## Task 4 — Focused research opportunity assessment

After understanding the literature, identify at most two specific unresolved mathematical questions that follow naturally from the established results.

For each question:

- State its exact formulation.
- Identify the closest theorem or method.
- Explain precisely which assumption or conclusion would need to change.
- Establish why that change is scientifically meaningful.
- Identify possible proof techniques and counterexamples.
- Explain what would falsify the proposed contribution.
- State whether additional application evidence or supervisor input is necessary.

Do not force a novelty claim if no defensible gap emerges.

## Deliverables

Produce:

- FOUNDATIONS.md
- PAPER_STUDY.md
- THEOREM_AND_ASSUMPTION_MATRIX.md
- REPRODUCTION_PLAN.md
- OPEN_QUESTIONS.md
- decision.md

The materials must also be suitable for the researcher to study personally and understand without relying on Codex.

## Authorization boundary

Authorize literature reading, mathematical derivation, analytical calculations and small mathematical verification fixtures only.

Proposed CPU ceiling: 600 seconds, one numerical thread and at most one scientific worker. No GPU or paid resources.

No new candidate algorithm, broad benchmark campaign, learner training, A–D continuation or modification of historical evidence is authorized.

Return the foundational study and reproduction proposal for scientific review. Stop before R2 execution.

The objective is understanding and scientific problem formation, not maximizing the number of implemented mechanisms or producing a premature paper.
# R1 Amendment — Contemporary Literature and Theorem-Level Novelty Audit

Before finalizing any proposed original theorem, algorithm or research question for InformationEfficientControl, conduct a focused review of contemporary research through the current date.

The purpose is to establish whether our proposed questions have already been answered, identify the strongest existing mathematical frameworks, and determine what knowledge we must acquire before attempting original research.

## 1. Preserve the existing research direction

Our principal study direction remains information-efficient system identification and constrained learning-based control.

Do not reopen Learning Allocation or Options A–D. Do not initiate another broad algorithm-development program.

Continue the foundational mathematics work, but distinguish learning established mathematics from claiming new mathematical contributions.

## 2. Add data informativity as a foundational research area

Read:

- Data Informativity: A New Perspective on Data-Driven Analysis and Control (2020): https://arxiv.org/abs/1908.00468
- The Informativity Approach to Data-Driven Analysis and Control (2023): https://arxiv.org/abs/2302.10488
- Data-Based Linear Systems and Control Theory (2025): https://henkvanwaarde.github.io/dblsct

Investigate necessary and sufficient data-informativity conditions, data-consistent system sets, stabilization, optimal control, noisy-data guarantees and the distinction between system identification and controller synthesis.

## 3. Mandatory contemporary literature

Include the following publications in the targeted review:

1. Active Informativity: Online Input Design for Data-Driven Control (2026): https://arxiv.org/abs/2609.37683

2. High Effort, Low Gain: Fundamental Limits of Active Learning for Linear Dynamical Systems (AISTATS 2026): https://proceedings.mlr.press/v300/chatzikiriakos26a.html

3. Safely Learning Dynamical Systems (FoCM 2026): https://arxiv.org/abs/2305.12284

4. Adaptive Experiment Design for Nonlinear System Identification With Operational Constraints (IEEE SPL, 2026): https://doi.org/10.1109/LSP.2025.3639512

5. Dual MPC for Active Learning of Nonparametric Uncertainties (2026): https://doi.org/10.1016/j.ejcon.2026.101577

6. Dual Model Predictive Control through Sampling-Based Belief Propagation (2026 preprint): https://arxiv.org/abs/2611.11088

7. Optimal Stopping for Sequential Bayesian Experimental Design (2025, revised 2026): https://arxiv.org/abs/2509.21734

8. The Shortest Experiment for Linear System Identification (2025): https://doi.org/10.1016/j.sysconle.2025.106045

Also study the following reviews:

- Control-Oriented System Identification: Classical, Learning, and Physics-Informed Approaches (2026): https://doi.org/10.1016/j.arcontrol.2026.101067
- Optimal Experimental Design: Formulations and Computations (2024): https://doi.org/10.1017/S0962492924000023

Retain the three original foundational papers specified in R1.

## 4. Conduct a targeted forward and backward citation search

Search relevant publications from IEEE TAC, Automatica, Systems & Control Letters, L4DC, CDC, ACC, ICML, NeurIPS, AISTATS, SIAM journals, Foundations of Computational Mathematics and relevant arXiv categories.

Prioritize direct overlap rather than venue prestige or publication count.

Investigate:

- Task-optimal system identification.
- Data informativity and direct data-driven control.
- Least-costly identification.
- Safe and constrained active learning.
- Adaptive and dual MPC.
- Control-relevant uncertainty.
- Sequential experiment design and optimal stopping.
- Anytime-valid confidence sets.
- Finite-sample performance certification.
- Information-theoretic lower bounds.

Follow the closest papers' references and subsequent citations. Identify journal versions of earlier preprints and avoid treating them as separate contributions.

Record search dates, exact sources, versions, peer-review status and reading depth.

## 5. Compare actual mathematical contributions

For each directly relevant paper, extract:

- Exact mathematical problem.
- Assumptions and information contract.
- Optimization objective.
- Main theorem statements and proof techniques.
- Necessary versus sufficient conditions.
- Statistical and computational guarantees.
- Applicable constraints and stopping rules.
- Limitations and counterexamples.
- Available reproduction code.
- Precise overlap with our candidate research question.

Read the full relevant theorem statements and proofs before asserting that a research gap exists.

Do not infer novelty from a paper's abstract, an absent keyword, a difference in notation, or a combination of established mechanisms.

## 6. Reassess our potential research questions

Determine whether existing work already establishes:

- When data are sufficient for control without complete system identification.
- How to acquire additional control-relevant information under operational constraints.
- When a learner can stop collecting observations while maintaining a specified control guarantee.
- How to establish corresponding necessity conditions or lower bounds.

Classify every proposed contribution as:

- Already established.
- Equivalent reformulation of existing mathematics.
- Partially addressed under different assumptions.
- Plausible unresolved question requiring further investigation.
- Unsupported or insufficiently defined.

Where an apparent gap exists, identify the closest theorem and explain precisely what mathematical result would extend it.

## 7. Research deliverables

Add the following files to InformationEfficientControl:

- literature/CONTEMPORARY_REVIEW.md
- literature/PRIOR_ART_MATRIX.md
- literature/THEOREM_COMPARISON.md
- literature/REFERENCES.bib
- research/NOVELTY_ASSESSMENT.md
- research/REVISED_OPEN_QUESTIONS.md
- research/READING_PRIORITY.md

Update the existing R1 decision record, README and progress checklist.

Write original study notes and link to publications; do not redistribute copyrighted papers or textbooks without permission.

## 8. Authorization boundary

This amendment authorizes targeted literature review, mathematical study and the existing R1 verification fixtures.

It does not authorize new candidate training, algorithm development, large experiments or reopening any previous project.

The original R1 computational ceiling remains unchanged.

If no defensible gap emerges, report that conclusion and recommend the most useful mathematical reproduction exercise. Do not invent an additional method simply to produce a positive research recommendation.

Stop for scientific review before R2 execution.
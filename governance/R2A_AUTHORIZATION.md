# R2A Authorization — Mathematical Reproduction of Data Informativity

## Starting point

Repository: https://github.com/HowardLiYH/InformationEfficientControl

Frozen R1 commit:
`adccb3c8962847cced188996b493b25aa73e540b`

R1 and its contemporary-literature amendment are accepted as complete foundational deliverables.

Preserve the R1 snapshot, all five historical repositories, the joint problem-discovery report and all previous scientific stopping decisions.

Continue in the existing private InformationEfficientControl repository.

## Scientific objective

The objective of R2A is to understand, independently reconstruct and numerically verify established mathematical results in data informativity, particularly control certification without unique system identification.

This is a mathematical reproduction phase, not an original method-development phase.

## Task 1 — Exact-data informativity

Study the 2020 Data Informativity paper, especially Theorems 16–17.

Reconstruct the mathematical arguments for both necessity and sufficiency.

Explain:

- Data-consistent system sets.
- Rank and nullspace conditions for unique identification.
- Right inverses of the state-data matrix.
- Common feedback controllers.
- Schur stability.
- Lyapunov inequalities.
- The equivalent LMI formulation.

State every assumption and matrix dimension. Explain which necessity arguments depend on an unrestricted consistent-system class and which may fail under a restricted physical prior.

Include hand-solvable examples in which complete identification is impossible but stabilization is possible, and examples in which stabilization cannot be certified from the data.

## Task 2 — Matrix inequalities and the matrix S-lemma

Study the primary paper:

From Noisy Data to Feedback Controllers: Nonconservative Design via a Matrix S-Lemma.

https://arxiv.org/abs/2006.00870

Identify the exact versions of the matrix S-lemma required by the tutorial and the 2025 textbook.

Derive the relevant results from first principles, including:

- Positive semidefinite matrices.
- Schur complements and generalized Schur complements.
- Quadratic matrix inequalities.
- Matrix-valued implications.
- Strict and non-strict matrix S-lemma variants.
- Kernel, regularity and feasibility conditions.

Where the proof depends on another theorem, identify the dependency and explain its role. Do not silently assume that every dependency has been independently proved.

## Task 3 — Noisy-data stabilization theorem

Reconstruct the proof of Theorem 6.25 in the 2025 book Data-Based Linear Systems and Control Theory.

Use the exact source edition and preserve its notation or provide an explicit notation translation.

Explain the complete progression from observed noisy transitions to a data-consistent system set, QMI representation, robust quadratic Lyapunov condition, matrix S-lemma application and finite LMI.

Explicitly distinguish historical measurement uncertainty from future deployment disturbances.

Explain the meaning and limits of necessary-and-sufficient conditions within the specified common-quadratic certificate class.

## Task 4 — Numerical certificate implementation and verification

Implement small, transparent numerical fixtures for the established certificates.

Use NumPy/SciPy and an appropriate pinned semidefinite optimization solver where necessary.

Verify:

1. Exact-data right-inverse certificates.
2. Rank-deficient but informative data.
3. Analytically known infeasible examples.
4. Noisy scalar systems with analytically known consistent sets.
5. Small matrix-valued systems.
6. LMI feasibility and numerical residuals.
7. Correct feedback-gain recovery.
8. Strictness of required matrix inequalities.
9. Sensitivity to solver tolerances and numerical conditioning.
10. Agreement with analytically derived references.

Do not treat sampling a finite number of compatible plants as proof of a universal robust guarantee. Distinguish diagnostic sampling from mathematical certification.

Record infeasible, inaccurate and indeterminate solver statuses without deleting unfavorable cases.

These are numerical verification fixtures, not evidence of a novel algorithm.

## Task 5 — Contemporary dependency update

Add and review the following 2026 preprint:

A New Noise Model for Data-driven Control: Generalized Frobenius Norm Bounds.

https://arxiv.org/abs/2606.28557

Compare its noise assumptions, quadratic representations and S-lemma result against the existing framework.

Do not implement its new noise model in this phase. Identify its relevance and potential overlap with future research questions.

Do not conduct another unrestricted literature search.

## Task 6 — Prepare personal study materials

Prepare a structured mathematical study guide containing:

- Definitions and prerequisites.
- Derivations with no skipped substantive steps.
- Worked numerical examples.
- Exercises without immediately displayed solutions.
- Separate solutions.
- Proof-dependency diagrams.
- Common mathematical mistakes.
- Questions suitable for discussion with a prospective supervisor.

The materials must enable the researcher to reconstruct the central proofs independently.

## Deliverables

- mathematics/R2A/EXACT_DATA_INFORMATIVITY.md
- mathematics/R2A/MATRIX_S_LEMMA.md
- mathematics/R2A/NOISY_INFORMATIVITY.md
- mathematics/R2A/PROOF_DEPENDENCY_MATRIX.md
- mathematics/R2A/EXERCISES.md
- mathematics/R2A/SOLUTIONS.md
- src/ and tests/ for verified established-certificate implementations
- results/R2A/ numerical fixtures, diagnostics and resource ledger
- research/R2A_REVIEW.md
- Updated contemporary literature register, README, progress checklist and decision log

## Authorization and resources

Authorize R2A proof reproduction and small numerical verification fixtures only.

Proposed hard ceiling: 600 additional scientific CPU-seconds, one numerical thread and one scientific worker. No GPU or paid services.

No full TOPLE reproduction, Active Informativity reproduction, new candidate algorithm, neural training, large benchmark campaign, historical project continuation or public release is authorized.

Do not claim an original theorem from reproducing an established proof.

## Stopping point

Conclude R2A by assessing:

- Which proofs have been reconstructed.
- Which assumptions and dependencies remain unresolved.
- Whether the numerical implementations are correct.
- What mathematical limitations are genuinely informative.
- Whether proceeding to satisfactory-control certification is justified.

Commit all authorized work, provide the exact repository commit and stop for scientific review.

Keep any proposed research extension explicitly unapproved.
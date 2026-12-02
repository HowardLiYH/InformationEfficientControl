# InformationEfficientControl

**Information-efficient system identification, task-optimal experiment design and constrained learning-based control.**

Principal research workspace for Yuhao Li's study of how much information a physical control task requires, how to acquire it within operational restrictions, and how estimation uncertainty affects controller performance. The broader doctoral direction is control-oriented world models for physical dynamical systems.

## Scientific status

**R3A mathematical investigation complete for scientific review · 2026-12-01 · private repository.**

R1 is accepted at [`adccb3c8962847cced188996b493b25aa73e540b`](https://github.com/HowardLiYH/InformationEfficientControl/tree/adccb3c8962847cced188996b493b25aa73e540b), R2A at [`26ed94a42c3fb012acc00baefc7c62cac9055e92`](https://github.com/HowardLiYH/InformationEfficientControl/tree/26ed94a42c3fb012acc00baefc7c62cac9055e92), and R2B at [`ada7719325f573ee08e92eaab18d9aa08065e1dd`](https://github.com/HowardLiYH/InformationEfficientControl/tree/ada7719325f573ee08e92eaab18d9aa08065e1dd). Their scientific artifacts and all historical stopping decisions are preserved.

R3A investigates **data informativity for near-optimal control**. It derives exact passive-data regret radii in several cases, develops a full-actuation proof and a tight small-uncertainty result, and characterizes the exact robust gain domain for two states and one actuator. One finite-radius underactuated conjecture remains unresolved. Failed proof attempts, an exact symmetry counterexample and a numerical-reference failure are preserved. **No novel algorithm or verified new contribution is claimed; locally developed proofs and originality are separate questions.**

Start with the [R3A scientific review](research/R3A_REVIEW.md), [researcher discussion guide](research/R3A_DISCUSSION_GUIDE.md), [decision](decision.md) and [progress](research/PROGRESS.md). The sustained research program continues in intent; execution stops after this bounded package for scientific review.

## R3A research package

| Material | Purpose |
|---|---|
| [Problem formulation](research/R3A_PROBLEM_FORMULATION.md) | Exact information, uncertainty, controller, objective and comparator contract; one conjecture C* |
| [Derivations](mathematics/R3A/DERIVATIONS.md) | Fifteen sections: exact cases, proofs, bounds, stationarity, robust domain and the unresolved target |
| [Counterexamples and failed attempts](mathematics/R3A/COUNTEREXAMPLES.md) | Mathematical refutations distinguished from numerical artifacts |
| [Claim and conjecture register](mathematics/R3A/CONJECTURE_REGISTER.md) | Established consequences, local proofs, false statements and unresolved conjecture |
| [Targeted novelty audit](literature/R3A_NOVELTY_AUDIT.md) / [source pins](literature/R3A_SOURCE_MANIFEST.json) | Closest theorem assumptions, reading limits, nine new primary PDFs and 21 targeted searches |
| [Linear representation connection](mathematics/R3A/LINEAR_REPRESENTATIONS.md) | Conditional state sufficiency, regret-preserving reduction, uncertainty and constraint conditions; named latent-control prior art |
| [Evidence](results/R3A/README.md) / [resource ledger](results/R3A/RESOURCE_LEDGER.md) | 13 final tests passed; 16.648416 scientific CPU seconds; seven runs retained, first two invalid for inference |

The representation appendix introduces no encoder, decoder, training or separate architecture branch. The selected mathematical problem need not produce a new algorithm to be worth understanding. A failed conjecture should be analyzed and refined within the same question, not treated as automatic abandonment of the research direction.

## Accepted R2B study package

| Material | Purpose |
|---|---|
| [Satisfactory control](mathematics/R2B/SATISFACTORY_CONTROL.md) | Cost equation, telescoping, exact-data necessity/sufficiency, LMI and exact-optimality distinction |
| [Noisy performance certificates](mathematics/R2B/PERFORMANCE_CERTIFICATES.md) | Selected Theorem 17 proof/LMI, uncertainty meanings, H-infinity/delay/Active Informativity survey |
| [Absolute versus relative regret](mathematics/R2B/ABSOLUTE_VS_RELATIVE_REGRET.md) | Matched-plant upper/lower bounds, different minimax policies, theorem-level comparisons |
| [Proof dependencies](mathematics/R2B/PROOF_DEPENDENCY_MATRIX.md) | Reconstructed arguments, imported results and unresolved reading limits |
| [Exercises](mathematics/R2B/EXERCISES.md) / [solutions](mathematics/R2B/SOLUTIONS.md) | Twelve focused reconstruction exercises |
| [Targeted literature register](literature/R2B_TARGETED_REVIEW.md) / [source pins](literature/R2B_SOURCE_MANIFEST.json) | Nine primary texts, exact versions, access limits and bounded search record |
| [Implementation](src/information_efficient_control/performance.py) / [tests](tests/test_r2b_performance.py) | Established performance certificates, reusing unchanged R2A infrastructure |
| [Diagnostics](results/R2B/README.md) / [CPU ledger](results/R2B/RESOURCE_LEDGER.md) | 23 fixtures; final 19 tests passed; 1.686574 total scientific CPU seconds; all outcomes retained |

The selected exact/noisy proof chains are reconstructed with explicit dependencies. Numerical candidates are distinguished from analytic universal examples. The known-delay final journal proof was not fully accessible; selected SLS/robust-analysis/scenario foundations remain imported. Completion means a bounded review package, not personal mastery or a fully reproduced published experiment.

## Accepted R2A study package

| Material | Purpose |
|---|---|
| [Study route and proof-dependency map](mathematics/R2A/PROOF_DEPENDENCY_MATRIX.md) | Prerequisites, exact theorem versions, proof status and supervisor questions |
| [Exact-data informativity](mathematics/R2A/EXACT_DATA_INFORMATIVITY.md) | Both directions of Theorems 16–17, rank/nullspace reasoning and worked examples |
| [Matrix S-lemma](mathematics/R2A/MATRIX_S_LEMMA.md) | Schur complements, lifting, strictness, kernel conditions and the no-Slater extension |
| [Noisy informativity](mathematics/R2A/NOISY_INFORMATIVITY.md) | Complete reduction for book edition 1, Theorem 6.25; historical versus future uncertainty |
| [Exercises](mathematics/R2A/EXERCISES.md) / [separate solutions](mathematics/R2A/SOLUTIONS.md) | Fifteen mathematical reconstruction exercises |
| [2026 noise-model update](literature/R2A_NOISE_MODEL_UPDATE.md) | Targeted generalized-Frobenius preprint comparison; no new-model implementation |
| [Implementation](src/information_efficient_control/certificates.py) / [tests](tests/test_r2a_certificates.py) | Transparent established certificates with pinned numerical dependencies |
| [Fixture diagnostics](results/R2A/README.md) / [CPU ledger](results/R2A/RESOURCE_LEDGER.md) | 20 fixtures; 21 checks passed; failed run and indeterminate outcomes retained |

The central matrix reductions are reconstructed; scalar S-lemma/Dines/separation and basic linear-algebra foundations remain explicitly imported. Floating-point candidates are distinguished from analytic universal certificates. See the [run instructions](results/R2A/README.md) and [source fingerprints](literature/R2A_SOURCE_MANIFEST.json).

## Accepted R1 study package

| Material | Purpose |
|---|---|
| [FOUNDATIONS](FOUNDATIONS.md) | Self-contained regression, excitation, task geometry, finite-horizon LQR, robust MPC and stopping derivations |
| [Informativity notes](mathematics/INFORMATIVITY.md) | Data-consistent systems, common controllers, noisy certificates and satisfactory control |
| [PAPER_STUDY](PAPER_STUDY.md) | Close reading of Bombois 2006, TOPLE 2021 and Lu–Cannon 2023 |
| [Theorem and assumption matrix](THEOREM_AND_ASSUMPTION_MATRIX.md) | Information contracts, guarantee types and exclusions |
| [Contemporary literature register](literature/CONTEMPORARY_REVIEW.md) | Named contemporary sources, versions, peer-review status, reading depth and search record |
| [Prior-art matrix](literature/PRIOR_ART_MATRIX.md) / [theorem comparison](literature/THEOREM_COMPARISON.md) | Direct overlap and proof-level limits |
| [Reproduction proposal](REPRODUCTION_PLAN.md) | Unexecuted TOPLE target, missing settings, CPU assessment and analytical gates |
| [Open-question assessment](OPEN_QUESTIONS.md) / [revised study question](research/REVISED_OPEN_QUESTIONS.md) | One unpromoted formulation; no forced novelty |
| [Reading priorities](research/READING_PRIORITY.md) | Personal mathematical study and proof-reproduction sequence |
| [Verification fixtures](fixtures/README.md) / [resource ledger](results/R1/RESOURCE_LEDGER.md) | 49 deterministic checks passed; 0.166470 recorded scientific CPU-seconds including the initial failed import |

The [bibliography](literature/REFERENCES.bib) and [source fingerprints](literature/SOURCE_MANIFEST.json) support traceability. Copyrighted primary papers and textbooks are linked, not redistributed. Proof-reading limits and unresolved dependencies are explicit; completion of this package does not imply that every theorem has been independently reconstructed or personally mastered.

## Historical evidence

Learning Allocation and Options A–D remain concluded and unchanged. The [snapshot index](references/HISTORICAL_SNAPSHOTS.md) provides exact commits, comparative findings and links to reusable numerical infrastructure. Their complete experimental archives are not copied.

The completed [Joint Problem Discovery Report — PDF](reports/joint-review/Joint_Problem_Discovery_Report.pdf) and [HTML](reports/joint-review/Joint_Problem_Discovery_Report.html) are preserved byte-for-byte. It includes the application and benchmark review, initially safe-control-gym and PDEControlGym. Later phase findings are recorded separately. [R3A preservation verification](results/R3A/historical_preservation.json) confirms seven pinned trees and the prior worktree states; the original R1 verification is retained.

## Governance and claim discipline

The [research lifecycle](governance/00_RESEARCH_LIFECYCLE.md) is preserved verbatim from its hash-verified archived copy. The [R3A authorization](governance/R3A_AUTHORIZATION.md), [sustained-research amendment](governance/R3A_AMENDMENT.md), [latent-connection amendment](governance/R3A_LATENT_CONNECTION_AMENDMENT.md) and [objectives/scope](research/OBJECTIVES_SCOPE.md) govern the current phase. The [R2B authorization](governance/R2B_AUTHORIZATION.md) remains preserved. The accepted [R2A authorization](governance/R2A_AUTHORIZATION.md) remains preserved. The accepted [R1 authorization](governance/R1_AUTHORIZATION.md) and [contemporary amendment](governance/R1_AMENDMENT.md) remain part of its history. The [decision log](research/DECISION_LOG.md) records the reasoning behind scope and stopping decisions.

Use separate labels for **established mathematics**, **educational derivations**, **verified arithmetic fixtures**, **reproduced published experiments**, **original hypotheses**, **unproved conjectures** and **verified new contributions**. Passing a fixture is not a new theorem or a full reproduction.

R1 permitted reading, derivation and small fixtures within 600 scientific CPU-seconds, one configured numerical thread and one worker. No training, candidate algorithms, broad benchmark campaign or historical continuation was performed. R2A separately authorized the bounded proof and certificate work documented above. R2B separately authorized the bounded performance-certificate work above under its own 600-second ceiling. R3A separately authorized this bounded exploratory mathematical phase under its own 600-second ceiling, one worker and configured numerical thread limits of one. Further execution, full published-experiment reproduction or algorithm development requires subsequent authorization. Stop for scientific review. Public release remains subject to later scientific and author review.

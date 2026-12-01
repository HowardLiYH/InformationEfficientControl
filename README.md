# InformationEfficientControl

**Information-efficient system identification, task-optimal experiment design and constrained learning-based control.**

Principal research workspace for Yuhao Li's study of how much information a physical control task requires, how to acquire it within operational restrictions, and how estimation uncertainty affects controller performance. The broader doctoral direction is control-oriented world models for physical dynamical systems.

## Scientific status

**R2A mathematical reproduction complete for scientific review · 2026-12-01 · private repository.**

R1 was accepted and frozen at [`adccb3c8962847cced188996b493b25aa73e540b`](https://github.com/HowardLiYH/InformationEfficientControl/tree/adccb3c8962847cced188996b493b25aa73e540b). R2A reconstructs established exact-data informativity and noisy quadratic-stabilization certificates, with explicit proof dependencies and small numerical verification fixtures. **No novel algorithm, original theorem or new scientific contribution is claimed.**

Read the [R2A review](research/R2A_REVIEW.md), [current decision](decision.md) and [progress checklist](research/PROGRESS.md). The next recommendation is a separately authorized study of satisfactory-control certification and application/supervisor review. No extension is approved by this recommendation.

## R2A study package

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

The completed [Joint Problem Discovery Report — PDF](reports/joint-review/Joint_Problem_Discovery_Report.pdf) and [HTML](reports/joint-review/Joint_Problem_Discovery_Report.html) are preserved byte-for-byte. It includes the application and benchmark review, initially safe-control-gym and PDEControlGym. Later R1 and R2A findings are recorded separately. [R2A preservation verification](results/R2A/historical_preservation.json) confirms seven pinned trees and the prior worktree states; the original R1 verification is retained.

## Governance and claim discipline

The [research lifecycle](governance/00_RESEARCH_LIFECYCLE.md) is preserved verbatim from its hash-verified archived copy. The [R2A authorization](governance/R2A_AUTHORIZATION.md) and [objectives/scope](research/OBJECTIVES_SCOPE.md) govern the current phase. The accepted [R1 authorization](governance/R1_AUTHORIZATION.md) and [contemporary amendment](governance/R1_AMENDMENT.md) remain part of its history. The [decision log](research/DECISION_LOG.md) records the reasoning behind scope and stopping decisions.

Use separate labels for **established mathematics**, **educational derivations**, **verified arithmetic fixtures**, **reproduced published experiments**, **original hypotheses**, **unproved conjectures** and **verified new contributions**. Passing a fixture is not a new theorem or a full reproduction.

R1 permitted reading, derivation and small fixtures within 600 scientific CPU-seconds, one configured numerical thread and one worker. No training, candidate algorithms, broad benchmark campaign or historical continuation was performed. R2A separately authorized the bounded proof and certificate work documented above. Full published-experiment reproduction and any extension beyond R2A require separate authorization. Public release remains subject to later scientific and author review.

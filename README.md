# InformationEfficientControl

**Information-efficient system identification, task-optimal experiment design and constrained learning-based control.**

Principal research workspace for Yuhao Li's study of how much information a physical control task requires, how to acquire it within operational restrictions, and how estimation uncertainty affects controller performance. The broader doctoral direction is control-oriented world models for physical dynamical systems.

## Scientific status

**R1 foundational study complete for scientific review · 2026-12-01 · private repository.**

The selected specialization is **Q1: constrained information acquisition for control**. The review does not establish a defensible new theorem or algorithm gap. No novel method, original theorem, verified new scientific contribution or full published-experiment reproduction is claimed. The next recommendation is mathematical reproduction of informativity results, followed by application and supervisor review. **R2 has not started.**

Read the [scientific decision](decision.md), [novelty assessment](research/NOVELTY_ASSESSMENT.md) and [progress checklist](research/PROGRESS.md) first. The repository preserves negative findings and uncertainty as part of the scientific record.

## Study package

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

The completed [Joint Problem Discovery Report — PDF](reports/joint-review/Joint_Problem_Discovery_Report.pdf) and [HTML](reports/joint-review/Joint_Problem_Discovery_Report.html) are preserved byte-for-byte. It includes the application and benchmark review, initially safe-control-gym and PDEControlGym. Later R1 literature findings are recorded separately. [Preservation verification](references/preservation_after.json) confirms seven pinned trees and the prior worktree states.

## Governance and claim discipline

The [research lifecycle](governance/00_RESEARCH_LIFECYCLE.md) is preserved verbatim from its hash-verified archived copy. The [R1 authorization](governance/R1_AUTHORIZATION.md), [contemporary amendment](governance/R1_AMENDMENT.md) and [objectives/scope](research/OBJECTIVES_SCOPE.md) govern this phase. The [decision log](research/DECISION_LOG.md) records the reasoning behind scope and stopping decisions.

Use separate labels for **established mathematics**, **educational derivations**, **verified arithmetic fixtures**, **reproduced published experiments**, **original hypotheses**, **unproved conjectures** and **verified new contributions**. Passing a fixture is not a new theorem or a full reproduction.

R1 permitted reading, derivation and small fixtures within 600 scientific CPU-seconds, one configured numerical thread and one worker. No training, candidate algorithms, broad benchmark campaign or historical continuation was performed. Full reproduction and R2 require separate authorization. Public release remains subject to later scientific and author review.

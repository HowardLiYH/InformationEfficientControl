# R1 scientific decision

**R1 foundational study package complete for review. Stop before R2.**

Date: 2026-12-01. Principal specialization: information-efficient system identification, task-optimal experiment design and constrained learning-based control. Repository visibility: private; public release requires later scientific and author review.

## Decision

No original algorithm, theorem or sufficiently justified new research problem is promoted. The contemporary review found close existing results for control sufficiency without full identification, least-costly identification, task-optimal exploration, active informativity, safe learning, dual MPC and stopping. The exact joint application contract remains unvalidated. This is not a claim that no open problems exist.

Recommend mathematical reproduction of the noisy informativity certificate (matrix S-lemma and book Theorem 6.25), followed by satisfactory-control certification and application/supervisor review. Keep the TOPLE Figure 2 numerical reproduction as a **proposal only**: original code and several settings were not located/fully recovered. Do not replace them silently with an independent demonstration.

## Evidence and limits

- The six original R1 deliverables and all seven amendment deliverables are present, with exact source versions, reading/proof-depth disclosures and a bibliography.
- Mathematical notes derive regression, identifiability, excitation, task geometry, finite-horizon LQR, robust MPC, informativity and sequential correctness. These are established mathematics and teaching examples.
- The successful fixed-fixture run passed 49 checks. Both the initial dependency failure and the successful run are preserved; total recorded scientific CPU was 0.166470 seconds. Thread settings and the runtime observation limitation are in the [resource ledger](results/R1/RESOURCE_LEDGER.md).
- No full published experiment was reproduced, no candidate learner was trained, and no benchmark was modified or run.
- The five previous repositories' local HEAD/status and seven pinned trees were unchanged; 54 present file hashes and three expected absences matched. The joint PDF/HTML were preserved byte-for-byte.

“Complete for review” describes delivery of the bounded R1 study and audit. It does not mean every cited dependency was independently proved, every source implementation reproduced, or personal mastery achieved. Remaining proof questions and source gaps are explicit in the reading register and plan.

## Authorization gate

R2, full numerical reproduction, new methods, new candidate experiments, A3/B3/C3/D3, further Learning Allocation development and public release are **not authorized**. This decision does not request or imply approval for them. Return the committed private snapshot for scientific review and stop.

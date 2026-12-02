# R3A scientific resource ledger

Ceiling: 600 additional scientific CPU-seconds; one scientific worker; numerical thread limits configured to one. All seven runs, including invalid exploration, are retained. No learner training, GPU, paid compute or benchmark campaign.

| Run | CPU seconds | Exit | Scientific interpretation |
|---|---:|---:|---|
| [01-underactuated-counterexample-search](01-underactuated-counterexample-search/source_manifest.json) | 5.851712 | 0 | Invalid regret evidence: unchecked balanced DARE reference |
| [02-triangular-refinement](02-triangular-refinement/source_manifest.json) | 4.017143 | 0 | Invalid refinement evidence: same reference defect |
| [03-numerical-reference-diagnosis](03-numerical-reference-diagnosis/source_manifest.json) | 0.233704 | 0 | Diagnosed reference failure; independent Lyapunov/Riccati comparison |
| [04-checked-counterexample-search](04-checked-counterexample-search/source_manifest.json) | 5.803824 | 0 | Corrected 18-case finite search; no meaningful improvement, not a proof |
| [05-analytical-verification](05-analytical-verification/source_manifest.json) | 0.245905 | 0 | 11 analytical verification tests passed |
| [06-final-mathematical-verification](06-final-mathematical-verification/source_manifest.json) | 0.247746 | 0 | 12 tests passed after planar-case extension |
| [07-robust-domain-verification](07-robust-domain-verification/source_manifest.json) | 0.248382 | 0 | 13 tests passed after exact robust-domain derivation |

**Total: 16.648416 CPU seconds.** Unused allowance is not authorization for further execution.

## Accounting and runtime limits

The standard-library wrapper reserves 92 seconds before importing scientific libraries, refuses an unresolved reservation, enforces a child soft/hard CPU limit of 90/91 seconds, and charges OS `RUSAGE_CHILDREN` user plus system CPU including imports, failed work, optimizers and tests. Every reservation has a completion record in [runs.jsonl](runs.jsonl). The wrapper ran one worker at a time. No detached scientific worker remains.

`OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS`, `VECLIB_MAXIMUM_THREADS`, `NUMEXPR_NUM_THREADS` and `BLIS_NUM_THREADS` were all set to one; `threadpool_limits(1)` was applied inside workers. `threadpoolctl` returned an empty inventory on this environment, so internal Apple Accelerate thread counts were not directly verified. This is an observability limitation, not evidence of measured multi-threading. See each runtime JSON.

Scientific numerical computations were confined to the accounted workers. Symbolic derivation, primary-text reading/download, document editing, Git operations and standard-library integrity checks are not reported as scientific numerical CPU. The existing dependency lock is unchanged; source fingerprints include every scientific source/test used at each run.

The final tests verify the identities and boundary examples in R3A, not a published experimental campaign or a universal proof of C*. The linear-projection appendix is analytical and has no additional numerical run.

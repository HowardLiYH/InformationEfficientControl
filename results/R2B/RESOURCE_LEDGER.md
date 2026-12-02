# R2B scientific resource ledger

Authorized cap: **600 additional scientific CPU-seconds**, one scientific worker, one configured numerical thread. Separate from frozen R1 and R2A. No GPU, paid resources, subagent scientific work, training or benchmark campaign.

| Run | Purpose | Scientific CPU seconds | Wall seconds | Outcome |
|---|---|---:|---:|---|
| 01-initial-performance-verification | Fixed 23 fixtures and original 18 tests | 0.854960 | 1.660991 | 18 passed; all solver outcomes retained |
| 02-source-assumption-verification | Same fixtures; enforce original negative-definite noise block and test its rejection |0.831614|1.264892| 19 passed; no data/threshold changes |
| **Total** | All executed scientific workers, including imports/solvers/tests | **1.686574** |2.925883|Below cap |

Remaining allowance: **598.313426 CPU-seconds**. Unused allowance does not authorize continued work after the review stop.

Accounting is OS `RUSAGE_CHILDREN` user+system CPU around each serial scientific child. It includes scientific imports, fixture evaluation, test collection/execution, solver errors and inaccurate/infeasible solves. No additional scientific process was executed outside the wrapper. The [append-only JSONL ledger](runs.jsonl) contains pre-run reservations and completed actual charges; both reservations are resolved. Each child had90-second soft and91-second hard OS CPU limits; the wrapper reserved92 seconds to leave accounting slack.

Read-only source retrieval, text/proof inspection, Markdown editing, two-page PDF generation/rendering, AST/link/hash checks and Git operations are document/administrative work, not scientific worker computation. They are not represented as learning experiments or counted as scientific CPU. No full published numerical reproduction is claimed.

`OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS`, `VECLIB_MAXIMUM_THREADS`, `NUMEXPR_NUM_THREADS` and `BLIS_NUM_THREADS` were1. The numerical worker uses `threadpool_limits(1)` and Clarabel explicitly sets `max_threads=1`. The runtime returned an empty inspected pool list on Apple Accelerate, so configured limits were recorded but an independent library thread count was unavailable. This observation limit is preserved rather than asserted away.

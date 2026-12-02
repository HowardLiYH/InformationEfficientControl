# R2A scientific resource ledger

**Closed for scientific review, 2026-12-01.** Additional authorized ceiling: **600 scientific CPU-seconds**, one scientific worker, one configured numerical thread. R1's separate ledger is unchanged.

| Run | Outcome | Scientific CPU seconds | Wall seconds |
|---|---|---:|---:|
| 01-initial-verification | 20 checks passed, 1 failed: diagnostic metadata lost on a pre-solver rejection | 1.196228 | 22.300360 |
| 02-diagnostic-capture-fix | 21 checks passed, same 20 fixed fixtures; unfavorable outcomes retained | 0.683674 | 1.033647 |
| **Total** | **Both runs included** | **1.879902** | **23.334007** |

Remaining numerical allowance: **598.120098 CPU-seconds**. Unused budget does not authorize a further phase. No scientific run was performed outside these two recorded child processes in R2A.

## Accounting and enforcement

[scripts/run_r2a.py](../../scripts/run_r2a.py) reserves 92 CPU-seconds before launching the sole scientific worker, refuses to run with an unresolved reservation or insufficient remaining allowance, and sets OS CPU limits of 90 seconds soft / 91 seconds hard. The OS child-process user+system usage is recorded after completion; this includes Python startup, scientific imports, fixtures, both solvers, tests, failures and test-report generation. Reservations are released only by a corresponding finished record. The append-only [runs.jsonl](runs.jsonl) is the authoritative machine ledger.

The worker ran serially under Python 3.12.14 on macOS arm64. Before scientific imports, OMP, OpenBLAS, MKL, Apple Accelerate/vecLib, NumExpr and BLIS thread-limit environment variables were set to one. `threadpool_limits(1)` was also applied; Clarabel explicitly used `max_threads=1`. No multiprocessing, subagent scientific workers, GPU or paid compute was used.

**Observation limit:** `threadpoolctl` returned an empty pool list on this host, so it did not independently enumerate Apple Accelerate's runtime thread count. The environment and solver settings are recorded in each run's `runtime.json`; the report does not claim direct observation of every internal library thread. This is a reproducibility limitation, not a hidden increase in the authorized limit.

Administrative work (source retrieval and text extraction, dependency installation, document editing, hashing, link checks and Git operations) was outside the scientific-run CPU ledger. It involved no learner training, model fitting campaign or unlogged numerical experiment. Source PDF copies and the isolated virtual environment are excluded from Git. Numerical dependencies are pinned in [requirements-r2a.lock](../../requirements-r2a.lock).

The first run's failure is retained in stdout and raw fixtures. Its scientific calculations and solver outputs were not replaced. The correction saved conditioning metadata before a rejected numerical Pi-class check; [capture_fix.patch](01-initial-verification/capture_fix.patch) records that change. The second run preserves the rejection as indeterminate, without changing data, tolerances, benchmarks or mathematical assumptions.

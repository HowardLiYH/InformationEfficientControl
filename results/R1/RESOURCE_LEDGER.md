# R1 verification and resource ledger

Date: 2026-12-01. Authorized ceiling: **600 process CPU-seconds of scientific computation**, one numerical thread and one scientific worker; no GPU or paid resources.

| Run | Outcome | Process CPU | Wall time | Scope |
|---|---|---:|---:|---|
| 1 | Dependency import failed before any check | 0.085036 s | 0.114129 s | Missing `threadpoolctl`; preserved in raw ledger |
| 2 | 49 deterministic checks passed | 0.081434 s | 0.065483 s | Mathematical arithmetic fixtures only |
| Total recorded scientific execution | No training/reproduction/benchmark run | **0.166470 s** | 0.179612 s | Below the 600 s ceiling |

Raw append-only records: [runs.jsonl](runs.jsonl). The dependency failure was resolved by installing threadpoolctl 3.6.0 into a temporary directory, without changing historical environments. The successful run used Python 3.12.14 and NumPy 2.3.5 on macOS arm64, with peak process RSS 27,787,264 bytes. Each invocation had a 60-second process CPU hard limit; no timeout occurred.

The script requested one thread through OMP/OpenBLAS/MKL/VECLIB/NumExpr environment settings before importing NumPy, and applied threadpoolctl's one-thread limit. The library enumerator returned no supported thread pools on this runtime. Thus the one-thread configuration is recorded, but an independent runtime count of the platform BLAS threads was **not observed**. The fixtures used one Python scientific process and no child workers.

Literature retrieval, PDF text inspection, file generation, Git inspection and dependency installation were administrative work, not numerical experiments; their CPU usage was not cumulatively instrumented. The total above is explicitly the scientific-run ledger, not a claim of measured CPU usage for the entire desktop session. For conservative budget accounting, reserve 300 seconds for routine local work: total charged allowance is 300.166470 of 600 seconds. This reservation is an accounting allowance, not a retrospectively measured CPU total.

## Meaning of the checks

Riccati gains/costs agree with a separately condensed finite-horizon quadratic optimization. Batch and recursive ridge agree with a rational oracle. Remaining checks verify the stated finite examples and algebraic identities. The largest finite-difference error was approximately 2.31e-11 against a 1e-9 tolerance; this is a derivative arithmetic check, not a theorem validation.

No full published numerical result was reproduced; no stochastic confidence coverage was estimated; no original method was evaluated. R1 is closed for scientific review. Unused budget is not standing permission to begin R2.

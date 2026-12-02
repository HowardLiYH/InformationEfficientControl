# R3B evidence and reproducibility

Six retained runs, **16.623390 scientific CPU seconds**, ceiling1,800. One worker, six numerical-thread environment limits set to1. No training, GPU or benchmark campaign. OS child user+system CPU accounts for imports, symbolic work, solvers, tests and failures. Source hashes were captured before each run; numerical versions are frozen in requirements-r2a.lock, symbolic versions in requirements-r3b-symbolic.json. No old scientific file was edited.

| Run | Purpose | Result | CPU seconds |
|---|---|---|---:|
|01|4,000 rank-one coefficient/antipodal challenges|209 negative even coefficients; no pair improvement|0.749669|
|02|6,000 stable-ray challenges;270 local curvature cases|No pair or curvature counterexample; descriptive only|7.366992|
|03|12,000 state-cost curvature trials|Seven negative rank-one second derivatives; no tested negative tangent curvature|2.948788|
|04|Exact bordered-Hessian factorization|Expression retained; sign route unresolved and superseded|4.290427|
|05|Exact general Stein/sublevel identities and rational counterexample|All assertions pass|0.633187|
|06|Final verification, including1,080 audited DARE calls|12 tests pass|0.634327|

`runs.jsonl` is the authoritative resource ledger. Each run directory contains stdout, stderr and a source manifest; substantive results are JSON/text. Some exploratory arrays retain summary rows with deterministic scripts/seeds rather than every reconstructed matrix; no failed outcome was deleted. Run01's example list stores running-best negatives and may repeat them; it must not be interpreted as distinct samples.

Run with `python3 scripts/run_r3b.py --label NAME --worker WORKER.py` only within a separately authorized continuation. The wrapper enforces one unresolved reservation at a time, child CPU limits and remaining allowance. The symbolic workers use the recorded pre-existing Anaconda Python; all numerical tests use the unchanged .venv-r2a interpreter. Universal conclusions are proved in mathematics/R3B, not inferred from these finite tests.

The accepted169-artifact fingerprint is in preservation_start.json. Final preservation reports verify those files and all seven pinned historical snapshots. Source PDFs are fingerprinted but not redistributed. The linear-representation appendix is among the protected artifacts.

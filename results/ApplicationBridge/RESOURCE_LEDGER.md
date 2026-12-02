# ApplicationBridge resource ledger

Separate authorized scientific ceiling: **1,800 CPU seconds**. One scientific worker; OMP/OpenBLAS/MKL/Accelerate/NumExpr/BLIS numerical thread settings are one; Torch intra-op/inter-op counts read as one. No GPU initialized. OS child user+system CPU includes imports, failures and numerical checks. Source downloads, file hashing, writing and Git are ordinary non-scientific work, not represented as model execution.

| Run | Outcome | CPU seconds | Purpose |
|---|---|---:|---|
| 01-outcome-and-cost-audit | 1 | 1.233760 | Outcome reconstruction passed; float32 agreement assertion failed. Retained. |
| 02-cost-roundoff-audit | 0 | 1.250495 | Preserved roundoff discrepancy; checked exact jump/source behavior and local bounds. |
| 03-final-contract-check | 0 | 3.243693 | Added graph-size and episode-reuse/cluster sensitivity checks; passed. |

**Total: 5.727948 / 1,800 seconds.** All three reservations closed. The three audit invocations are one baseline investigation, not three control experiments. Each reserved 182 seconds before a child with CPU soft/hard limits 180/181 seconds. No runtime depends on an unrecorded numerical subprocess.

The wrapper is serial; no delegated worker was used. Local raw evidence records package versions and platform. Apple Accelerate's internal pool was configured through its environment variable; no independent OS-wide BLAS thread census is claimed. The released upstream trajectory timings are RTX 4090 measurements and are not charged as locally executed work or called CPU throughput.

Reproduction: `python3 scripts/run_application_bridge.py --label <unique-label>` with the recorded Python/NumPy/SciPy/Torch environment. This command is documentation for a separately authorized review/reproduction; the completed phase does not automatically continue.

# R1 verification fixtures

`verify_foundations.py` checks deterministic, hand-specified mathematical examples. It is not an experiment-design algorithm, learner, benchmark or full published-result reproduction.

Checks cover exact batch/ridge/RLS arithmetic, rank-deficient common stabilization, the scalar acceptable-controller sets, task-weighted allocation, Riccati recursion against an independently condensed quadratic problem, scalar sensitivity, robust interval tubes, QMI residual substitution and simple probability identities. Passing finitely many examples does not prove the general theorems or empirical confidence coverage.

The script sets one numerical thread, checks loaded numerical thread pools, reserves at most 60 process CPU-seconds, checks the cumulative recorded scientific budget and appends every completed run (including failures) to `results/R1/runs.jsonl`. One process is used; no multiprocessing, GPU or training. A hard kill can prevent a final ledger write, so any such event must be recorded manually before rerunning. No such event is currently recorded.

Dependencies: Python, NumPy and threadpoolctl. The actual versions and measured resources are in the run record. Re-execution after R1 closure requires a new authorization or a specifically authorized correction; this file is a reproducibility description, not standing permission to consume the remaining budget.

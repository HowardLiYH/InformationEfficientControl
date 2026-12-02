# R3B researcher guide

The conceptual gap to understand is the difference between convexity of a cost and convexity of its sublevels. We only need to rule out both actuator signs being better than their midpoint. That is a maximum comparison, so quasiconvexity is enough even when the average comparison required by convexity fails.

1. Read B1 in [CONJECTURE_PROOFS](../mathematics/R3B/CONJECTURE_PROOFS.md). Check the Gramian residual with Cayley–Hamilton, then take the trace. Why are h=1-det F and s±tr F positive?
2. Multiply T<=gamma by the positive denominator. Recognize the two quadratic-over-linear terms in B2. Verify convexity from the displayed rank-one Hessian; do not appeal merely to a function's name.
3. Check why det(A+t bk) is affine, including singular A. This is where one actuator and two states enter.
4. Prove T(A)<=max(T(A+bk),T(A-bk)). Then add only the time-zero input cost. Why is this already enough for strictness?
5. Choose a comparator-minimizing b, use its opposite sign, and write each subtraction separately. The whole ball remains the uncertainty set; a pair is a lower-bound witness, not a replacement model.
6. Inspect CE-B1. Its negative second derivative refutes cost convexity while remaining compatible with quasiconvexity. Reconcile the mean and maximum comparisons.
7. Read the status-quo-paper comparison. Identify the statistical expectation, rank-deficient parameter and oracle-discontinuity steps that do not transfer to penalized LQR.

For scientific review: Is there an older second-order H2 theorem that already states B2? Is B4 a useful synthesis of standard tools or merely an elementary special case? Does the proof's strict gap have an application beyond passive-data symmetry? Which physically justified observation or calibration contract makes information acquisition nontrivial? These are review questions, not authorization to introduce noise or weaken baselines.

The most useful reproducibility command is `python3 scripts/run_r3b.py --label review-check --worker verify_r3b.py`, but it must not be run automatically after this phase closes. It appends a new accounted run. Twelve checks passed in the delivered final run. Exact symbolic evidence is in run05; initial exploratory and failed algebraic routes are in runs01–04.

Personal understanding, independent author review and publication originality have not been simulated by the assistant. The next application decision is separately governed by ApplicationBridge; the R3B result is neither a prerequisite nor an instruction to build a new algorithm.

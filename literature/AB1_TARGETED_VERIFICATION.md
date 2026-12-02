# AB1 targeted verification — 2026-12-02

No broad survey was repeated. Each check served actual-query interpretation.

| Question | Primary reference and inspected argument | Consequence |
|---|---|---|
| What is the published optimizer return/budget? | [LeWM arXiv2603.19312v1, AppendixB](https://arxiv.org/html/2603.19312v1), Algorithm2 and accompanying description; pinned CEMSolver.solve |300/30/30 and final distribution mean; no global optimality assertion |
| Is simulator replay plus frozen terminal encoding a new diagnostic? | [NGC arXiv2610.25013v1, § 5.4 and AppendixA.5](https://arxiv.org/html/2610.25013v1); exact state copy, full candidate horizon including after intermediate success | Established experimental intervention; our small subset is not its full oracle-CEM reproduction |
| Can optimizer action bounds be an original remedy by themselves? | [PETS official CEM source](https://github.com/kchua/handful-of-trials/blob/77fd8802cc30b7683f0227c90527b5414c0df34c/dmbrl/misc/optimizers/cem.py), CEMOptimizer.obtain_solution and setup iteration | Existing truncated sampling and bound-dependent variance already address bounded action domains; not executed here, no novelty claim |
| Does squared latent distance have the NGC discontinuity? | Actual GoalMSE source; [Boyd–Vandenberghe, Convex Optimization, AppendixA.1.1, Eq. (A.1), printed p. 633/PDF page 647](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf), inner product/norm/Cauchy–Schwarz definitions | The elementary square-norm perturbation bound follows directly; NGC branch tests do not apply to the selected L2 baseline |
| Does an empirical envelope certify a population? | Existing repository AB-M2 provenance (AIS/D4/comparison ingredients), finite-set assumptions rechecked | No; the AB1 envelope is retrospective and vacuous in its raw units |

The source action map was inspected at pinned CEMSolver.solve (unbounded Gaussian candidates), WorldModelPolicy.get_action (inverse transform), and TwoRoomEnv.step (clamp). Source arithmetic was independently replayed; this is stronger evidence about the recorded mismatch than terminology matching in paper abstracts. Existing NGC improvements are not assumed absent merely because its exact graph was unavailable here.

No lemma, algorithm, counterexample or evaluation concept is promoted as an original paper contribution. A theorem-level originality/correctness assessment would be required before such promotion. R3B remains separately pending independent review.

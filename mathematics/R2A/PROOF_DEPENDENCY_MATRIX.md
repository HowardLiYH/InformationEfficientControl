# R2A proof dependencies and study route

Status as of 2026-12-01. **Reconstructed** means the argument is written out and algebraically checked here against the pinned sources. It does not mean formal verification, an original result, or personal mastery by the researcher. **Imported** identifies a theorem used without independently reconstructing its entire foundation.

## Reading route

1. Read [exact-data sections 1–2](EXACT_DATA_INFORMATIVITY.md) and solve Exercises 1–2.
2. Reconstruct the nullspace necessity proof and the right-inverse/LMI equivalence, then solve Exercises 3–5.
3. Read [matrix inequalities sections 1–3](MATRIX_S_LEMMA.md), paying particular attention to generalized Schur complements and the distinction between the two Slater conditions.
4. Reproduce the lifting, kernel, compactness and degenerate arguments in sections 5–7; solve Exercises 6–10.
5. Derive [noisy Theorem 6.25](NOISY_INFORMATIVITY.md) without consulting its final LMI, then solve Exercises 11–14.
6. Compare the [2026 noise-model update](../../literature/R2A_NOISE_MODEL_UPDATE.md), inspect the numerical diagnostics, and discuss the review questions below.

## Dependency diagram

```mermaid
flowchart TD
  LA[Imported: spectral theorem, rank-nullity, continuity] --> EX[Reconstructed: exact nullspace necessity]
  EX --> RI[Reconstructed: right-inverse equivalence, Thm 16]
  LA --> LY[Reconstructed: discrete Lyapunov criterion]
  SC[Reconstructed: ordinary and generalized Schur complements] --> EL[Reconstructed: exact LMI, Thm 17]
  RI --> EL
  LY --> EL
  DS[Imported: Dines convexity and separation] --> SS[Imported scalar S-lemma; dependency explained]
  SC --> GEO[Reconstructed: QMI square completion and lifting]
  SS --> OLD[Reconstructed: original matrix Thms 7 and 9]
  GEO --> NS[Reconstructed: structured non-strict S-lemma]
  SS --> NS
  NS --> POS[Reconstructed: kernel and compactness, A.21]
  GEO --> ZERO[Reconstructed: degenerate Finsler step, A.22]
  SC --> ZERO
  POS --> COR[Reconstructed: no-Slater Corollary A.23]
  ZERO --> COR
  DATA[Reconstructed: residual-to-QMI equivalence] --> CTRL[Reconstructed: noisy Thm 6.25]
  COR --> CTRL
  SC --> CTRL
  CTRL --> NUM[Small numerical verification; not a proof replacement]
```

## Theorem and dependency matrix

| Result | Exact source | Work in R2A | Remaining imported foundations / limits |
|---|---|---|---|
| Unique identification rank test | Data Informativity v3, §III and exact-data setup | Direct nullspace proof | Rank-nullity, existence of right inverses |
| Common-gain necessity | Data Informativity v3 Lemma 15 | Full scaling → nilpotence → PSD zero argument | Spectral-radius continuity, Cayley–Hamilton, spectral theorem |
| Exact stabilization equivalence | Data Informativity v3 Thm 16 | Both directions and characterization of all gains | Unrestricted nonempty affine plant class |
| Exact LMI | Data Informativity v3 Thm 17 | Both directions and gain recovery | Lyapunov convergence via standard decay of Schur powers; Jordan-form theorem imported |
| PSD and generalized Schur | Book Appendix A.1 | Quadratic-form derivation including kernel necessity | Spectral theorem / Moore–Penrose identities |
| Scalar S-lemma | 2006.00870v2 Thms 5–6; book A.17 proof dependency | Statement, boundary reduction and separation explanation | Scalar theorem imported; Dines convexity and separation not independently proved |
| Homogeneous/graph matrix implications | 2006.00870v2 Thms 7,9 | Full matrix-to-vector and homogenization reductions | Scalar S-lemma; generalized Slater essential here |
| Strict bounded-set version | 2006.00870v2 Thm 11 | Compactness/margin reduction | Finite-dimensional compactness |
| Strict cylinder version | 2006.00870v2 Thm 13 | Recovered as a special case of stronger structured proof | Original generalized-Slater hypothesis recorded, not silently removed |
| Graph lifting | Book A.15–A.16 | Explicit construction for positive and zero quadratic radius | PSD Cauchy–Schwarz |
| Structured non-strict version | Book A.17; tutorial Thm 13; 2203.12959v3 Thm 4.7 | Both directions via lifting and scalar theorem | Ordinary positive-eigenvalue assumption |
| Strict negative lower block | Book A.20; tutorial Thm 14; 2023 Thm 4.10 | Positive-Slater and degenerate reductions | Scalar strict variant in positive case |
| Strict lower-semidefinite version | Book A.21; 2023 Thm 4.11 | Kernel annihilation, compact quotient, multiplier | Ordinary Slater in this branch |
| Degenerate Finsler step | Book A.22; 2023 Thm 4.12 | Shifted block proof and dominating multiplier | Finite-dimensional eigenvalue bounds |
| No-Slater strict QMI inclusion | Book A.23; tutorial Thm 15; 2023 Cor. 4.13 | Combines the preceding two branches | Requires $N\in\Pi$ and $M_{22}\preceq0$ |
| Noisy stabilization | Book Thm 6.25; 2023 Thm 5.1(a) | All assumptions, QMI construction, multiplier normalization and LMI equivalence | Nonempty compatible class, exact observed states/inputs, common quadratic certificate |
| Generalized Frobenius update | 2606.28557v1 Lemma 5, Thms 1–2 | Targeted theorem-level comparison and rank-one action argument | Full control synthesis theorems and experiments not independently reproduced; preprint |

The original 2020 paper is insufficient by itself to justify the no-Slater book theorem. This dependency was resolved by inspecting the later 2023 QMI paper and reconstructing the corresponding appendix argument. There is no remaining unacknowledged matrix-S-lemma gap in the displayed proof route, but its scalar and basic linear-algebra foundations remain explicitly imported.

## Common mathematical mistakes

- Interchanging $\exists K\,\forall(A,B)$ and $\forall(A,B)\,\exists K$ changes the task.
- Confusing $\operatorname{rank}X_-=n$ with $\operatorname{rank}[X_-;U_-]=n+m$ conflates stabilization and identification.
- A nilpotent perturbation need not be zero; the left-multiplied null perturbation is the essential extra step.
- A right inverse is not uniquely the Moore–Penrose inverse.
- Using $P-F^TPF$ while recovering the gain from the dual $P-FPF^T$ convention reverses the metric.
- A pseudoinverse alone does not repair a missing kernel condition in a Schur complement.
- Strict premise, strict conclusion, ordinary Slater and generalized Slater are four different notions.
- The noisy augmented LMI is PSD, not generally PD. $P\succ0$ and $\beta>0$ provide the strictness.
- Fixing $\alpha=1$ and then arbitrarily fixing $\operatorname{tr}P=1$ can exclude valid noisy certificates.
- Tiny computed residuals or finitely many compatible-plant checks do not prove a universal implication.
- A common quadratic certificate is not a complete characterization of all possible safe or satisfactory controllers.
- A historical disturbance bound does not specify future disturbances, sensor errors or process-noise statistics.

## Questions for a prospective supervisor

1. In the intended physical application, which uncertainty comes from transition disturbances and which from observation error? Can a fixed data-independent $\Phi$ be justified?
2. Is a common quadratic static-feedback certificate an appropriate requirement, or would its conservatism dominate the actual application limitation?
3. What operational performance threshold would make stabilization alone inadequate? Which existing satisfactory-control theorem already covers it?
4. Is the relevant bottleneck obtaining informative data, representing honest uncertainty, or computation of an already known certificate?
5. How could an independently justified physical prior alter the unrestricted-class necessity conditions without being introduced to manufacture a result?
6. Does an application truly provide the Kronecker structure required by the 2026 Frobenius model, and what information does that model retain or discard?
7. Which proof should the researcher be able to reproduce on a whiteboard before proposing an extension?

See [EXERCISES](EXERCISES.md) for tasks without solutions and [SOLUTIONS](SOLUTIONS.md) for separate derivations. The next phase is proposed for review only.

# R2B proof dependency and claim map

**2026-12-01.** “Reconstructed” means the central argument is written in this package with stated imported foundations. It does not mean personal mastery, peer review, a formally verified proof or a new contribution.

## Study route

1. Start with the cost series, storage telescoping and strict slack in [satisfactory control](SATISFACTORY_CONTROL.md).
2. Reuse [R2A's common-stabilizer theorem](../R2A/EXACT_DATA_INFORMATIVITY.md) to understand why an exact-data common storage is necessary.
3. Derive the inverse change and both Schur complements before reading the implementation.
4. Reuse the [R2A QMI/S-lemma chain](../R2A/MATRIX_S_LEMMA.md), then reconstruct [noisy $H_2$ certification](PERFORMANCE_CERTIFICATES.md).
5. Define the plant-wise comparator and derive the upper/lower bound in [absolute versus relative regret](ABSOLUTE_VS_RELATIVE_REGRET.md).
6. Work the [exercises](EXERCISES.md) before consulting the [solutions](SOLUTIONS.md). End with the [scientific review](../../research/R2B_REVIEW.md), rather than assuming another phase follows.

## Theorem dependencies

| Claim | Source and exact location | Essential dependencies | R2B status and boundary |
|---|---|---|---|
| Stable cost is $x_0^TS_Kx_0$ | Book ed.1 Prop.7.10; VM20 Prop.1 | Schur powers decay; convergent series; Lyapunov uniqueness | Series, uniqueness, strict-storage perturbation and telescoping reconstructed |
| Every common exact stabilizer fixes $F$ | I20 Thm16; book Lemma7.11 | Unrestricted nonempty affine compatible class; nullspace argument | Reused accepted R2A proof; no change to it |
| Common exact satisfactory storage is necessary and sufficient | Book Thm7.14; VM20 Thm9 | Same $F,K,Q,R$ implies same $S_K$; positive slack in threshold | Both directions reconstructed; fails as a blanket inference for noisy/compact-prior families |
| Exact satisfactory LMI and gain recovery | Book Cor.7.15; VM20 Cor.10 | $Y=S^{-1}$,$\Theta=GY$; Schur complements; independent initial-state inequality | Both directions and dimensions reconstructed; implemented |
| Common exact optimal gain usually identifies plant | I20 Lemma25, Thm26 | Stabilizing LQR existence/optimality (Thm23); common $F$; left-closed null perturbations | Central necessity and sufficiency reconstructed; Riccati foundation imported; all-initial-state conclusion only |
| Noisy compatible-system QMI | NW22 Assumption1/Eq.(25) | Correct historical residual orientation; nonempty compatibility; $\Phi_{22}\prec0$ for selected original theorem | R2A code/proof reused; R2B enforces original strict noise-block assumption |
| Robust strict QMI implies scalar multiplier/slack | NW22 Thm13 | Negative semidefinite lower blocks, kernel condition, generalized Slater, scalar S-lemma/separation | R2A reconstruction reused; not reproved from scalar convex geometry in R2B |
| Common noisy $H_2$ performance iff selected LMI | NW22 Def.16,Thm17,Remark18 | Above strict S-lemma; $G_Y\succ0$; trace Schur bound; known future channel | Full selected reduction both ways reconstructed and implemented; necessity is within common-storage class and original Slater contract |
| Robust $H_\infty$ performance | NW22 Def.19,Thm20 | Strict bounded-real lemma; common storage; original Slater | Storage meaning and hypotheses surveyed; data LMI not implemented; bounded-real equivalence imported |
| Known-delay suboptimal LQ | AN26 preprint Thms1–2,Lemma2,AppendixA | Known augmentation, QMI, Schur complements, strict S-lemma assumptions | Sufficiency followed; necessity dependency/journal text not fully verified; no implementation |
| Active performance improvement | AI26 §III.A,Examples1–2 | Feasible base certificate, startup rank, uncertainty update/input assumptions | Certificate forms inspected only; no algorithm or fresh full theorem reproduction |
| Upper cost minus lower optimum | Elementary inequality | Both bounds valid for same plant/task; correct inequality directions | Derived pointwise and uniformly; standard, not novel |
| Robust true-plant relative performance | DS20 Thm4.1,Lemma4.2 | Robust SLS; norm error bounds; small error/sensitivity; norm-to-cost conversion | Selected proof read; no full SLS/statistical proof or implementation |
| Nominal-oracle regret reduction | LS24 Def.2,Thms3–4 | Spectral factorization; robust $H_\infty$ analysis | Thm3 proof read and mechanism explained; Thm4 machinery imported; no synthesis |
| Scenario plant-specific regret/safety | MF24 Prop.1,Thm1,AppendicesA–B | Lifted disturbance feedback, Schur complement, scenario theorem, iid model scenarios and unique selection | SDP mechanism/probability statement explained; full scenario proof imported; no numerical reproduction |

## Evidence classification

| Artifact | Classification | What is established |
|---|---|---|
| Attributed theorem derivations | Established mathematics, reconstructed with dependencies | A transparent route from assumptions to the published guarantee |
| Scalar, two-state and two-plant calculations | Educational examples | Exact arithmetic identities/counterexamples under their stated contracts |
| 23 fixture records and final 19 tests | Verified small implementation checks | Correct behavior on these fixed fixtures, including status handling; not general software correctness |
| Floating-point SDP outputs | Numerical candidate certificates | Passed declared residual/status checks; not formal universal proofs |
| Rational scalar and norm-bounded matrix witnesses | Analytic universal examples | Hold over their entire explicitly defined compatible sets without plant sampling |
| Published numerical experiments | **Not reproduced** | No claim of matching a published empirical result |
| Original hypotheses / conjectures | **None promoted** | S1 remains a previously stated unpromoted study contract |
| Verified new theorem / algorithm / contribution | **None** | No novelty or priority claimed |

## Questions for scientific review

Does the chosen application actually need a plant-wise optimality gap, or is a robust absolute specification sufficient? If a gap is needed, which horizon, policy class and feasible comparator describe practice? Can existing robust SLS or the elementary matched-plant upper/lower certificate meet that specification? The source-specific proof/normalization caveats above must be resolved before using those statements as stronger comparators, but they do not themselves authorize another research phase.

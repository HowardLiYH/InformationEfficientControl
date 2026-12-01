# Targeted 2026 noise-model dependency update

**Date:** 2026-12-01. **Status:** targeted primary-preprint study; no implementation or experimental reproduction of the new model.

Huayuan Huang, M. Kanat Camlibel and Henk J. van Waarde, [*A New Noise Model for Data-driven Control: Generalized Frobenius Norm Bounds*, arXiv:2606.28557v1](https://arxiv.org/abs/2606.28557v1), **26 June 2026**. The inspected PDF is a preprint; its journal template is not evidence of acceptance. The [manifest](R2A_SOURCE_MANIFEST.json) fixes the exact bytes.

Reading depth: model definitions and inclusion comparison; Lemmas 1, 4–5; Theorems 1–2 with their main proof arguments; control specialization Theorems 3–4 and §VI-D comparison. H2/H-infinity statements were inspected for scope, but their full proofs, later analysis results and numerical experiments were not independently reconstructed. No unrestricted literature search was conducted. The 2023 QMI paper was additionally inspected only because it is a direct dependency of the authorized textbook proof and this preprint.

## 1. What uncertainty has changed?

The book uses a matrix inequality on $W\in\mathbb R^{n\times T}$:

$$[I_n;W^T]^T\Psi[I_n;W^T]\succeq0,\qquad\Psi\in\Pi_{n,T}.$$

The new model uses a **scalar** quadratic inequality on all entries of $W$:

$$[1;\operatorname{vec}W]^T\Phi[1;\operatorname{vec}W]\ge0,\qquad\Phi\in\Pi_{1,nT}.$$

Vectorization stacks columns. The lower block of $\Psi$ has size $T$, whereas that of $\Phi$ has size $nT$. They are different objects and cannot be substituted into the same implementation by changing only a norm label.

For the special instantaneous bound $\|w_t\|_2^2\le\epsilon$, summing over $T$ samples yields $\|W\|_F^2\le\epsilon T$. The traditional aggregate spectral relaxation gives $\|W\|_2^2\le\epsilon T$. Thus

$$\{\|w_t\|^2\le\epsilon\ \forall t\}
\subseteq\{\|W\|_F^2\le\epsilon T\}
\subseteq\{\|W\|_2^2\le\epsilon T\}.$$

The second inclusion can be strict when $n,T\ge2$ and $\epsilon>0$; $W=\sqrt{\epsilon T}I_2$ (with zero padding as needed) demonstrates the excess Frobenius energy. For $n=1$, $T=1$, or zero radius, those two aggregate norm sets coincide. The Frobenius relaxation still discards per-time restrictions when $T>1$. The preprint does not establish dominance over every possible uncertainty description.

## 2. Vectorized consistency and the structural hypothesis

Let $E=[X_-;U_-]\in\mathbb R^{(n+m)\times T}$ and $H=[A\ B]\in\mathbb R^{n\times(n+m)}$. Then

$$\operatorname{vec}X_+=(E^T\otimes I_n)\operatorname{vec}H+\operatorname{vec}W.$$

Substituting this residual into the scalar quadratic bound produces $N\in\Pi_{1,n(n+m)}$ when data compatibility and the model assumptions hold. The new S-lemma reduction requires its lower block to have the structure

$$N_{22}=Q_{22}\otimes I_p.$$

In the general theorem $Z\in\mathbb R^{q\times p}$, $Q_{22}\in\mathbb S^q$, $N\in\Pi_{1,qp}$, and the uncertain vector is $\operatorname{vec}(Z^T)$. In the control application, $p=n$, $q=n+m$, $Z=H^T$. The preprint's **Assumption 1**, $\Phi_{22}=\varphi\otimes I_n$ with $\varphi\in\mathbb S^T$, supplies this structure after the data transformation. Arbitrary vectorized ellipsoids need not satisfy it.

Let $s=N_{11}-N_{12}N_{22}^\dagger N_{21}\ge0$ and define $Q_{12}\in\mathbb R^{p\times q}$ by $\operatorname{vec}(Q_{12})=N_{21}$. The constructed matrix is

$$Q=\begin{bmatrix}sI_p+Q_{12}Q_{22}^\dagger Q_{21}&Q_{12}\\Q_{21}&Q_{22}\end{bmatrix}\in\Pi_{p,q}.$$

Lemma 4 proves that vectorized feasibility implies $Q_Q(Z)\succeq0$. The converse is generally false: with $N=\operatorname{diag}(1,-I_4)$, $Q=\operatorname{diag}(I_2,-I_2)$, $Z=I_2$ satisfies the matrix inequality but violates the Frobenius inequality.

## 3. Why a larger set can give the same universal QMI test

The important point in Lemma 5 is equality of **actions on one vector**, not equality of matrix sets. Fix $y\ne0$, and suppose $z=By$ with $\|AB\|_2\le c$. Define

$$\bar B=\frac{zy^T}{\|y\|_2^2}.$$

Then $\bar By=z$, and because a rank-one matrix has Frobenius norm equal to the product of its vector norms,

$$\|A\bar B\|_F=\frac{\|Az\|_2}{\|y\|_2}
=\frac{\|ABy\|_2}{\|y\|_2}\le c.$$

The reverse action-set inclusion follows from $\|AB\|_2\le\|AB\|_F$. For $y=0$ both action sets are simply zero.

After shifting by the center $-Q_{22}^\dagger Q_{21}$ and taking $A=(-Q_{22})^{1/2}$, this argument says: for every matrix-QMI-feasible $Z$ and each fixed nonzero $x$, some vectorized-feasible $\bar Z$ has $\bar Zx=Zx$. A quadratic form $x^TQ_M(Z)x$ depends on $Z$ only through this action. Its positivity for every smaller-set $\bar Z$ therefore transfers to every larger-set $Z$. A different $\bar Z$ may be needed for each $x$; the plant sets have not become equal.

## 4. Exact theorem-level comparison

| Result | Hypotheses | Consequence |
|---|---|---|
| Book Cor. A.23 / 2023 Cor. 4.13 | Matrix-QMI antecedent $N\in\Pi_{p,q}$, $M_{22}\preceq0$ | Strict graph implication iff $M-\alpha N\succeq\operatorname{diag}(\beta I_p,0)$, $\alpha\ge0,\beta>0$ |
| 2026 Thm 1, first part | Scalar vectorized $N\in\Pi_{1,qp}$, $N_{22}=Q_{22}\otimes I_p$ | Strict QMI implication on vectorized set iff the same implication on $\mathcal Z_q(Q)$ |
| 2026 Thm 1, multiplier part | Above, plus $M_{22}\preceq0$ **or** $N_{22}\prec0$ | Equivalent finite certificate $M-\alpha Q\succeq\operatorname{diag}(\beta I_p,0)$ |
| 2026 Thm 2 | Same structural hypothesis | Analogous equivalence for a non-strict conclusion; its single-multiplier characterization additionally assumes $s>0$ |
| 2026 Thms 3–4 | Compatible data, generalized Frobenius model, Assumption 1; quadratic stabilization class | Control synthesis uses the constructed $Q$ in the familiar augmented LMI; gain $K=LP^{-1}$ |

The preprint explicitly builds on the 2023 matrix-QMI results. The stabilization LMI has the same algebraic shape as the book's; the important change is the uncertainty representation and its exact implication reduction. A superficial reuse of the old $N$ would miss that contribution.

For the instantaneous-noise comparison in §VI-D, the traditional QMI data matrix differs from the new constructed $Q$ by an upper-block PSD term $\operatorname{tr}(\Delta)I-\Delta$, where $\Delta=X_+(I-E^T(EE^T)^\dagger E)X_+^T\succeq0$. This explains why the new sufficient design test can be less conservative in that specific comparison. It is not a universal strict performance improvement; the term can vanish, and no numerical improvement has been reproduced here.

## 5. Implication for this research program

Noise representation, control sufficiency and finite matrix certificates already have close contemporary prior art. A future proposal to replace spectral aggregate bounds by Frobenius bounds, or to add a scalar S-lemma to vectorized residuals, would overlap directly with this work. The preprint supplies a reason to study the actual application's disturbance information carefully, not a license to invent a new noise model to obtain better results.

There remains an application question: which representation is defensible for the actual sensors, disturbances and operational constraints? This phase establishes no original answer. Review of satisfactory-control certification is a reasonable next educational step because stabilization alone does not encode the desired task quality. Its scope and relation to existing H2/H-infinity and satisfactory-control results require a separate authorization and scientific review.

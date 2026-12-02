# Decision calibration on a fixed shortlist

Status: established ingredients and standard consequences, with one empirical hypothesis. No new theorem or algorithm is asserted. See the [provenance register](../literature/MATHEMATICAL_PROVENANCE.md) and [targeted source assessment](../literature/DAC1_TARGETED_VERIFICATION.md).

## Objects and information

At a physical context x, the fixed proposer returns K=16 action sequences u_i. The frozen model predicts terminal latent p_i in R^192; physical replay followed by the same encoder gives z_i. The image goal encodes to g. Let c_i=C(z_i,g) and pscore_i=C(p_i,g), where C is the published NGC readout. These costs are deterministic given the complete simulator history and plan. Uncertainty here describes generalization of prediction errors across contexts, not fresh simulator noise, a Bayesian posterior, or learned dynamics ensembles.

The controller observes images, its executed action history, its proposed actions, frozen model outputs and graph. Physical states, physical costs and realized future z_i are unavailable for deployment. Development/calibration replay labels use z_i; physical quantities serve evaluation and the predeclared development headroom gate only.

## DAC-M1: paired fitting removes scalar context offsets

For one context let e_i=c_i-pscore_i and f_i in R^28 be deployable features. With residuals r_i=e_i-w^T f_i and mean bar(r),

\[
\sum_{i,j}(r_i-r_j)^2
=2K\sum_i r_i^2-2(\sum_i r_i)^2
=2K\sum_i(r_i-\bar r)^2.
\]

Expand each square, sum its two squared terms K times, and use sum_i r_i=K bar(r). Thus all-pair squared loss, normalized by 2K, equals centered least squares. Adding the same penalty ||w||² gives the implemented ridge objective. Pairs do not create K(K-1) independent observations: the centering matrix has rank K-1. Pointwise regression uses the same features, labels and penalty with a global intercept; the relative version removes a separate scalar offset in each development context. It does not remove arbitrary shared latent-vector error.

## DAC-M2: simultaneous differences imply a finite-pool regret bound

Let corrected scores be s_i and symmetric nonnegative radii r_ij, with r_ii=0. Suppose **simultaneously for all i,j**

\[
c_i-c_j\le s_i-s_j+r_{ij}.
\]

Define U_i=max_j(s_i-s_j+r_ij), including the exact self term zero, and select i_hat in argmin_i U_i. For each fixed i,

\[
c_i-\min_j c_j=\max_j(c_i-c_j)\le U_i.
\]

Taking i=i_hat gives realized latent-cost regret at most min_i U_i. This is a standard maximum/comparator argument. For arbitrary radii this is an upper-regret surrogate: cycle constraints may make a stated pair bound unattainable. For our specific metric radii, DAC-M5 below establishes exact minimax regret over the coherent difference-band uncertainty set. That set need not equal physically realizable model errors. No closed-loop or physical-regret guarantee follows.

If r_ij=r>=0 for every nonself pair, a nominal minimum-score candidate also minimizes U. To see this, write the smallest and second-smallest scores as a<=b. The best candidate has U=max(0,a-b+r); every other candidate has U=s_i-a+r>=b-a+r, which is at least the best candidate's U. Equal scores are handled by stable tie rules. A uniform scalar uncertainty addition therefore cannot establish useful new selection behavior. Varying, calibrated pair scales can change selection, but need not improve it.

## DAC-M3: context-level split calibration, conditional validity only

Fit features and coefficients on development episodes. Define V=I+sum f f^T on standardized development features (centered within contexts for the relative fit). The scales are a_i=sqrt(1+f_i^T V_point^-1 f_i) and a_ij=sqrt(1+(f_i-f_j)^T V_relative^-1(f_i-f_j)); set a_ii=0. These positive normalizers are fixed before calibration. They are not estimated standard deviations.

For a calibration context use the maximum absolute pointwise error divided by a_i, or maximum absolute pairwise-difference error divided by a_ij. With n=9 calibration contexts and alpha=.1, the split-conformal order is ceil((n+1)(1-alpha))=9 among the nine scores plus infinity: q is their maximum. Radii are q times their respective scales.

Conditional on development, **if** calibration and a fresh context are exchangeable and the entire shortlist-generation/label map is fixed, the fresh max score's rank among ten is uniform in the no-tie case and conservative with ties. Hence all 16 pointwise bounds or all 240 ordered nonself pair bounds hold jointly with probability at least .9, over context sampling and calibration. This is marginal over contexts, not conditional on one observed state. Within-context CEM adaptation is allowed only as part of that fixed map. Treating 240 pair residuals as 240 exchangeable calibration units would be invalid.

Our deterministic source-order split does not demonstrate population exchangeability. Modified controllers also visit states absent from initial-context calibration. We therefore report empirical coverage, with no certified selected-plan, repeated-replanning, safety or population coverage claim. Published conformal MPC safety/recursive-feasibility theorems require additional dynamics, constraints and exogenous-trajectory assumptions not supplied here.

The independence/exchangeability premise concerns the **entire learned map**, including the pretrained checkpoint. Disjoint episodes for the small calibration module do not repair possible world-model training overlap. The published pairs come from the source training archive; no checkpoint-training holdout certification is available here.

## DAC-M4: physical regret needs a separate readout relationship

Let h_i be an application physical cost and suppose a>0,b,eta>=0 satisfy |h_i-(a c_i+b)|<=eta for every shortlisted plan. If j minimizes h, then

\[
h_i-h_j\le a(c_i-c_j)+2\eta
\le a(c_i-\min_k c_k)+2\eta.
\]

The first inequality uses the two error bounds; the second uses c_j>=min_k c_k. Combined with DAC-M2 this gives h-regret<=a U_i+2eta under the stated finite-pool assumption. **That assumption is not established for PushT NGC, the physical proxy, or binary success.** The oracle headroom experiment checks empirical alignment; correlation does not prove this inequality or representation sufficiency.


## DAC-M5: the chosen radii define an exact difference-band minimax problem

Write standardized features as f_i in R^28, V as the positive definite development Gram matrix, and q>=0 as the calibrated radius. For i!=j, r_ij=q sqrt(1+(f_i-f_j)^T V^-1(f_i-f_j)); r_ii=0. Define t_i=(V^-1/2 f_i, e_i/sqrt(2)) in R^(28+K), where e_i is the i-th coordinate vector. The squared distance between two distinct e_i/sqrt(2) is1. Consequently r_ij=q ||t_i-t_j||, including i=j. These radii obey the triangle inequality; q=0 gives a pseudometric.

Consider the coherent set E={e in R^K: |e_i-e_j|<=r_ij for all i,j}, and costs c=s+e. For fixed i,j, choose e_k=r_kj. The reverse triangle inequality gives |e_k-e_l|<=r_kl, so e belongs to E and e_i-e_j=r_ij. Thus each pair bound is attainable. A maximum over finitely many j commutes with a supremum over E:

\[
\sup_{e\in E}\{s_i+e_i-\min_j(s_j+e_j)\}
=\max_j\{s_i-s_j+\sup_{e\in E}(e_i-e_j)\}
=\max_j(s_i-s_j+r_{ij})=U_i.
\]

The maximizers for different j need not coincide. The selected action therefore solves exact minimax regret over this difference-band set. A common offset is unconstrained, but irrelevant to regret; a nonnegativity requirement on all costs can be met by increasing this offset. Additional physical-realizability or bounded-support constraints could shrink the set and change the optimizer.

This is a **standard consequence**, not a new theorem: distance-to-anchor functions are1-Lipschitz; the same distance-envelope construction underlies McShane–Whitney extension. Heinonen, *Lectures on Lipschitz Analysis*, §2.2, Theorem2.3 and its proof, p.5, was inspected through the indexed primary university text. The1934 McShane publisher PDF was inaccessible, so no claim of inspecting that original proof is made. This clarification changes the interpretation, not the predeclared selector or radius.

## DAC-M6: the published workload proxy is not native goal distance

Let a(x) be the pusher position, b(x) the T centroid, and D(x,g) the RMS displacement of corresponding block points. The source proxy is h(x,g)=||a(x)-b(x)||+D(x,g). Substitution at the exact target gives h(g,g)=||a(g)-b(g)||, because D(g,g)=0. This is generally positive, so h does not satisfy the zero-diagonal property of a distance to the supplied goal. Lower h need not mean smaller native joint position/angle error. The explicit pair5 witness is recorded in the native-goal audit; it does not prove representation ambiguity.

Classification: **standard consequence of the published definition**, not a new counterexample theorem. Primary provenance is the pinned author `analysis/physical.py`, `distance`, `tee_centroids` and `block_displacement`; the native `PushT.eval_state` defines the different success criterion. Direct substitution fully establishes the conclusion. Our use of h as the development gate was prospectively fixed, but this post-hoc validity check limits that gate's scientific interpretation. The gate and its raw outcome remain unchanged.

## Empirical hypothesis and falsification

The testable hypothesis is that fitting within-context differences, followed by independently calibrated nonuniform pairwise bounds, improves physical decisions beyond matched pointwise and pessimistic-score correction. Oracle headroom is necessary evidence for this chosen residual target, not sufficient evidence of learnability. Failure of the frozen development gate, failure to generalize ranking/regret, lack of physical improvement, or excessive cost falsifies the corresponding bounded claim. No architecture change follows automatically.

Final empirical status: the frozen8-context proxy gate failed; post-hoc native errors slightly improved under realized-NGC selection. No fitting/evaluation followed. The hypothesis remains unresolved for meaningful native closed-loop improvement. See the scientific report.

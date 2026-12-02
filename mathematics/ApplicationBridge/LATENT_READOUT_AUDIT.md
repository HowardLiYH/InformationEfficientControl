# Frozen latent representations: information, readout and decision reliability

**Status:** standard consequences and an independently derived specialization/counterexample; no originality-certified theorem. The numerical companion executes the published NGC cost, not a new model. [Provenance](../../literature/MATHEMATICAL_PROVENANCE.md) records the prior-art assessment.

## 1. What exactly needs to be distinguished?

A representation may retain everything needed to choose an action while a particular distance on that representation ranks actions poorly. Conversely, a better distance cannot recover information that the observations never contained. Prediction error introduces a third, separate problem. This distinction is the useful connection to Learning Allocation's separation of nominal capacity from usable competence.

Let the physical state be (x_t\in\mathcal X), observation (o_t=h(x_t)), and available history (H_t=(o_{0:t},u_{0:t-1})). A frozen encoder maps an image to (z_t=E(o_t)\in\mathbb R^d); LeWM's predictor additionally receives a short action/frame history. A terminal goal has latent (g=E(o_g)). For a candidate action sequence (U), distinguish:

- (x_H(U)): actual physical terminal state;
- (z_H(U)=E(h(x_H(U)))): actual encoded terminal observation;
- (\widehat z_H(U)): model prediction;
- (J(U)=\ell(x_H(U),x_g)): a prescribed physical terminal objective;
- (C(z_H(U),g)): representation/readout proxy; and (C(\widehat z_H(U),g)): the planner's score.

The graph and goal are fixed throughout the local arguments below. All norms are Euclidean. These arguments concern a terminal score and a specified candidate set, not infinite-horizon stability, cumulative closed-loop regret or hard safety.

## 2. Information sufficiency is not metric calibration (AB-M1)

For an exact deterministic statistic (z=\phi(H)), a target quantity (v(H)) factors as (v=\bar v\circ\phi) **if and only if** (v) is constant on every fiber (\{H:\phi(H)=z\}). Necessity follows by substituting equal representations. For sufficiency, define (\bar v(z)) using any history in that fiber; constancy makes the definition independent of the choice. This is elementary quotient/factorization mathematics, not new representation theory.

The target matters. Factoring one optimal controller is weaker than predicting every transition or recovering the entire physical state. In the linear fully observed case (z=Lx), (u=Kx) factors through (z) precisely when (\ker L\subseteq\ker K). Exact reduced dynamics also require (LA=A_zL) and (LB=B_z); cost, uncertainty and constraints require their own compatibility. The frozen [R3A appendix](../R3A/LINEAR_REPRESENTATIONS.md) already proves these distinctions, including the restricted regret-preserving case. For partially observed stochastic control, information-state/belief and approximate-information-state results are the stronger prior art; an instantaneous image is not automatically a sufficient state.

Even an invertible (E) does not force (\|E(o)-E(o_g)\|^2) to equal physical control cost. Under (z=Tx), a quadratic physical cost needs the transformed weight (T^{-T}QT^{-1}), not an arbitrary identity matrix. This is a standard coordinate-change observation; no neural guarantee follows.

## 3. A familiar comparison inequality, with every missing quantity exposed (AB-M2)

Fix a finite nonempty candidate set (\mathcal U), and let (U^*\in\arg\min_{U\in\mathcal U}J(U)). Suppose for every candidate

$$
 |J(U)-C(z_H(U),g)|\le\alpha,\qquad
 |C(z_H(U),g)-C(\widehat z_H(U),g)|\le e.
$$

The first assumption is **physical-score calibration**. The second is **prediction error after the readout**. Neither is supplied by average held-out latent MSE. If the returned sequence satisfies

$$
 C(\widehat z_H(\widehat U),g)
 \le \min_{U\in\mathcal U} C(\widehat z_H(U),g)+\delta,
$$

then, adding the two error bounds on each of the compared candidates,

$$
\begin{aligned}
J(\widehat U)
&\le C(\widehat z_H(\widehat U),g)+\alpha+e\\
&\le C(\widehat z_H(U^*),g)+\delta+\alpha+e\\
&\le J(U^*)+2(\alpha+e)+\delta.
\end{aligned}
$$

Each line uses, respectively, calibration/prediction error, the assumed optimization gap, then calibration/prediction error on the comparator. A unique physical candidate gap exceeding (2(\alpha+e)+\delta) forces the same choice. Candidate-specific error sums give the corresponding tighter pairwise comparison.

This is a **standard consequence** of the two-comparator argument, explicitly present for norm costs in You et al. (2026), Appendix F.6.2, Theorem D4(i)–(ii). Subramanian et al. (2022), Definition 7/Theorem 9, provide a broader dynamic-programming result with reward error and transition discrepancy weighted by value-function regularity. Our inequality is not a new performance certificate.

For (C(z,g)=\|z-g\|), reverse triangle gives (e\le\eta) when (\|z-\widehat z\|\le\eta). For squared distance,

$$
 |\|z-g\|^2-\|\widehat z-g\|^2|
 \le (\|z-g\|+\|\widehat z-g\|)\eta.
$$

NGC is neither of these globally. A CEM run also does not certify a global optimizer over all admissible controls; even the final elite-mean candidate need not minimize the set of previously sampled scores. A finite-pool claim must include the returned candidate and its actual residual gap. A terminal-distance guarantee is not automatically a success-threshold, trajectory-constraint or closed-loop guarantee.

## 4. The released NGC readout need not be continuous (AB-M3)

Write (V=\{v_i\}_{i=1}^N\subset\mathbb R^d), graph distances (D_{ij}), nearest-four index set (A_4(q)), and distance to the 15th nearest node (r_{15}(q)). The published algorithm, in exact arithmetic, is

$$
C(q,g)=\begin{cases}
\|q-g\|,&\|q-g\|\le\min\{r_{15}(q),r_{15}(g)\},\\
\displaystyle\min_{i\in A_4(q),\,j\in A_4(g)}
\big(\|q-v_i\|+D_{ij}+\|v_j-g\|\big),&\text{otherwise}.
\end{cases}
$$

**Our failed initial conjecture:** because graph distance is a metric, the entire readout might be globally 1-Lipschitz in the terminal latent. The graph metric alone does not imply this property for the query-dependent attachment and hard switch. The NGC authors do not claim this global bound.

**Exact witness.** Take (d=2,N=16,g=(0,0)). Four nodes are

$$
(.80,0),\;(.82,0),\;(.84,0),\;(.86,0),
$$

and the other twelve are the equally spaced unit-circle points ((\cos(2\pi j/12),\sin(2\pi j/12))), (j=0,\ldots,11). Keep the published mutual-15 rule and four anchors. The graph is complete. Its shortest-path distances equal chord lengths: direct edges attain them and the triangle inequality excludes a shorter path. In particular, there are no bridging artifacts.

The goal's four anchors are precisely the positive-axis nodes and (r_{15}(g)=1). Set (q_-=(-1+\epsilon,0)) and (q_+=(-1-\epsilon,0)), with small positive (\epsilon). At both queries the 15th-node distance exceeds 1 (already four positive-axis nodes lie farther than 1). Thus the local branch selects (q_-), giving

$$
C(q_-,g)=1-\epsilon.
$$

At (q_+), the graph branch applies. The unit-circle node ((-1,0)) is one of the query anchors, and the goal anchor ((.8,0)) gives the route

$$
\epsilon+1.8+.8=2.6+\epsilon.
$$

Every permitted route through a goal anchor ((a,0)), (a\ge.8), has length at least

$$
\|q_+-(a,0)\|+\|(a,0)-g\|
=1+\epsilon+2a\ge2.6+\epsilon
$$

by triangle inequality. Therefore this route is optimal, and

$$
\frac{|C(q_+,g)-C(q_-,g)|}{\|q_+-q_-\|}
=\frac{1.6+2\epsilon}{2\epsilon}\longrightarrow\infty.
$$

The right-hand limit at ((-1,0)) differs by 1.6 from the direct-branch value. This disproves continuity and every finite global Lipschitz constant for this instance. It is a synthetic mathematical counterexample, **not evidence that a trained Reacher encoder produces these nodes**.

The issue is not a small graph budget. Add 4,984 nodes far from these sixteen (for example on a short segment near ((100,100))). The original nodes remain each other's 15 nearest neighbors; goal/query attachments are unchanged. Their direct edges cannot be shortened by any added path, again by triangle inequality. The same witness therefore embeds in a 5,000-node graph without changing the published neighbor/anchor settings. This extension is analytical; no 5,000-node experiment was run.

The official float32 code shows cost jumps approximately 1.62, 1.602 and 1.6001 at query distances .02, .002 and .0002. The first verification run failed an unnecessarily strict numerical agreement assertion near a coincident node. The source documents cancellation in matrix-product `cdist`; all discrepancies are retained, not relabeled as exact arithmetic. The second run checks the jump and reports the float64 disagreement explicitly. The mathematical proof, not this finite set, establishes discontinuity.

## 5. A conditional local result survives (AB-M4)

Fix (g,V,D) and a query (q). Let (d_{(j)}(q)) be its ordered node distances, define

$$
 f(q)=\|q-g\|-\min\{d_{(15)}(q),d_{(15)}(g)\},\quad
 m(q)=\min\left\{\frac{|f(q)|}{2},\frac{d_{(5)}(q)-d_{(4)}(q)}2\right\}.
$$

If (\|\Delta\|<m(q)), the readout obeys

$$
 |C(q+\Delta,g)-C(q,g)|\le\|\Delta\|.
$$

**Proof with the conditions exposed.** Each node-distance function is 1-Lipschitz by reverse triangle. If every list entry changes by at most (\eta=\|\Delta\|), its (j)-th order statistic also changes by at most (\eta): at least (j) old entries remain below the old (j)-th value plus (\eta), and the reverse argument supplies the lower bound. Hence (f) is at most 2-Lipschitz. The inequality (2\eta<|f(q)|) prevents a local/graph branch change.

For any old anchor (i) and nonanchor (j), their new distance gap is at least (d_{(5)}(q)-d_{(4)}(q)-2\eta>0). Thus the nearest-four set cannot change. Within the direct branch reverse triangle gives the result. Within the graph branch each permitted route has the form (\|q-v_i\|+b_{ij}), where (b_{ij}) is fixed; each is 1-Lipschitz. The minimum over this fixed finite set is 1-Lipschitz: evaluate at a minimizer for one endpoint to obtain one inequality, then exchange endpoints for the reverse inequality. This completes the proof.

This sufficient radius is conservative and can be zero at ties. Anchor stability is unnecessary if a whole neighborhood stays in the direct branch; the displayed formula deliberately provides one common sufficient condition. Graph shortest paths may change which route is minimal without invalidating the bound when the set of available routes stays fixed. Goal error, graph updates and finite-precision branching need separate bounds. Twelve deterministic perturbation checks corroborate, but do not prove, the result.

## 6. Established mathematics already explains the local bound (AB-M5)

For any fixed finite index set and real constants (b_i), (F(q)=\min_i(\|q-v_i\|+b_i)) is globally 1-Lipschitz by the same argument. This is the infimum-of-Lipschitz-functions ingredient in the McShane–Whitney extension proof; see Heinonen, Koskela, Shanmugalingam and Tyson, *Sobolev Spaces on Metric Measure Spaces*, §4.1, p.104, equation (4.1.2). No new technique is required.

Do not infer that attaching to **all** graph nodes solves the control problem. Graph node costs need not be 1-Lipschitz in ambient distance; the lower envelope can undercut intended geodesic values and fail to interpolate the graph. It may restore regularity while losing the very geometric information NGC exploits. No alternative objective has been implemented or proposed as a superior method here.

## 7. Observation and task must agree before blaming the encoder (AB-M6)

The native Reacher criterion compares unwrapped shoulder coordinates. The shoulder is an unlimited hinge: (q_1) and (q_1+2\pi) have the same physical configuration/image, but different raw coordinate errors. A deterministic image encoder cannot distinguish them. This is a direct instance of AB-M1, and is already explicitly discussed and addressed in NGC Appendix A.3 and `evaluation/reacher.py` (attributed there to INTACT). A longer history needs an initial winding reference to recover absolute turns; history alone does not universally remove this symmetry.

We retain the original and amended protocols separately. No benchmark criterion was changed in this investigation. The observation-aliasing fact is established prior art, not a discovered neural failure or a new contribution.

## 8. What remains unresolved?

The synthetic discontinuity does not establish a practical Reacher bottleneck. Its author-released main results are nearly saturated under NGC. The consequential open empirical question is whether **actual** planning queries have small branch/anchor margins relative to independently measured prediction error, and whether these events cause physically worse decisions after strong existing readouts and state-estimation controls are accounted for.

Answering that question requires candidate-level latent/physical rollout records, calibrated error estimates on planning queries, matched classical observation access and separate search diagnostics. The released outcome archive omits those records. A paper contribution has not been established; the next proposal is a narrowly defined measurement/validation decision, not an automatic new learner.

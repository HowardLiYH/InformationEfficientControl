# Conditional connection: sufficient linear state representations

This appendix answers the [user amendment](../../governance/R3A_LATENT_CONNECTION_AMENDMENT.md) within the existing regret-radius question. It introduces no learning architecture or second research target. The deductions below are standard linear-algebra/control consequences and locally worked examples, not originality claims. No latent models were trained.

## 1. Which notion of sufficiency is needed?

A representation can preserve the chosen robust decision without preserving the physical state, dynamics, costs or safety. These notions must be separated. In R3A's cases where zero feedback is minimax, even a constant representation can implement that decision. This does **not** imply that an empty state is near-optimal on every compatible plant: the positive regret radius measures exactly that possible performance loss.

Let $z=Lx$, with fixed full-row-rank $L\in\mathbb R^{r\times n}$, $r<n$. A latent static gain $G\in\mathbb R^{m\times r}$ implements $K=GL$. Thus the latent controller class is a subset of the original gain class. With the original plant-specific comparator unchanged, its radius $r_L(D)$ satisfies

$$r_L(D)\ge r(D).$$

Equality means this representation loses no value for the specified robust decision problem. It does not by itself mean $z$ is a Markov state or that either radius is small.

## 2. A necessary control-performance condition from R3A

Let $\Pi_L=L^\dagger L$ be the orthogonal projector onto the row space of $L$. Every representable gain satisfies $K(I-\Pi_L)=0$. D4's performance-difference lower bound therefore implies, for each compatible plant,

$$J_\theta(GL)-J_\theta^*
\ge\mu\|GL-K_\theta^*\|_F^2
\ge\mu\|K_\theta^*(I-\Pi_L)\|_F^2,
\quad \mu=\lambda_{\min}(M_0)\lambda_{\min}(R).$$

The second inequality follows by orthogonally splitting the columns into the retained and discarded subspaces. Consequently a common latent controller with worst regret at most $\varepsilon$ requires

$$\sup_{\theta\in\Sigma(D)}\|K_\theta^*(I-\Pi_L)\|_F
\le\sqrt{\varepsilon/\mu}.\tag{L1}$$

For exact plant-wise optimality, every compatible optimal gain must factor through the same $L$. Equivalently, $\ker L\subseteq\bigcap_\theta\ker K_\theta^*$. This is a **necessary state-direction condition**, not a sufficient uncertainty condition: even when each individual optimal gain factors through $L$, their retained gains may disagree, preventing a single common near-optimal controller.

A conditional sufficient performance bound also follows from D4. If one common representable gain is robustly stable, $\|W_{\theta,K}\|_2\le w$, $\|H_\theta\|_2\le h$ uniformly, and $\sup_\theta\|K-K_\theta^*\|_F\le d$, then its worst regret is at most $whd^2$. D7 shows why the uniform sensitivity assumptions cannot be removed. Neither inequality supplies an encoder-learning algorithm or establishes a minimal representation dimension.

## 3. Exact reduced dynamics require a common invariant kernel

For a given plant, a closed reduced model exists for every state and action exactly when

$$LA=A_zL,\qquad LB=B_z.\tag{L2}$$

The second equation defines the reduced actuator. The first holds for some $A_z$ if and only if $\ker L$ is invariant under $A$.

For necessity, two states differing by $v\in\ker L$ have the same $z$; their next representations differ by $LAv$. This must be zero. For sufficiency, choose any right inverse $V$ with $LV=I_r$ and write $x=VLx+(I-VL)x$. The second term lies in $\ker L$, so $LAx=LAVLx$ and $A_z=LAV$. Invariance makes this independent of the chosen right inverse.

For an uncertain family, the **same** kernel must be invariant for every compatible $A$. Different plant-wise projections do not define one usable representation. The exact reduced uncertainty is the image

$$\Sigma_z=\{(A_z,LB):(A,B)\in\Sigma(D),\ LA=A_zL\}.$$

One must preserve joint parameter relationships in this image. Fitting arbitrary reduced models to $(LX_-,U_-,LX_+)$ can produce a larger class than the image of the original data and physical prior. Replacing it by a single nominal model discards uncertainty; enlarging it may add conservatism. Neither operation is automatically an equality of regret problems.

If observations are $y=Cx$, a memoryless linear implementation $z=Hy$ further requires $L=HC$. Otherwise current observations cannot determine $Lx$. A history-dependent filter or information state is a different contract. This is especially relevant to LQG, where the state estimate generally depends on observation and action history.

## 4. Cost preservation is stronger than dynamics preservation

For exact stage-cost preservation by a quadratic latent cost one needs

$$Q=L^TQ_zL,\qquad x^TQx=z^TQ_zz.$$

With the principal R3A assumption $Q\succ0$, this is impossible when $r<n$: a nonzero $v\in\ker L$ has $v^TQv>0$ but $(Lv)^TQ_z(Lv)=0$. We must not silently weaken $Q$ to manufacture a low-dimensional result. The fact that $A=aI$ admits many invariant kernels does not remove this cost obstruction.

There is, however, a valid distinction between preserving absolute cost and preserving **excess** cost. Suppose a common invertible coordinate change gives, for every compatible plant,

$$z^+=A_z z+B_z u,\qquad w^+=A_w w,$$

with $A_w$ Schur, $Q=\operatorname{diag}(Q_z,Q_w)\succ0$ in these coordinates, and $R\succ0$. The discarded state is autonomous, receives no input, and is decoupled from the retained state. For any factored gain $u=Gz$,

$$J_\theta(G)=J_{z,\pi(\theta)}(G)+h_\theta,
\qquad J_\theta^*=J_{z,\pi(\theta)}^*+h_\theta,$$

where $h_\theta$ is the finite uncontrolled $w$ cost. Known-plant LQR ignores $w$ because it cannot affect either controlled dynamics or future input-dependent cost. Subtracting gives exact plant-wise regret equality. Taking the supremum over the exact image $\Sigma_z$ and infimum over factored robust gains gives

$$r_L(D)=r(\Sigma_z).\tag{L3}$$

This remains valid if $h_\theta$ is unknown or varies between plants: it cancels **within the same plant**, before taking any supremum. It does not require equating worst absolute costs across plants.

To compare with the unrestricted full-state static controller class, add that the initial second moment has zero $z,w$ cross block. For $u=Gz+Hw$, the full closed loop is block triangular; stability implies $A_z+B_zG$ stable. Decompose the response into the component driven by $z_0$ and that driven by $w_0$. Their expected quadratic cross terms vanish by the cross-second-moment assumption. The latter component adds nonnegative controlled-state/input cost, while the autonomous $w$ cost is unchanged. Setting $H=0$ therefore weakly improves every plant's cost simultaneously. Under this additional condition, $r(D)=r_L(D)=r(\Sigma_z)$. Without it, (L3) alone should not be reported as equality for every full-state controller.

**Small example.** Let $A=\operatorname{diag}(1/2,1/3)$, $B=(b,0)^T$, $|b|\le\beta$, $Q=M_0=I_2,R=1,L=[1\ 0]$. The discarded cost is $h=1/(1-1/9)=9/8$. The original zero-gain cost is $4/3+9/8$ and the known-plant optimum is $p(b)+9/8$. Their difference is $4/3-p(b)$, exactly the scalar reduced regret; D5 therefore gives radius $4/3-p(\beta)$. No reconstruction of $w$ is necessary to preserve this regret, but its absolute cost has not vanished.

This is an explicitly structured family. The principal full actuator ball permits input into discarded directions and does not satisfy the autonomous-hidden-state assumptions. Thus it cannot be reduced this way merely by choosing a projection after the fact.

## 5. Constraints and noise need separate preservation arguments

A state constraint $H_xx\le h$ can be checked exactly from $z$ for all states in an unrestricted fiber only if its relevant row functionals factor through $L$: $H_x=H_zL$ (or, more generally, the feasible set is a union of complete fibers). Pure input constraints are preserved when the action itself is unchanged. If a discarded component is constrained, the representation needs additional information about it, such as a verified invariant set and a robust fiber-wise constraint check. A regret-preserving representation can still lose safety information.

For example, states $(0,0)$ and $(0,2)$ have identical $z=x_1$ but different feasibility for $|x_2|\le1$. No deterministic function of $z$ alone can distinguish them.

With stochastic dynamics, $L$ also pushes forward the noise law and its correlations; with bounded disturbances, it pushes forward the full admissible disturbance set and temporal assumptions. Dropping correlated hidden uncertainty or replacing it by independent noise changes the problem. With partial observation, an estimator's uncertainty affects cost and chance constraints; a point estimate alone is not generally sufficient. R3A proves none of those noisy/constrained extensions.

An approximate representation requires uniform control of achieved-cost error, comparator error and feasibility. If, after removing a common plant-wise offset $h_\theta$, those first two errors are bounded by $\delta_J$ and $\delta_*$ for a matched controller class and exact uncertainty image, then the corresponding regret radii differ by at most $\delta_J+\delta_*$. This follows by subtracting costs, then taking supremum and infimum. Small prediction or reconstruction error alone supplies none of these uniform bounds.

## 6. Closest named prior art and limits of this connection

- **Embed to Control (Watter et al., NeurIPS 2015).** The [published paper](https://papers.nips.cc/paper_files/paper/2015/file/a1afc58c6ca9540d057299ec3016d726-Paper.pdf), §§2.1–2.3, formulates image-based latent dynamics with reconstruction, locally linear transitions and a latent quadratic control objective. We read that formulation; its empirical architecture is not reproduced. It does not make (L1)–(L3) novel or certify our uncertainty/constraint contract.
- **Predictive Coding for Locally-Linear Control (Shu et al., ICML 2020).** [Published paper](https://proceedings.mlr.press/v119/shu20a.html), §3, Lemmas1–2: predictive-information and consistency arguments support a decoder-free approach. Crucially the control comparison in §3.2 uses the representation-induced proxy cost $c_E$, with bounded-cost/distribution assumptions. It does not automatically preserve a separately prescribed physical cost or hard constraints. Statements and formulation read; supplementary proofs not independently reconstructed.
- **Can Direct Latent Model Learning Solve LQG? (Tian et al., L4DC 2023).** [Published paper](https://proceedings.mlr.press/v211/tian23a.html), Assumptions1–5, Proposition2, Theorem4: finite-horizon time-varying LQG, stability, quantitative controllability, cost observability and regularity. Its representation is linear in **history**, and multistep cost prediction is central. Theorem4 separately bounds representation and controller quality; the following paragraph leaves their combined policy analysis as a conjecture in this short version. We read these statements/proof sketch, not the technical-report appendix. The [2026 Part II](https://arxiv.org/abs/2603.07437v1) is an infinite-horizon follow-up reporting an added end-to-end guarantee; abstract/version record screened only. It is not assumed identical to the 2023 theorem.

The connection is therefore a mathematical criterion to investigate later: preserve the information needed for the control decision and its uncertainty guarantee, rather than equating latent reconstruction with task sufficiency. It is **not** evidence that a new encoder–decoder architecture is needed. The sole current open target remains (C*).

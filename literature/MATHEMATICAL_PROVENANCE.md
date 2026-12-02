# Mathematical provenance — ApplicationBridge

Permanent requirement: every substantive statement is classified, attributed and checked against stronger existing results. Independent derivation does not establish originality. This branch starts from accepted R3A and does not overwrite the separate [R3B provenance register](https://github.com/HowardLiYH/InformationEfficientControl/blob/34d35994b2848376ce42bd73f1f55e43db662bef/literature/MATHEMATICAL_PROVENANCE.md). R3B's comparisons with *Optimal Policy With Noisy Sufficient Statistics*, *Cautious Optimization via Data Informativity*, *Controller Identifiability*, matrix alignment and Riccati perturbation remain at that immutable snapshot.

Historical R1/R2A/R2B/R3A claims retain their existing [theorem comparison](THEOREM_COMPARISON.md), [R2B register](R2B_TARGETED_REVIEW.md) and [R3A novelty audit](R3A_NOVELTY_AUDIT.md). Their code and numerical checks were not rewritten or rerun. The statements below are proved or formulated in the [readout audit](../mathematics/ApplicationBridge/LATENT_READOUT_AUDIT.md).

## AB-M1 — Factorization through a representation

- **Statement:** (v=\bar v\circ\phi) exists iff (v) is constant on every fiber of (phi); for linear maps, (K=GL) exists iff (\ker L\subseteq\ker K).
- **Assumptions:** deterministic maps with target defined on the represented history set; the linear equivalence uses finite-dimensional real vector spaces. Stochastic belief sufficiency requires additional conditional-law statements.
- **Classification:** **established / standard consequence**.
- **Ingredients/references:** elementary quotient linear algebra; frozen R3A `LINEAR_REPRESENTATIONS.md` §§1–2; Subramanian et al., [JMLR 2022](https://www.jmlr.org/papers/volume23/20-1165/20-1165.pdf), Definition 3/Theorem 5 for the stronger sequential information-state framework. Definition/conditions inspected; not claiming all stochastic theory follows from the elementary factorization.
- **Implication/proof:** standard mathematics already implies the conclusion; direct two-direction proof given. No novel theorem.
- **Uncertainty/significance:** no originality uncertainty worth promoting for this elementary statement. It prevents conflating physical-state recovery, controller sufficiency and choice of latent metric.

## AB-M2 — Physical finite-candidate regret comparison

- **Statement:** if (|J-C(z,g)|\le\alpha), (|C(z,g)-C(\widehat z,g)|\le e) uniformly on a fixed candidate set and the returned score is within (delta) of its minimum, then (J(\widehat U)-\min J\le2(\alpha+e)+\delta). A unique true candidate gap exceeding this bound forces the same choice.
- **Assumptions:** the same finite nonempty candidate set and physical objective; fixed goal; true/model scores and optimizer residual as defined. Does not assume average prediction error supplies the uniform premises.
- **Classification:** **standard consequence**.
- **Closest sources/locations:** You et al., [2607.10362v1](https://arxiv.org/html/2607.10362v1), Appendix F.6.2, Theorem D4(i)–(ii), equations (57)–(58), proof read. Mostafa, [Vacuity Barrier v1](https://www.preprints.org/manuscript/202610.1780), Theorem 2/Remark 2 and Appendix B (A18), statement/proof read. Subramanian et al., Definition 7/Theorem 9 pp.15–18 is a stronger dynamic-programming comparison; induction proof read.
- **Implication/proof:** existing two-comparator arguments directly imply our bound after adding calibration and optimizer residual. Three-line independent derivation supplied. No new technique or theorem claim.
- **Remaining uncertainty/significance:** physical calibration and coverage on adaptive planning queries are missing in the available evidence. The result separates those missing premises instead of hiding them in “small latent MSE.” It supplies no global CEM optimality, closed-loop safety or nonlinear LQR guarantee.

## AB-M3 — Global regularity of the published NGC cost

- **Statement being tested:** for all fixed graphs/goals, the published NGC readout is globally 1-Lipschitz in its query. **Disproved:** the exact graph in audit §4 yields (C(q_+)-C(q_-)=1.6+2\epsilon), while (\|q_+-q_-\|=2\epsilon\to0). It is not even continuous at the boundary. The witness can be embedded in a 5,000-node graph with unchanged 15-neighbor/four-anchor rules.
- **Assumptions:** Euclidean nodes, complete mutual-15 graph on the specified sixteen nodes, four goal anchors on the positive axis, twelve unit-circle nodes; the distant-node extension leaves local neighbors/direct edges unchanged. Exact arithmetic theorem; separate float32 source diagnostic.
- **Classification:** **disproved conjecture**, with an **independently derived specialization/counterexample**. This was our conjecture, not a theorem asserted by NGC's authors.
- **Ingredients/references:** NGC [2610.25013v1](https://arxiv.org/html/2610.25013v1), Eq. (2)/Algorithm 1, Appendix A.2; pinned `ngc/graph.py` and `ngc/cost.py`. Triangle inequality, shortest-path lower bound and discontinuity of a piecewise function whose limits do not agree. Classical metric analysis and the next entry explain why metric properties on graph nodes do not transfer automatically through a changing attachment set.
- **Implication/proof:** hand proof gives matching upper/lower route lengths and exact one-sided limits; published source executed at three perturbation scales. Sixteen-node size is an analytical convenience, not a weakened benchmark. The 5,000-node extension is proved analytically, not empirically simulated.
- **Novelty uncertainty:** exact witness not located in targeted searches; generic switching/nearest-neighbor discontinuity is standard. No completed originality certification, independent external proof review or paper-contribution claim.
- **Scientific significance:** blocks an invalid import of norm-based error certificates to this readout. It does **not** establish real-encoder failure, safety violation or a need to replace NGC.

## AB-M4 — Sufficient local readout margin

- **Statement:** for fixed graph and goal, with (f(q)=\|q-g\|-\min(d_{(15)}(q),d_{(15)}(g))), every (|\Delta|<\min\{|f(q)|/2,(d_{(5)}(q)-d_{(4)}(q))/2\}) satisfies (|C(q+\Delta,g)-C(q,g)|\le\|\Delta\|).
- **Assumptions:** positive displayed margins, Euclidean norm, fixed finite graph and goal, exact arithmetic. No updates, uncertain goal or finite-precision certificate. Ties can make this sufficient radius zero.
- **Classification:** **independently derived specialization of standard consequences**.
- **Ingredients/references:** reverse triangle; order statistics are nonexpansive under uniform entry perturbations; nearest-neighbor gap preserves the anchor set; fixed infima of equally Lipschitz functions. [Heinonen et al. textbook](https://homepages.uc.edu/~shanmun/book.pdf), §4.1 p.104, McShane–Whitney extension proof/Eq. (4.1.2), read in full. NGC Eq. (2)/source supplies the specialized branching formula.
- **Implication/proof:** established ingredients directly imply the conclusion; elementary proof in audit §5, twelve local numerical checks. Thus the algebraic certificate is not promoted as a new theorem.
- **Novelty uncertainty/significance:** exact packaging for NGC may be undocumented, but originality and nonvacuous empirical utility are unresolved. The radius is sufficient, not a necessary-and-sufficient characterization or an optimal bound.

## AB-M5 — Fixed lower envelope and its limitation

- **Statement:** for finite fixed (I) and real constants (b_i), (q\mapsto\min_{i\in I}(\|q-v_i\|+b_i)) is 1-Lipschitz. Without compatible node costs, this envelope need not interpolate graph values.
- **Assumptions:** all terms finite, index set independent of (q), fixed ambient Euclidean metric. Interpolation additionally needs the relevant Lipschitz compatibility of prescribed values.
- **Classification:** **established**.
- **References/location:** Heinonen–Koskela–Shanmugalingam–Tyson, §4.1 p.104, Eq. (4.1.2)/proof and Remark 4.1.4. This is the classical McShane–Whitney construction/ingredient, not an original “regularized graph” idea.
- **Implication/proof:** textbook theorem/proof supplies regularity; direct two-endpoint proof included. Graph geodesic values can differ more than ambient chord distance, so interpolation is not automatic.
- **Significance/uncertainty:** restoring smooth/continuous behavior may erase useful geodesic geometry. No alternative algorithm was implemented or validated.

## AB-M6 — Reacher rotational observation aliasing

- **Statement:** image-equivalent states differing only by a full unlimited-shoulder turn cannot be separated by a deterministic image encoder, while a raw unwrapped-angle goal criterion distinguishes them.
- **Assumptions:** renderer/mechanics invariant to full shoulder turns; no independent absolute-turn reference supplied; criterion compares raw coordinates. This is not a claim about a wrist with joint limits.
- **Classification:** **established application fact / standard consequence**.
- **Closest source/location:** NGC Appendix A.3/Table 4 and pinned `evaluation/reacher.py`, which explicitly attributes the circular comparison to INTACT. The published stable-worldmodel `custom_tasks/reacher.py` uses raw differences. Source read at its exact runtime pin.
- **Implication/proof:** AB-M1 with equal images proves the obstruction. Prior paper already identifies it. No novelty claim; no new rendering experiment performed.
- **Significance:** a benchmark information/metric mismatch must not be reported as learned information loss. Original and alternate protocols remain separate.

## AB-M7 — PC3 continuous-action proof concern

- **Statement:** a deterministic action Dirac law is not absolutely continuous with respect to continuous uniform Lebesgue sampling, because its selected singleton has probability one versus zero. Thus the bounded importance ratio used in supplement A.1 Eq. (3) needs an additional interpretation/condition before we may use it in our setting.
- **Assumptions:** genuinely continuous actions with a nonatomic uniform sampling law, deterministic action selection. Finite discrete actions or explicitly dominated randomized policies differ.
- **Classification:** **standard consequence / unresolved source-proof applicability**, not a newly disproved PC3 theorem.
- **References/location:** [PC3 published supplement](https://proceedings.mlr.press/v119/shu20a/shu20a-supp.pdf), A.1 Eq. (3) and subsequent discussion; [Tao, 245B notes 1 (2009)](https://terrytao.wordpress.com/2009/01/04/245b-notes-1-signed-measures-and-the-radon-nikodym-lebesgue-theorem/), definition of absolute continuity and Radon–Nikodym prerequisite, read. The singleton argument is explicit and independently checked; no textbook theorem number is guessed.
- **Implication/significance:** do not silently import the physical-cost bridge under our continuous-action contract. Supplement A.1 does discuss such a bridge, so a claim that PC3 contains only proxy-cost analysis would be incomplete. Full repair/audit of PC3 is outside this phase.

## AB-H1 — Practical readout sensitivity

- **Conjecture/question:** actual frozen-model planning queries may encounter readout branch/anchor changes at a scale comparable to model error, producing physically important candidate misranking after strong baseline corrections.
- **Classification:** **unresolved**; neither original nor established empirically.
- **Assumptions/evidence needed:** real graph/query latents, physically calibrated scores, matched model/planner/data, actual prediction error and optimizer residual, independent evaluation. Synthetic AB-M3 and missing logs do not establish these premises.
- **Closest work:** NGC geometry/oracle and graph-shortcut analyses, Predictability D4, AIS, Vacuity Barrier's calibration program. These substantially overlap generic formulations. No proof is claimed for the empirical hypothesis.
- **Falsification/significance:** if margins dominate real errors or existing NGC/classical estimation already meets the requirement, there is no justified remedy. Reacher outcome saturation is already strong disconfirming evidence against a new representation learner there.

## Originality and correctness gate

| Item | Correctness status | Existing result already implies it? | Paper contribution status |
|---|---|---|---|
| AB-M1/M2/M5/M6 | Elementary proof/source checked under explicit assumptions | Yes | Not original |
| AB-M3 | Exact proof and source fixture; numerical roundoff failure retained; external review absent | Generic mechanism standard; exact construction independently derived | Not promoted; empirical relevance and originality unresolved |
| AB-M4 | Direct proof and local fixtures | Yes, by standard ingredients | Not promoted |
| AB-M7 | Scoped measure-theoretic objection; full PC3 repair not attempted | Standard absolute-continuity definition | Applicability note only |
| AB-H1 | Untested on real planning queries | Prior frameworks relevant; application answer not established | No contribution established |

Adjacent-field checks included metric geometry/Lipschitz extensions, nearest-neighbor/Voronoi stability, optimization sensitivity, statistical decision comparison, information-state abstraction, system identification, robust control and modern latent-planning calibration. No mathematical result is currently classified as a **verified new contribution** or advertised as a novel algorithm/theorem. Further literature checking must be driven by the exact remaining claim, not another unrestricted survey.


## ApplicationBridge AB1 — applied results

### AB1-M1 — squared-distance perturbation, standard consequence

**Statement/assumptions.** Fixed $g,z,\widehat z\in\mathbb R^d$, Euclidean norm and $C(z)=\|z-g\|^2$; $h=\widehat z-z$. Then

$$
C(\widehat z)-C(z)=2(z-g)^Th+h^Th,
\qquad |C(\widehat z)-C(z)|\le2\|z-g\|\|h\|+\|h\|^2.
$$

**Ingredients/closest reference.** Inner-product expansion and Cauchy–Schwarz, Boyd and Vandenberghe, *Convex Optimization* (2004), AppendixA.1.1 Eq. (A.1) and immediately following inequality, printed p. 633/PDF page 647. The definitions/inequality were read directly. These established facts fully imply the conclusion; a general smoothness theorem is unnecessary. Independent algebra and the five saved finite inputs were checked. **Classification: standard consequence; no novelty uncertainty or claim.** Significance: a valid L2 baseline sensitivity check, without transferring the NGC local 1-Lipschitz bound to a squared cost.

### AB1-M2 — finite-candidate comparison, established AB-M2 applied

**Statement/assumptions.** On the finite five-sequence set, fixed physical $J_i=\mathrm{distance}_i/224$, actual score $C_i$, predicted score $\widehat C_i$, $|J_i-C_i|\le\alpha$, $|C_i-\widehat C_i|\le e$, and returned-score suboptimality at most $\delta$ within that same set. Existing AB-M2 implies $J_{\rm ret}-\min_iJ_i\le2(\alpha+e)+\delta$. The earlier AB-M2 textbook/research comparisons and proof already imply this specialization; no additional theorem is proposed. Numerical substitution gives 0.0352321≤1883.5443. **Classification: standard consequence; independent substitution verified, novelty none.** Significance: exposes vacuity of the measured raw-unit envelope. It does not establish generalization, uncertainty coverage or policy optimality.

### AB1-E1 — action-interface and decision observations, finite empirical finding

**Exact scope.** Official LeWM TwoRoom checkpoint; pair 0/source 26/start 50; CPU port, seed 42; original CEM 300/30/30; fixed five-sequence evaluator subset. The returned plan has predicted/actual latent scores 10.3768/476.1147 and physical terminal error 18.0253 px; candidate 2 has10.1333 px. Replacing only the frozen predictor's input with the effective applied actions reduces the returned prediction norm error 21.4238→2.6730. Sources, assumptions and rounding limitations are in the readiness report.

**Provenance/classification.** Established source behaviors plus descriptive finite empirical evidence, not a new theorem. NGC § 5.4/AppendixA.5 already uses simulator-oracle terminal encodings; PETS CEM already treats action bounds. Independent saved-score reconstruction and source-scaler replay passed. These results do not imply a general failure rate, representation insufficiency or success of a proposed fix. Novelty is unestablished and not claimed. Significance: prioritizes interface conformance before representation modification.

### AB1-H1 — residual failure after matched established action handling

**Conjectural question.** Under the same frozen model/observations and matched planning budget, do physically consequential decision errors remain after source-consistent bound-respecting planning and the strongest applicable existing readout are accounted for? **Classification: unresolved.** PETS/NGC provide close existing solutions, not a theorem that answers the particular finite experiment. No intervention was executed in AB1 and no new method is justified. Future authorization and fresh prospective validation are required.

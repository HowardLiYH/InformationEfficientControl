# Integrated campaign provenance

The campaign reuses established continuation-value, finite-pool selection and rollout mathematics from the ICP entries below; it adds no theorem claim. [Targeted verification and assumptions](INTEGRATED_CAMPAIGN_VERIFICATION.md) records the tested-policy-set qualification: for a fixed state/history and remaining budget, the maximum success probability over a finite admissible controller set is at most the supremum over any containing information/policy class. This is a standard consequence of the definition of supremum (independently checked by set inclusion), not an original extension. If the finite set includes privileged physics controllers, the containing class must allow that information. Failure of every tested controller does not upper-bound optimal reachability. Its scientific role is interpretation of continuation floors, not certification of impossibility.

No mathematical novelty promotion occurs until the existing ICP theorem-level references and unresolved StopTheDream protocol are reconciled with any proposed contribution.

## Preserved earlier provenance

# LGP3 final classification

Established: source Gaussian product and tensor-copy semantics. Verified implementation specialization: immutable diagnostics preserve old deployment and all44 new searches. Descriptive empirical result: selective mean-guidance efficiency benefit, no higher native-success count (2/3,2/3,1/3). Elementary diagnostic definition: maximum native-hit indicator over an inspected finite candidate set and its difference from selected hit; no novelty or reachable-set guarantee. Unresolved: separate effects of initial mean, width, later refits and scoring error; no original theorem or algorithm is promoted. [Full source/status register](LGP3_TARGETED_VERIFICATION.md) · [focused assessment](../research/LGP3/CONTRIBUTION_ASSESSMENT.md).

## Preserved verification and prior provenance

# LGP3 verification provenance

No new lemma, theorem or optimizer is proposed. Gaussian initialization remains the established LGP2-M1 specialization. LGP3 tests whether its observed controller benefits persist on source episodes outside the published prior-gradient-fitting range. The diagnostic tensor-copy change is an implementation ownership fix; equality of all initial distributions and all9000 old-case P1 samples/scores, final mean, shortlist/selection and RNG is independently verified in [run02](../results/LGP3/02-immutable-prior-regression/audit.json). No novel numerical technique or universal guarantee is inferred from that fixture. [Split and model-selection primary-source audit](LGP3_TARGETED_VERIFICATION.md).

## Preserved earlier provenance

# LGP2 final provenance assessment

LGP2-M1 remains established Gaussian-product algebra, with source epsilon/floor conventions and no new guarantee. LGP2-H1 has mixed descriptive evidence:0/3 versus1/3 versus1/3 native successes, no consistent ranking of P1/P2 and no certified training holdout. Empirical prediction/readout reversals do not prove representation ambiguity or necessity of stage6. No result is promoted as an original theorem or algorithm. [Exact source/statement/assumption/proof-status register and final assessment](LGP2_TARGETED_VERIFICATION.md).

## Preserved freeze-time classification

# LGP2 Gaussian-initialization provenance

LGP2-M1 is established Gaussian product algebra: positive diagonal input variances give precision sum and precision-weighted mean; source epsilon inflation and post-fusion standard-deviation floor are explicit. [Exact statement, assumptions, source locations, independent proof/check status and significance](LGP2_TARGETED_VERIFICATION.md). PRISM Eqs4–5 already imply the unfloored conclusion; no novelty uncertainty warrants promotion and no uncertainty-coverage/control guarantee follows. LGP2-H1 is an unresolved empirical question at freeze.

## Preserved LGP1 provenance

# LGP1 implementation provenance

LGP1-M1 reuses LF-M1 below exactly: finite-set SPO+ loss, max-affine convexity and selected-regret upper bound. **Standard consequence**; Elmachtoub–Grigas v5 Definition3/Proposition3/Appendix B.3 fully imply it. Assumptions: a fixed finite nonempty pool, finite real scores/costs, consistent argmin ties; no distributional premise is needed for the pointwise inequality. Independent oracle/subgradient and small primal–dual checks passed; no originality uncertainty warrants promotion. Epigraph formulation and regularization are established convex optimization. Exact statement, proof, source pins and empirical limitations: [method](../research/LGP1/METHOD_AND_VERIFICATION.md) and [targeted register](LGP1_TARGETED_VERIFICATION.md). Controller efficacy was untested at the fit freeze. The completed LGP1 comparison now supplies bounded negative/mixed evidence: all five controllers have 0/2 native successes, with no reliable improvement over NGC. No new theorem or policy guarantee follows.

LGP1-H1 asks whether the matched linear SPO+ fit or search integration improves physical selection and closed-loop control. **Classification: unresolved general empirical hypothesis; the specified bounded test does not support efficacy.** The exact two-case outcomes, positive exceptions, distribution-shift diagnostics and claim limits are in the [final report](../research/LGP1/SCIENTIFIC_REPORT.md). This is descriptive experimental evidence, not a universally disproved mathematical conjecture. Standard finite-pool regret, ranking and native-success definitions are used unchanged. There is no theorem-level originality claim to promote; no representation, uncertainty-coverage or long-horizon guarantee is established. Targeted PRISM/DemoProp source assessment does not alter the mathematics or authorize new execution.

## Preserved prior provenance

# Post-DAC3 literature-only provenance

## LF-M1 — SPO loss properties

For a fixed finite shortlist, let c,s∈R^K be true and predicted costs; i*=argmin c and i_hat=argmin s, with fixed tie handling. Established SPO+ specializes to

\[
L_+(s,c)=\max_j\{c_j-c_{i^*}-2(s_j-s_{i^*})\}
\ge c_{\hat i}-c_{i^*}.
\]

It is convex in s. **Classification: standard consequence**, entirely implied by Elmachtoub–Grigas v5, Definition3/Proposition3 and Appendix B.3. Max-affine convexity and the j=i_hat term independently verify it. No novelty uncertainty. Significance: an attributed training-loss reference, not a control guarantee. Theorem1's full-support, symmetry, unique-mean-optimizer and interior assumptions do not automatically hold here; no consistency transfer. [Source/reading record](DAC_LITERATURE_READING_REGISTER.md).

All proposed applications remain untested. This review introduces no theorem, new conjecture or scientific result. Other mathematical caveats reuse the preserved DAC3 entries below.

## Preserved DAC3 provenance

# DAC3 provenance additions

- **DAC3-M1:** With a positive weight constant within each pool, eliminating its unpenalized intercept gives centered ridge; the all-pair squared loss divided by2K gives the same objective. Assumptions: equal K=16, finite features/targets, same penalty, weights1/C_e. Established weighted projection/FWL and DAC-M1 imply it. Independent augmented least-squares, fixed-effects and all-pair calculations agree. Classification: **standard consequence**; no novelty uncertainty. Significance: groups, not candidate pairs, determine effective data units.
- **DAC3-M2:** Simultaneous native-margin difference bands imply M_i−min_j M_j≤max_j(s_i−s_j+r_ij), including the minimizing robust selector. Assumptions: same finite pool, all differences bounded, zero self radius. Direct max-comparator proof and DAC-M2/M5 imply it. Classification: **standard consequence**. Significance: terminal physical-margin regret replaces latent regret; no full-episode result.
- **DAC3-M3:** Maximum of9 exchangeable episode-level calibration scores gives nominal90% inclusion for a fresh exchangeable object, conditional on an independently fitted full map. Conformal Regret Sets Theorem1/AppendixA.1 and classical rank proof imply it. Classification: **established specialization**. Assumptions are not verified for initial-only historical calibration versus feedback trajectories; no certified closed-loop claim.
- **DAC3-H1:** Native-goal relative regression and robust selection improve actual PushT decisions under the fixed platform. Classification: **unresolved empirical hypothesis at freeze**, with no originality claim. The final DAC3 report records its bounded test. New physical labels are offline supervision, not deployment state access.

Exact statements/proofs: [native decision mathematics](../mathematics/DAC3_NATIVE_DECISIONS.md). Textbook/primary-paper relationships, inspected theorem/section locations and reading limits: [targeted register](DAC3_TARGETED_VERIFICATION.md). No result is promoted as an original paper contribution.

## Preserved DAC2 and earlier provenance

# DAC2 provenance addition

DAC2 reuses unchanged DAC-M1–M6 below. DAC2-M1 defines M=max(p/20,a/(π/9)); M<1 iff native PushT success. Assumptions: native T shape, joint position norm, positive thresholds, wrapped angle and strict inequalities. Primary source: pinned PushT.eval_state; standard maximum/order algebra proves the equivalence. Classification: **established definition / standard consequence**; no novelty uncertainty or promotion. See [native-goal/coverage note](../mathematics/DAC2_NATIVE_GOAL_AND_COVERAGE.md) and [targeted register](DAC2_TARGETED_VERIFICATION.md). At the pre-evaluation freeze, fitted controller outcomes remained untested. DAC2 now completes that test: five controllers each achieve0/2 native successes; relative-regret has mixed physical margins/ranking and worse selected latent regret than NGC on both common-pool source comparisons. **Empirical classification: bounded descriptive negative/mixed evidence; no validated new contribution.** The general DAC-H1 hypothesis remains unresolved beyond this configuration. It is not promoted as a theorem or a disproved universal conjecture. See [the completed report](../research/DAC2/SCIENTIFIC_REPORT.md). Independent coefficient/selection arithmetic agrees, but does not establish originality.

## Preserved DAC1 and earlier provenance

# Mathematical provenance — ApplicationBridge

## DAC1 — frozen-model cost calibration

Exact definitions/proofs: [DAC1_CALIBRATION](../mathematics/DAC1_CALIBRATION.md). Reading locations and versioned links: [targeted verification](DAC1_TARGETED_VERIFICATION.md). No result below is promoted as original.

| ID / exact statement | Assumptions and established ingredients | Implication, proof status and significance |
|---|---|---|
| DAC-M1: sum_ij(r_i-r_j)^2 = 2K sum_i(r_i-mean(r))^2; normalized all-pair ridge equals within-context centered ridge | Finite equal-size pools, squared loss, same coefficient penalty after dividing pair loss by2K. Hansen2010 §3.7/Theorem3.7.1 pp.34–35 (statement/projection proof read); elementary centering and normal equations. | **Standard consequence.** Local expansion proved; existing projection algebra implies the fit interpretation. Pair residuals are dependent; rank is at mostK−1. No novelty uncertainty warranting promotion. |
| DAC-M2: simultaneous c_i−c_j <= s_i−s_j+r_ij implies regret(i_hat)<=min_i max_j(s_i−s_j+r_ij), for i_hat minimizing that bound | Same finite nonempty shortlist, exact self term0, all-pair bounds. Stoye §2.2 p.5 minimax-regret criterion; existing AB-M2 comparison; Zhao et al.2611.11973 §3/Theorem1 and refinement definitions are closer modern context. | **Standard consequence.** Direct max/comparator proof supplied; no new robust-optimization theorem. Uniform nonself radii leave a nominal minimizer optimal (ordered-score proof supplied). For arbitrary radii it may be conservative; DAC-M5 establishes equality for the actual metric scales. |
| DAC-M3: with nine exchangeable calibration contexts and a fixed max normalized error score, the maximum calibration score covers a fresh score with probability>=.9 | Development independent of calibration/test; fixed full proposer/feature/label map; positive development-only scales; context exchangeability. Stamouli et al.2024 §3 Lemma1/Eqs.8–10; Zhao et al.Theorem1/AppendixA.1 rank proof; Bao et al.Theorem3.1/AppendixC.2.1 explains selection symmetry. | **Established / standard specialization.** Conditional rank proof supplied. Covers all shortlisted differences on one context only if premises hold. Source-order splitting and altered-policy states do not establish those premises; no certified empirical, conditional-on-state or closed-loop90% statement. |
| DAC-M4: if |h_i−(a c_i+b)|<=eta uniformly, a>0, then physical-regret(i)<=a latent-regret(i)+2eta | Same finite shortlist and true physical objective. Triangle/comparator inequalities; AB-M2/AB-M4; You et al.2607.10362 AppendixF.6.2 D4(i)–(ii), proof inspected. | **Standard consequence.** Two-line local proof supplied. Physical calibration premises remain **untested**, and binary success need not obey them. Prevents latent regret being relabeled physical regret. |
| DAC-M5: U_i equals sup over c=s+e, with all pair differences of e bounded by r_ij, when r is a pseudometric | Actual radii embed as Euclidean distances in R^(28+K); distance-to-anchor errors attain each pair bound. Heinonen §2.2/Theorem2.3, p.5, distance-envelope proof; Stoye minimax-regret definition. | **Standard consequence.** Full local proof supplied; classical Lipschitz geometry implies attainability. The uncertainty set is coherent but not certified physically realizable. No originality claim. |
| DAC-M6: source workload h(g,g)=distance from goal pusher to goal T centroid, generally nonzero | Source `analysis/physical.py` functions distance/tee_centroids/block_displacement; native `PushT.eval_state`; direct substitution. | **Standard consequence.** Exact proof supplied and pair5 numerical witness verified. Limits the headroom gate; no representation-loss or new metric theorem is claimed. |
| DAC-H1: relative residual fitting and upper-regret selection improve physical decisions beyond matched pointwise/upper-score alternatives | Fixed world model and native PushT; prospective source-episode split; common candidate shortlist; complete simulator replay labels; native constraints preserved. Closest methods are listed in the targeted register. | **Unresolved for native closed-loop efficacy.** Frozen8-context proxy gate failed, while native-error means slightly improved; no fit, calibration coverage or evaluation comparison was executed. This is mixed descriptive headroom evidence, not a universal disproof or neural representation claim. |

The normalizing inverse-Gram matrices are deterministic feature scales, not calibrated posterior variances. Existing conformal/robust optimization literature already supplies the abstract coverage-to-regret construction. Whether this particular application adaptation is scientifically useful is an experimental question; mathematical originality remains unestablished.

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

- **Statement being tested:** for all fixed graphs/goals, the published NGC readout is globally 1-Lipschitz in its query. **Disproved:** the exact graph in audit §4 yields (C(q_+)-C(q_-)=1.6+2\epsilon), while (\|q_+-q_-\|=2\epsilon\to 0). It is not even continuous at the boundary. The witness can be embedded in a 5,000-node graph with unchanged 15-neighbor/four-anchor rules.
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

**Exact scope.** Official LeWM TwoRoom checkpoint; pair 0/source 26/start 50; CPU port, seed 42; original CEM 300/30/30; fixed five-sequence evaluator subset. The returned plan has predicted/actual latent scores 10.3768/476.1147 and physical terminal error 18.0253 px; candidate 2 has 10.1333 px. Replacing only the frozen predictor's input with the effective applied actions reduces the returned prediction norm error 21.4238→2.6730. Sources, assumptions and rounding limitations are in the readiness report.

**Provenance/classification.** Established source behaviors plus descriptive finite empirical evidence, not a new theorem. NGC § 5.4/AppendixA.5 already uses simulator-oracle terminal encodings; PETS CEM already treats action bounds. Independent saved-score reconstruction and source-scaler replay passed. These results do not imply a general failure rate, representation insufficiency or success of a proposed fix. Novelty is unestablished and not claimed. Significance: prioritizes interface conformance before representation modification.

### AB1-H1 — residual failure after matched established action handling

**Conjectural question.** Under the same frozen model/observations and matched planning budget, do physically consequential decision errors remain after source-consistent bound-respecting planning and the strongest applicable existing readout are accounted for? **Classification: unresolved.** PETS/NGC provide close existing solutions, not a theorem that answers the particular finite experiment. No intervention was executed in AB1 and no new method is justified. Future authorization and fresh prospective validation are required.

## Integrated R3B provenance — original register text

The branch records below are now available together on main; their original snapshot and classifications remain unchanged.

# Mathematical provenance register

Permanent requirement: [governance](../governance/MATHEMATICAL_PRIOR_ART_REQUIREMENT.md). Updated 2026-12-01. Each entry separates correctness from originality. “Independent” below means a separate internal derivation, not independent researchers. No entry is a verified new contribution. Source locations and access limits are detailed in the [R3B audit](R3B_NOVELTY_ASSESSMENT.md).

## P01 — D9 actuator Gram comparison

Statement: for Schur A, Q,R=rho I positive, any ||B||_2<=beta and any beta-coisometry Bbar, P_Bbar^*<=P_B^*. Assumptions include m>=n for the coisometry, beta>0; beta=0 is trivial. Ingredients: minimum-energy realization of a virtual force, finite-horizon dynamic programming, monotone Riccati limits. Closest foundations: Lancaster–Rodman, comparison chapter 13 (not fully proof-read here); the repository's accepted LQR foundations. Existing theory implies the conclusion. Independent proof: virtual-force argument in the R3B audit, different from R3A's inverse-order route. Category: **standard consequence**. Novelty uncertainty: none claimed. Significance: identifies every full coisometry as an optimistic comparator.

## P02 — D9 alignment

Statement: for any H in R^(n-by-n) and K in R^(m-by-n), m>=n, there exists B0 in R^(n-by-m) with B0 B0^T=I and HB0K positive semidefinite. Ingredients: polar/SVD factorization, compactness. References: Higham 1986 Thm1.1, section2.1 equations(2.1)–(2.3), section6.1; Bhatia–Jain–Lim 2017 equations(8)–(9), p.5, and Bhatia textbook ch.4. Prior results imply this weighted polar construction. Independent proof: full-column K with possibly singular H, then compact limit for deficient K; written in the audit. Category: **standard consequence**. Significance: adversarial alignment; not a novel geometric-mean lemma.

## P03 — D9 full-actuation regret

Statement: under Schur A, Q,M positive, R=rho I, m>=n and the full spectral actuator ball, Phi(K)>=C0-c_beta+rho lambda_min(M)||K||_F^2. Ingredients: P01–P02 and telescoping the Lyapunov residual. References: P01–P02; standard LQR cost-difference identity, Fazel 2018 main Lemma6 and supplement Lemmas10/12 (accepted R3A audit); status-quo comparison in R3B audit. No inspected source directly states the complete same-contract conclusion. Independent proof: alternate ordering, polar and telescoping chain. Category: **independently derived specialization**. Originality uncertainty remains for the assembly. Significance: exact radius for fully actuated symmetric uncertainty, not an information-acquisition theorem.

## P04 — D10 small-radius optimality and quantitative sufficient radius

Statement: fixed Schur A, Q,M positive, R=rho I and any input dimension admit beta0>0 such that zero uniquely minimizes full-ball regret for beta<=beta0. A sufficient beta0 satisfies (A1) in the audit, with L,C defined there. Ingredients: convolution/small gain, Neumann inverse, parallelogram identity, B=0 coercivity, performance difference. Closest references: Mania–Tu–Recht 2019 Lemma3 and local perturbation results; Boyd–Vandenberghe sections3.1–3.2 for the original strong-convexity route. Established ingredients imply the displayed sufficient conditions; no new perturbation technique. Independent proof: written alternative avoiding Hessian arguments; original compact-uniform Hessian proof also audited. Category: **independently derived specialization**. No optimal threshold or uniform near-instability claim. Significance: explicit conservative sufficient radius replaces an existential step.

## P05 — D11 spectral asymptotics

Statement: r_beta=(beta^2/rho) sum_(i<=min(n,m)) lambda_i(P0 A W A^T P0)+O(beta^4), W-AWA^T=M, under P04's fixed parameters. Ingredients: analytic Riccati implicit function, invertible Stein operator, uniform Taylor bound, Ky Fan variational principle. References: Sun2004 section2 and section3.2 equations(3.7)–(3.10); Liu2026 AppendixA.1 Lemma2; Sun1998 and Lancaster–Rodman ch.14 located but not full-proof-read. Standard sensitivity machinery implies the expansion after specialization; the minimax interpretation also uses P04. Independent proof: derivative in epsilon=beta^2, rather than R3A's performance-difference expansion; numerical fourth-order scaling checked. Category: **independently derived specialization**. Significance: identifies leading control-relevant actuator directions. Novelty not claimed.

## P06 — D13 and D14

D13 statement: A=aI+cJ, a^2+c^2<1, Q=qI,M=I,R=rho, one actuator in a full ball: zero uniquely minimizes regret at every finite radius. Ingredients: rotational invariance, actuator rescaling and P03's residual idea; now also implied by P09 with scalar weights. Category: **independently derived specialization**, locally proved, no separate novelty claim.

D14 statement: robust stability over the whole two-state actuator ball is exactly the three strict inequalities in the R3B audit. Assumptions: real A, scalar input, static gain, closed Euclidean ball. Ingredients: classical second-order Jury/Hurwitz equivalence, affine rank-one determinant and norm support function. Prior theory implies the statement. Alternative proof: bilinear unit-disk/half-plane transform; extrema tested directly. Category: **standard consequence**. Significance: a complete stability certificate, not a regret certificate.

## P07 — B1 exact two-state state cost

Statement: T(F)=1+[1-delta+omega^2/(1-delta)]/[1+delta-tau^2/(1+delta)] for real Schur F, tau=tr F, delta=det F, omega=F12-F21, Q=M=I. Ingredients: Cayley–Hamilton and unique Stein solution. Closest literature: classical Lyapunov/Stein and H2 Gramian identities; no claim of discovering a new norm formula. Existing linear algebra implies it. Independent proof: explicit W residual and trace manipulation; exact symbolic identity and direct Stein checks. Category: **standard consequence**. Significance: exposes the perspective structure missed by the Hessian route.

## P08 — B2 rank-one quasiconvexity

Statement: on any stable rank-one affine matrix line, T of P07 has convex sublevels; for fixed b, the stable row-gain domain and {k:T(A+bk)<=gamma} are convex. Exact sublevel inequality is (B2) in the proof. Assumptions: two real states, Q=M=I, fixed b or rank-one line, strict Schur domain. Ingredients: P07, determinant affinity, quadratic-over-linear convexity. References: Boyd–Vandenberghe section3.1.5 p.73, section3.2.6 p.89 Example3.18, section3.4.1 pp.95–96; classical second-order H2 literature still requires a broader historical equivalence check. Established perspective theory implies the conclusion once P07 is supplied. Independent proof: complete, exact algebra checked. Category: **independently derived specialization**. Originality unresolved; no theorem promotion. Significance: supplies the precise antipodal inequality without false convexity.

## P09 — C* and compact symmetric extension

Statement: for Schur two-state A, Q=M=I,R=1, nonempty compact centrally symmetric single-actuator set S, every common stabilizing static k satisfies Phi_S(k)>=Phi_S(0)+||k||^2 and zero uniquely attains C0-min_S J_b^*. Ingredients: P08, opposite-sign oracle equality, Riccati continuity/compact attainment, initial input cost. References: P05/P08; Montiel Olea et al.2026 Proposition2 and AppendixA.1/C.8–C.9 compared at theorem level, not equivalent. No inspected theorem directly implies the whole conclusion without this assembly. Independent proof: B1–B4, including zero radius, non-controllability, interior actuators and strictness. Category: **independently derived specialization**. Originality and external correctness review remain open. Significance: resolves the exact finite-radius conjecture, without claiming operational acquisition difficulty.

## P10 — consequences and coordinate extension

Statements: (i) r_beta=C0-c_beta is nondecreasing and 0<=r_beta<=C0-2; an oracle minimum can be placed on the actuator boundary; (ii) epsilon-minimax gains necessarily have ||k||<=sqrt(epsilon); (iii) Q positive, M=mu Q^-1 and R=rho>0 yield the gap rho tr(kMk^T) on compact symmetric sets. Ingredients: actuator rescaling, initial penalty, P09 and y=Q^(1/2)x. Prior: standard quadratic coordinate changes and P09. All independently written in FINITE_RADIUS_ANALYSIS and STRUCTURAL_CHARACTERIZATION. Category: **standard consequence**; no novelty uncertainty promoted. Significance: clarifies what extends and what does not. Boundary statement concerns the oracle minimum only.

## P11 — disproved convexity and failed routes

Statement refuted: every two-state single-actuator LQR cost is convex along a stable gain line. Assumptions and exact matrices: CE-B1 in COUNTEREXAMPLES; j''(0)=-2952787509819918688476684700342/46313073301407140882709968913. Ingredients: P07's weighted Gramian and differentiated Stein equations. Closest references: general LQR nonconvexity (Fazel2018); that general result does not by itself supply this precise two-state rank-one example. Independent status: exact rational calculation agrees with a separate Stein derivative; full-ball Jury margins positive. Category: **disproved conjecture**. No originality claim for the witness. The unrestricted nonnegative-even-numerator premise also failed numerically; that exploratory evidence is not promoted to a universal theorem.

## P12 — one-transition identification

Statement: known A, exact state pair (x,x_+) and scalar u!=0 imply b=(x_+-Ax)/u. Assumptions are essential; no observation noise or unknown drift. Established ingredient: solving a linear equation, classical system identification. Category: **established**. Independently checked by substitution. Existing mathematics completely answers this identification question. Significance: prevents overstating the deployment-regret theorem as a sample-complexity result.

## Frozen earlier mathematics

The exact statements, assumptions and references for R1/R2A/R2B remain in their accepted proof-dependency matrices and source registers; R3A D1–D8/D12 and the linear-representation appendix retain their original taxonomy. They are indexed, not silently reclassified as new. See [R2A proof map](../mathematics/R2A/PROOF_DEPENDENCY_MATRIX.md), [R2B proof map](../mathematics/R2B/PROOF_DEPENDENCY_MATRIX.md), [R3A register](../mathematics/R3A/CONJECTURE_REGISTER.md), and [representation appendix](../mathematics/R3A/LINEAR_REPRESENTATIONS.md). A future substantive use must add a concrete application-specific provenance entry. ApplicationBridge has its own branch and must maintain this permanent requirement independently.


## AB2-M1 — feasible normalized actions and exact effective-action map

**Statement.** For positive diagonal scaling S=diag(sigma), fixed mu, T(a)=S^-1(a-mu), and physical box [-1, 1]^d, feasible normalized bounds are ell=S^-1(-1-mu), h=S^-1(1-mu). In real arithmetic T(clip(T^-1(u),-1, 1))=clip(u,ell,h).

**Assumptions/ingredients.** Componentwise physical saturation, positive fixed scales, independent box bounds, exact arithmetic. This is order-preserving affine transformation and projection on a rectangle. **Closest textbook:** Boyd–Vandenberghe, *Convex Optimization* (2004), §8.1.1, printed pp.398–399, explicit rectangle projection formula on p.399, read in the hash-verified R3B cached text after the live publisher PDF timed out. Fingerprint remains in R3B_SOURCE_MANIFEST.json. **Research/source:** PETS NumPy CEM's bounded sampling and Pinneri §2.1 already require correct action bounds; exact LeWM normalization/source pins in the AB2 register. Existing mathematics fully implies this statement. Three coordinate cases are written in ACTION_INTERFACE_AUDIT; independent float32 stage arithmetic is verified separately. **Classification: established / standard consequence.** Novelty uncertainty: none promoted. Significance: fixes the domain supplied to the frozen model; does not imply improved control.

## AB2-M2 — nonnegative affine calibration and the finite-pool comparator

**Statement.** On a fixed nonempty pool, let J_i be physical distance/224, C_i actual squared latent cost, Chat_i predicted cost. For fixed a>=0,b, alpha=max|J_i-(a C_i+b)|, e=max|a(C_i-Chat_i)| and delta=max(0,a Chat_return+b-min_i(a Chat_i+b)), AB-M2 gives J_return-min J<=2(alpha+e)+delta. For a>0, this affine map preserves every strict score ordering; for a=0 all scores tie.

**Assumptions/ingredients.** Same finite pool/context/goal, returned element included, fixed calibration independent of evaluation fitting, maxima known on that pool. Substitute the affine scores into the established three-comparator argument; positive scalar multiplication preserves inequalities. AB-M2/AB1-M2 and their theorem-level prior-art comparisons already imply the entire conclusion. The development fit minimizes sum(a C_i+b-J_i)^2 subject to a>=0. Eliminating b gives a one-variable convex quadratic; clamp its unconstrained slope at 0. **Textbook:** Boyd–Vandenberghe §6.1.1, printed p.293, normal equations, and §4.4.1 constrained least squares; inspected. **Classification: standard consequence**, not a new certificate or estimation theorem. Independent proof status: direct substitution, all 30 numerical common-pool checks pass. Novelty uncertainty: none claimed. Significance: makes units explicit and reveals remaining vacuity; retrospective maxima do not establish generalization or safety.

## AB2-E1 — source and matched empirical evidence

**Exact scope.** Official frozen LeWM TwoRoom checkpoint, accepted CPU runtime, five published pairs/two planner seeds, unchanged300/30/30 and full 50-step episode limit. B0/B1/B2 have7/8, 8/8, 6/8 prospective successes and 1/2, 0/2, 0/2 development successes. Same B0 plans have mean raw/effective prediction error 16.1046/4.0018. Independent source arithmetic, PETS recurrence and AB1 initial-solve reproduction pass.

**Established ingredients/closest sources.** Original LeWM evaluation/source semantics, PETS bounded CEM, NGC simulator-oracle diagnostics. Published source behavior is reproduced on bounded fixtures; this is not a reproduction of all reported benchmark outcomes. **Classification:** established source facts plus descriptive finite empirical results, outside the theorem-originality taxonomy. Independent status: saved-data reconstruction and numerical conformance pass; independent external validation absent. No novelty claim. Significance: more faithful actions improve the measured predictor without guaranteeing control success or representation sufficiency. Training overlap remains unverified.

## AB2-E2 — returned-mean witnesses and unresolved residual

**Statement/scope.** Two prospective B2 second replans (pair 3, seeds 42/43) contain unsaturated saved candidates with terminal distances 3.7123/2.6535px and costs 45.8069/95.4452, while returned means have52.2778/52.1005px and 242.8512/242.7383. The sampled candidates reach the goal inside the remaining 25 steps. These are post-hoc fixed-sequence witnesses, not full closed-loop alternative-controller evaluations. A countervailing development witness has a better predicted sampled minimum but worse physical distance.

**Closest prior art.** Pinneri et al., CoRL 2020/PMLR155, §3.3 p.5, Algorithm 1 line25 p.6 and AppendixE.3, best-candidate execution versus returning the fitted mean; text/algorithm inspected. Generic failure of an unevaluated Gaussian mean is already recognized. NGC §3/§5.4/AppendixC.2 supplies the closest readout/prediction distinction and strong published comparator. Existing theory does not supply these particular numerical outcomes, but it already supplies the relevant remedy concept. **Classification:** independently verified descriptive specialization of known failure modes; not a potentially original theorem. Independent status: every completed solve's minimum selected by stored costs, returned replay reproduced, original-CEM means reconstructed exactly. Representation ambiguity and performance after all strongest comparators remain **unresolved**. No paper-contribution promotion is warranted. Significance: identifies one baseline-consolidation gate rather than an architecture requirement.


## AB3-M1 — Best retention over sampled candidates and final mean

**Statement.** For a finite scored set S, final mean m and real-valued recorded model score C, selecting u in argmin over S union {m} gives C(u) <= C(m) and zero recorded optimization residual on that union. With J = C + e and |e| <= epsilon on the union, J(u) - min J <= 2 epsilon. This does not order closed-loop success after different visited states.

**Assumptions.** Same fixed context, common score definition, finite comparable scores and a retained admissible mean. The error bound must apply to every compared sequence; recorded scores and re-queried numerical scores are distinguished. Physical dynamics are never queried for deployment selection.

**Ingredients and implication.** The first claim is the definition of a finite minimizer. The second is the existing AB-M2 comparator/triangle-inequality proof specialized to zero optimization residual. Existing results fully imply both. Pinneri et al. (CoRL 2020), section 3.3, Algorithm 1 and Appendix E.3 already prescribe best-sequence execution and mean comparison; see the AB3 targeted register.

**Classification:** established / standard consequence. **Independent status:** direct algebra checked; tie, mean-better and earliest-sample fixtures are retained in the AB3 ledger. **Novelty uncertainty:** no originality claimed or sought for this fact. **Significance:** separates a removable optimizer return defect from unmeasured global search coverage, model error, readout error and representation ambiguity. Empirical physical improvement must be verified in actual closed-loop runs.

## AB3-M2 — Reuse of finite-subset and local NGC bounds

**Exact statements/assumptions.** AB2-M2's fixed positive affine calibration gives finite-subset regret at most 2(alpha+e)+delta. AB-M4, for fixed graph/goal and exact Euclidean node distances, gives |C(q+Delta,g)-C(q,g)|<=||Delta|| whenever ||Delta||<min(|f(q)|,d_(5)(q)-d_(4)(q))/2. The strict branch and nearest-four margins, fixed graph distances and fixed goal are essential. A failed sufficient condition implies no converse.

**Established ingredients and closest references.** The comparator proof is AB-M2 and NGC Appendix F.6.2, Theorem D4(i)–(ii), with the broader approximate-information-state comparison of Subramanian et al. (2022), Definition 7/Theorem 9. The local result uses reverse triangle, order-statistic stability and a fixed minimum of Lipschitz routes. The latter is the classical McShane–Whitney ingredient; Heinonen et al., *Sobolev Spaces on Metric Measure Spaces*, §4.1, p.104, equation (4.1.2), already inspected in AB-M5. The exact proof in ApplicationBridge §§3/5/6 was rechecked against the saved-query implementation. These existing results fully imply the AB3 statements; there is no new theoretical extension.

**Classification:** standard consequence / reuse of independently derived specialization, with no originality claim. **Independent proof status:** preserved local proofs, no new proof asserted. Numerical application is reported separately in the AB3 attribution evidence, including float32/source versus float64/exact-geometry differences. **Remaining uncertainty:** empirical relevance and prospective uncertainty coverage, not a claim of theorem novelty. **Significance:** exposes the separate prediction, readout and finite-pool optimization terms while preventing a vacuous or retrospectively measured bound from being sold as an online control certificate.

## AB3-E1 — Completed baseline and actual-query evidence

**Exact statement/scope.** On ten previously observed cells, B1 mean/best successes are 8/10 and 10/10; B2 mean/best 6/10 and 8/10; controlled NGC-B1-best 10/10. On four prospectively selected additional cells, the counts are 3/4, 4/4, 0/4, 1/4 and 4/4, respectively. Every best return minimizes recorded scores over all 9,000 candidates plus the mean. All twenty old and eight new initial-search comparability checks pass exactly. Fifty new actual episodes and 64 solves are verified. These are bounded empirical facts; no population theorem follows.

**Assumptions/ingredients.** Frozen official TwoRoom checkpoint, unchanged effective-action map/current-image interface, fixed 300/30/30 budget and 25/50-step horizons, strict 16-pixel success, evaluator-only simulator, actual own-state replanning. Source NGC graph: reconstructed 5,000 source observations, mutual-15 and four anchors, unchanged author graph/cost code. The full published history protocol and certified checkpoint-training holdouts are absent. Existing iCEM/PETS/NGC methods supply the mechanisms, not these particular local outcomes.

**Closest references and implication.** Pinneri §3.3/Appendix E.3, PETS NumPy CEM recurrence, NGC §3 and Appendices A/C/F, and pinned lewm-resolution-collapse candidate-replay/horizon source. Prior work directly covers retention and many diagnostic ingredients; it does not predict these exact finite empirical outcomes. **Classification:** established implementation invariants plus descriptive empirical specialization, outside the theorem-originality taxonomy. **Independent status:** complete local arithmetic/source/prefix checks; no independent external replication. **Novelty uncertainty:** substantial overlap; no algorithm, theorem or paper contribution is promoted. **Significance:** prevents mistaking removable return/search issues for demonstrated representation insufficiency.

## AB3-E2 — Local regularity is not a failure classifier

**Exact statement/scope.** On 70 saved NGC predicted/actual query pairs, the AB-M4 sufficient-radius condition passes 0 times; 4 pairs change branch, 50 change anchor set, and 2 have float64 exact-geometry cost change exceeding latent error. Both excess-change pairs are unselected fitted means. All fourteen actual NGC episodes succeed. Maximum source-float32 versus float64 score differences are 3.0917e-5 predicted and 1.0922e-4 realized.

**Established ingredients/closest references.** AB-M4/M5 and AB3-M2 already supply the sufficient implication and its lack of a converse. NGC's source documents matrix-product distance cancellation. No stronger theorem is claimed from the numbers. **Classification:** descriptive application of established mathematics; not a new theorem or rigorous universal counterexample. **Independent proof status:** earlier proof rechecked; saved-query arithmetic executed with separate float64 geometry. **Remaining uncertainty:** online coverage, causal physical relevance, unobserved candidates and other tasks. **Significance:** a failed conservative certificate and a synthetic discontinuity do not justify a new readout when the strongest tested controllers succeed.
# ApplicationBridge AB4 — reused mathematics and independent references

2026-12-02. No new substantive theorem, lemma, conjecture or counterexample is introduced in AB4. These entries identify the exact reused claims behind the diagnostic interpretation. No result is promoted as a potential paper contribution, so no originality certification is asserted. The [targeted source register](AB4_TARGETED_VERIFICATION.md) supplements the earlier theorem-level readings below.

## AB4-M1 — Exact finite-pool selection

- **Statement:** for a finite nonempty ordered pool of fixed finite recorded scores, choosing the first minimizer gives score-minus-pool-minimum equal to zero. Ordering the mean first implements the prescribed mean tie preference; subsequent ordering implements earliest-sample ties.
- **Assumptions:** all scores refer to their stored actions and the same model/objective/context. Downstream numerical re-queries do not revise the recorded choice. No simulator-informed selection.
- **Classification:** **standard consequence**, not an original optimizer.
- **Established ingredients / closest references:** definition of finite argmin; Pinneri et al., CoRL 2020/PMLR 155, §3.3, Algorithm 1 and AppendixE.3 best/mean deployment mechanisms (AB3 proof/source reading). AB3's retention implementation preserves its exact fixed pool rather than reproducing every iCEM refinement.
- **Existing implication:** direct definition implies the entire statement. Independent flattened references check four AB3 and all 23 AB4 solves plus three tie fixtures.
- **Remaining uncertainty / significance:** no novelty uncertainty worth promoting. Does not certify continuous-action/global search quality or physical optimality; separates loss of a sampled plan from prediction/readout error.

## AB4-M2 — Local NGC error bound reused under explicit premises

- **Statement:** for fixed graph/goal, set \(f(q)=\|q-g\|-\min\{d_{(15)}(q),d_{(15)}(g)\}\) and \(r(q)=\tfrac12\min\{|f(q)|,d_{(5)}(q)-d_{(4)}(q)\}\). If \(\|z-q\|<r(q)\), then \(|C(z,g)-C(q,g)|\le\|z-q\|\).
- **Assumptions:** Euclidean node distances; same goal and graph; positive margins; fixed local branch and query-anchor set; exact arithmetic. Our frozen latents have dimension 192. Float32 online scoring is separately audited.
- **Classification:** **independently derived specialization of standard consequences**, already recorded/proved as AB-M4; not an AB4 result.
- **Established ingredients / references:** reverse triangle inequality; order-statistic nonexpansiveness; nearest-neighbor gap preservation; minimum of a fixed family of 1-Lipschitz terms. Heinonen–Koskela–Shanmugalingam–Tyson §4.1 p.104, Eq.(4.1.2)/McShane–Whitney argument, previously read; NGC v1 Eq.(2)/Algorithm 1 and pinned cost source inspected again. Existing ingredients imply the statement with no new technique.
- **Independent proof / application:** earlier independent derivation retained unchanged. AB4 evaluates the same sufficient condition on retained queries; 0/35 NGC-controller queries pass. This is inconclusiveness of that sufficient condition, not a necessity statement or controller-failure proof.
- **Novelty uncertainty / significance:** no new extension promoted. Generic switching irregularity was already established; practical usefulness of a prospective certificate remains unvalidated. Anchor/branch changes and observed error norms are not calibrated predictive uncertainty.

## AB4-M3 — Prediction/readout attribution and physical regret premises

- **Statement:** on one finite candidate set, if \(|J_i-c_i|\le\alpha\), \(|c_i-\widehat c_i|\le e\) for every candidate and the selected predicted score is within \(\delta\) of the pool minimum, then \(J_{\widehat i}-\min_iJ_i\le2(\alpha+e)+\delta\).
- **Assumptions:** common physical objective and valid numerical calibration scale; uniform bounds on the same finite pool, not average errors or an adaptively inspected five-query subset. Terminal scores and native any-step success are distinct objectives.
- **Classification:** **standard consequence**, identical to AB-M2/AB1 applied comparisons below.
- **Established sources / implication:** previously read finite-comparator arguments, including You et al.2607.10362v1 AppendixF.6.2 TheoremD4(i)–(ii), Eqs.(57)–(58), and stronger approximate-information-state results cited in AB-M2. Existing triangle-inequality/comparator proofs imply the claim. No new proof is needed or claimed in AB4.
- **Independent proof / uncertainty:** prior proof preserved. AB4 verifies only recorded-pool \(\delta=0\); prospective uniform \(\alpha,e\) remain unestablished. Prediction/physical ranking reversals are descriptive applications, not new theorems or sufficient causal failure explanations.
- **Scientific significance:** prevents conflating a correct optimizer return, a faithful latent predictor, a calibrated physical readout and a sufficient representation. No originality claim; no application guarantee promoted.

## AB4 empirical and implementation provenance

The independent-reference simulator/graph calculations and eight physical episodes are **verified numerical implementation checks and descriptive empirical evidence**, not mathematical novelty categories. Source-order pair selection, exposed published-record caveat, source-reconstruction status, checkpoint-training overlap uncertainty, history gate and resource records are explicit in the AB4 reports. All published NGC mechanisms and author implementations remain attributed. A new method/theorem would require a separate correctness and theorem-level originality assessment before promotion.

## DAC3 completed empirical assessment

The freeze-stage hypothesis above has now received its bounded test. All four methods achieved 0/2 native successes; both relative variants have worse terminal margins than NGC on both episodes, and every learned selector has higher common-pool mean physical regret on each source episode. **Classification: bounded descriptive negative evidence for this fitted configuration; no verified new contribution.** It does not disprove a universal learning hypothesis. The conditional mathematical inequalities remain standard and valid under their stated premises; the empirical calibration does not establish those premises. No theorem or method is promoted as a potential paper contribution. Conclude the current DAC formulation and preserve the full [scientific report](../research/DAC3/SCIENTIFIC_REPORT.md).

## LGP4-M1 — finite-union retention (standard consequence)

Statement: for nonempty finite candidate sets A1,A2 and the same real-valued predicted cost J, min over A1 union A2 J equals min(min over A1 J,min over A2 J). Assumptions: common context/objective/scale and all candidate costs evaluated; deterministic ties handled consistently. Proof: every union element belongs to at least one set; each set minimizer is in the union. This elementary identity underlies the best-retention step in established multistart optimization (Martí and Moreno-Vega2003 §1/Fig.1; see LGP4_TARGETED_VERIFICATION.md). Independent proof complete; existing results imply it; no novelty uncertainty or contribution claim.

It does NOT imply that splitting budget dominates a full search: fixed-budget candidate sets are not nested. It also does not imply lower physical cost when predicted scores misrank. LGP4 separately measures proposal availability and selection regret. Scientific significance: prevents confusing a correct union selector with a control improvement guarantee. Classification: standard consequence, not original theorem.

## LGP4-H1 — fixed-allocation control benefit (empirical hypothesis)

Hypothesis: a prespecified two-start guided/unguided split improves actual native PushT decisions compared with matched full searches and two unguided starts. Assumptions/contract: frozen checkpoint/prior/NGC/history/action interface,9001 deployment scores, pairs96–97, seeds42/43; prior training independence is not certified. Closest art: TD-MPC2 §3.2, POPLIN §4.1, multistart Fig.1, mixture CE (§III-C in Moss2020). None implies this benchmark-specific conclusion. Independent proof: not applicable; empirical test pending. No originality claim; prospective outcomes decide retention or closure. Classification at freeze: unresolved empirical hypothesis, not mathematical conjecture/theorem.

## LGP4-M2 — applicability of established adaptive allocation

Reference result, not a new claim: Jamieson–Talwalkar arXiv:1502.07943v1 Theorem1/AppendixA, reviewed in LGP4_TARGETED_VERIFICATION.md. Classification: established theorem; independent proof not reproduced. Fixed context/seeds and independent starts can define allocation-independent predicted-cost sequences. Bounded best-so-far scores converge, but physical ranking and useful finite-budget convergence rates are not supplied. Therefore the theorem does not establish our desired physical decision benefit. Remaining uncertainty concerns applicability and empirical signal quality, not theorem originality. Adaptive-allocation relevance remains unresolved independently of uniform-split performance.

## LGP4-H1 empirical resolution and allocation amendment

All four controllers succeed1/2 on frozen pairs96–97. UG reaches pair97 at23 actions versus UU24 and U/G25, with richer initial inspected hit availability, but does not resolve pair96. Classification: verified descriptive/mixed empirical evidence, not a universal theorem, proof of superiority or rejection of adaptive allocation. No novel algorithm claim.

## LGP4-E1 — physical nonmonotonicity under deeper predicted-cost optimization

Exact observed statement: on saved LGP3 pair95/P1 initial seed42 search, the15-iteration predicted-cost retained candidate hits (terminal M=.7465975626), whereas the30-iteration retained candidate does not (M=1.1472535412), despite predicted scores decreasing2.247771740→2.017289162. On pair94 the same guided-depth comparison instead improves1.638595422→.427396390 and creates a hit. Assumptions: original frozen source, clipping/normalization, image/history contract; each diagnostic is a25-action replay of a fixed stored candidate, not an additional closed-loop policy. Established ingredients: surrogate-objective mismatch, best-retention finite-set optimization, prior DAC/AB evidence. Closest sources: POPLIN §4.1/appendixA.7 and the existing LGP1/DAC literature register; no stronger theorem is needed to establish these numerical observations. Independent audit:24 candidate selections and624 native states verified. Classification: independently reproduced empirical specialization/counterexample to a monotonic physical-improvement assertion; not a novel mathematical counterexample. Scientific significance: allocation must account for both productive depth and proxy overoptimization. Physical usefulness of deployable allocation signals remains unresolved.

## LGP5-M1 — physical marginal value of computation

**Statement/assumptions:** Fix context/RNG, finite candidate sets, frozen deterministic NGC selector and evaluator costJ. Δ_b=J(probe-selection)−J(allocation-selection); Δ_G−Δ_U=J(a_U)−J(a_G). **Ingredients:** algebra; final-decision utility in Hay et al.2012 §2 Definitions1/3/6/Theorem4. **Classification:** established framing and standard consequence. **Existing implication:** metareasoning already formulates value of computation; its calibrated posterior selector does not certify frozen NGC. **Proof:** explicit cancellation in research/LGP5/MATHEMATICS.md. **Novelty uncertainty:** no originality claimed. **Significance:** labels marginal physical benefit instead of current objective quality.

## LGP5-M2 — availability/selection decomposition and surrogate counterexample

**Statement/assumptions:** Finite inspected candidate sets; J(a_selected)−min_union J equals within-set selection error plus availability loss. Nested sample retention is monotone inq but notJ; q(a)=1,J(a)=0,q(b)=0,J(b)=1 gives deterioration. **Ingredients/references:** finite minimization/algebra; prior LGP4-M1 retention; standard model-misspecification distinction, Hay2012 terminal posterior selector versus a constrained surrogate selector. **Classification:** standard consequence / independently written elementary counterexample, not novel. **Proof:** displayed decomposition and two-element substitution in MATHEMATICS.md. **Existing implication:** elementary optimization fully implies conclusions. **Uncertainty:** none about finite identity, no global-control claim. **Significance:** separates allocation failure, candidate availability and ranking in this specific inspected bank.

## LGP5-H1 — deployable marginal-value prediction

**Statement:** Five observable search-statistic differences may predict which protected continuation has lower physical terminal margin. **Assumptions:** stable development-to-evaluation relation; common action/observation/task contracts; episode-grouped supervision. **Closest art:** Hay2012 computation selection; Cicirello–Smith2005 Theorem1(restrictive Gumbel assumptions); Gagliolo–Schmidhuber IDSIA-02-07 §5 Algorithm1/§6 Eq20 and Algorithms2/3(runtime reward and best-allocator comparator); AdaReP2026 Algorithm1/AppendixB(local perturbation/proxy assumptions); StopTheDream primary access blocked, overlap unresolved. **Classification:** unresolved empirical hypothesis, not new theorem. **Proof:** none. **Novelty uncertainty:** substantial; adaptive computation/regression already established. **Significance:** bounded test of physical marginal-value predictability under imperfect world models. No potential paper-contribution promotion before full contemporary originality/correctness review.

## LGP5-E1 — completed empirical test and scope of the negative result

**Exact observations:** the frozen five-feature ridge allocator selects AU for all eight prospective seed cells from four source episodes; all eight directional labels favor AG. Its mean native terminal margin5.164672 is worse than UG5.158566 and G5.017421. All five actual controllers succeed at action25 on the one frozen pair98 case. Ninety of240 saved dependent depth transitions improve predicted NGC while worsening physical margin. The protected allocation oracle averages5.035560 and the all-bank oracle4.958611; these are evaluator-only realized-bank quantities.

**Assumptions/contract:** unchanged model, prior, NGC, native physics/actions/history;9,001 deployable sequence scores; prospective episode split; two dependent seeds per episode;16 inspected physical candidates per output. Exposure to published prior fitting/validation is explicit; no independently certified training holdout. **Classification:** verified descriptive empirical evidence and independently implemented specialization, not a mathematical theorem or a disproof of general marginal-value predictability. LGP5-H1 remains unresolved generally; this fitted mechanism is not validated.

**Established ingredients/closest references:** LGP5-M1/M2, Hay et al.2012 §2 Definitions1/3/6/Theorem4; Cicirello–Smith2005 pp1356–1358/Theorem1; Gagliolo–Schmidhuber §5 Algorithm1/§6 Algorithms2/3/Eq20; AdaReP §3–4/AppendixB. Existing theory supplies the framing and elementary counterexample, but does not imply these benchmark-specific outcomes. StopTheDream primary-text access remains unresolved and blocks a completed contemporary originality claim.

**Independent correctness status:** separate RNG/NumPy recurrence, native-geometry, execution-prefix and augmented-least-squares checks pass;36 fold predictions and frozen thresholds independently verified. This is internal independent calculation, not external replication. **Novelty uncertainty:** substantial; no theorem/algorithm is promoted. **Scientific significance:** separates stochastic continuation value, protected-exploration/depth cost, candidate availability and physical ranking. Oracle headroom need not be predictable, and mean prediction correction does not ensure native decision improvement. Residual-conditioned allocation and subsequent replanning remain untested.


## IS-M1 — finite-pool availability and selection identity

**Exact statement/assumptions:** For finite nonempty C⊆U, selected a∈C and a common real objective J, J(a)−min_U J = [J(a)−min_C J]+[min_C J−min_U J], with both terms nonnegative. **Ingredients:** add/subtract a minimum and set inclusion. **Closest references:** existing LGP5-M2; Search or Scoring,2611.25347v1 §3/S4 (local pool/reference diagnosis). **Existing implication:** elementary optimization fully implies the identity; no new theorem. **Independent proof:** written in research/IntegratedStudy/MATHEMATICAL_QUESTIONS.md §2. **Classification:** standard consequence. **Novelty uncertainty:** none claimed; a finite inspected union is not a global oracle. **Significance:** makes candidate support and selection distinct without pooling their empirical measurements.

## IS-M2 — relative-error decision bound

**Exact statement:** If q(a_q)≤min_C q+δ and |(Q(a)−Q(b))−(q(a)−q(b))|≤ε for every a,b∈C, then Q(a_q)−min_C Q≤δ+ε. A pointwise bound η implies ε≤2η. **Assumptions:** finite nonempty C, real scores in comparable units, a uniform pairwise condition on the evaluated set. **Ingredients:** approximate minimization and triangle inequality. **Closest references/locations:** Predictability2607.10362v1 AppendixF.6 D4(i–ii); approximate-value-equivalence2022 Proposition2/Theorem2 under stronger global model/policy assumptions; previous DAC/R3 finite-set comparisons. **Existing implication:** standard perturbation arguments imply the result. **Independent proof:** §3 gives the two-line substitution at a minimizer of Q. **Classification:** standard consequence, not a new calibration theorem. **Uncertainty:** empirical marginal errors do not establish the uniform event for adaptive CEM or selected plans. **Significance:** identifies the missing decision-relevant assumption; raw NGC and physical cost are not automatically calibrated.

## IS-M3 — finite-horizon performance difference on histories

**Exact statement:** For finite K, shared initial law/stage and terminal costs, integrable values and policies π,ρ on full histories, J(ρ)−J(π)=E_ρ Σ_k[Q_k^π(H_k,A_k)−V_k^π(H_k)]. **Assumptions:** values use the same real transition law; time/controller memory and stopping are represented, with absorbing padding after native success. **Ingredients:** Bellman conditional expectation, tower property and telescoping. **Closest reference:** Kakade–Langford2002 Lemma6.1 (discounted analogue); classical finite-horizon dynamic programming. Primary PDF located but text extraction corrupted; full original proof reading is not asserted. **Existing implication:** the standard performance-difference identity implies this finite-horizon specialization; an independent full elementary derivation is provided in §4. **Classification:** independently derived specialization of established mathematics. **Novelty uncertainty:** no originality claim. **Significance:** changes in policy visitation prevent converting an initial-query replay result into a closed-loop guarantee.

## IS-M4 — acceptable-action intersection within representation fibres

**Exact statement:** For a finite history family and nonempty defined action domain, a deterministic policy depending only on φ can choose an action in every history's acceptable-action set iff the intersection of those sets is nonempty in every fibre of φ. **Assumptions:** fixed goal/time/objective/constraints encoded in the histories; finite family avoids a measurable-selection issue. **Ingredients:** definition of a function constant on a fibre and set intersection. **Closest reference:** Li–Walsh–Littman2006 §3.1–3.3, Definitions1–2 and policy/model-irrelevance distinctions; Grimm2020 §3 Bellman/value equivalence; existing R3A linear sufficiency appendix. **Existing implication:** standard policy-existence reasoning implies this condition; it does not prove a learned abstract MDP is valid. **Independent proof:** necessity and sufficiency in §5. **Classification:** standard consequence. **Uncertainty:** finite reference-policy probes are not optimal-value or irreducible-alias proofs; continuous-space selection needs further assumptions. **Significance:** keeps representation information distinct from metric choice, Markov sufficiency and constraints.

## IS-Q1 — continuation-relevant decision reliability

**Exact proposed question:** At fixed admissible prefixes, how do predicted NGC, realized-encoding NGC, native terminal cost and remaining-task outcomes under a frozen continuation policy disagree, and which corrections improve actual repeated-query control at matched cost? **Assumptions:** exact evaluator restoration; deployable observation/action contract; episode-separated supervision; explicit continuation policy/time/seed distribution; population inference clustered by source episode. **Ingredients:** IS-M1–M4, Bellman/value-equivalence and MPC terminal-cost theory. **Closest prior art:** Search or Scoring §3–4/S18; When Low Prediction Error Misleads Planning §§3–5/7; Planning Limits §§4–7; Stuck in Place §3–4; StopTheDream official author replies (PDF equations/proofs pending). Rawlings–Mayne–Diehl §2.4.2/Proposition2.18/Theorem2.19 already supplies terminal/stability results under assumptions absent here. **Existing implication:** prior work already implies that generic attribution, horizon/subgoal comparisons and value-aware planning are established directions; it does not supply our proposed benchmark-specific experimental outcomes. **Proof status:** no new theorem proved. **Classification:** unresolved research question; a potentially original extension has not been established. **Novelty uncertainty:** high; StopTheDream PDF and Haoran Li workshop manuscript remain unread. **Significance:** one coherent problem connecting actual physical outcomes to repeated latent decisions, replacing further unsupported allocator tuning.

## IS-S1 — source-count and resource estimates are administrative, not findings

Metadata-only inspection identifies204 provisionally eligible unused graph-excluded source episodes after removing43 known earlier offset100 sources. Only57 are unused original offset100 pairs; eight are in the published prior-validation range. The200-episode proposal and220–505 CPU-hour forecast are not executed results or a statistical power guarantee. Exact file hashes, counting caveats and arithmetic are in research/IntegratedStudy/FEASIBILITY_METADATA.json and COMPUTE_PLAN.md. **Classification:** descriptive administrative feasibility evidence, not a theorem or novelty claim. Existing experiment records provide runtime anchors; long-horizon/physical-search rates remain unmeasured. All prior scientific files are preserved.

## ICP-C1 — policy-conditioned terminal continuation identity

**Exact statement:**Q_t^π(y,a)=E[I_a+(1−I_a)V^π_{t+r}(Y')|y,a], with native success during the fixed prefix absorbed. **Assumptions:** complete physical/controller state or valid history conditional law, bounded finite task, specified continuation policy/randomness/budgets. **Ingredients:** conditional probability and tower property. **Closest references:** Bertsekas2005 pp312,314–316, Proposition3.1/Example3.1 and proof; classical rollout/DP. **Existing implication:** established DP fully implies the identity and stronger exact-rollout improvement under additional admissibility/value conditions. **Independent proof:** CONTINUATION_MATHEMATICS.md C1. **Classification:** independently derived specialization. **Novelty uncertainty:** none claimed; physical value at a snapshot is not the deployable conditional value or optimal reachability. **Significance:** correct target for remaining-task diagnostics.

## ICP-C2 — finite-pool continuation-value estimation and regret

**Exact statement:** simultaneous|q̂_a−Q_a|≤εimpliesQ(a*)−Q(argmaxq̂)≤2ε; fresh independent stream indices with fixedMprefixes yieldPr(maxerror>ε)≤2Mexp(−2nε²). Simultaneous intervals imply the explicit regret interval in C2. **Assumptions:** fixed pool conditional on its generation, independent continuation streams across indices, bounded Bernoulli outcomes, fixed policies; pairing across candidates is allowed. **Ingredients:** perturbation bound, Hoeffding/union bound and binomial-tail inversion. **References:** Hoeffding1963 Theorem2/proof§4; Clopper–Pearson1934 pp404–407 Eq4–5; existingIS-M2/PredictabilityAppendixF.6. **Existing implication:** these established results imply all claims; stronger concentration/selection techniques already exist. **Proof status:** elementary independent derivations written, numerical boundary audit included in final verification. **Classification:** standard consequence. **Uncertainty:** no adaptive stopping/selected-plan marginal coverage claim;0/8does not establish unreachability. **Significance:** separates descriptive empirical maxima from certified regret and informs seed allocation.

## ICP-C3 — repeated-replanning value difference

**Exact statement:**V^μ_0−V^π_0=E_μΣ_k[Q^π_{τ_k}(Y_k,A_k)−V^π_{τ_k}(Y_k)] for finite decision times, time-augmented state and absorbing native success. **Assumptions:** consistent real transition/policy law and terminal success indicator; common decision schedule or explicit duration/time augmentation; integrability. **Ingredients:** telescoping and conditional expectation. **References:** existingIS-M3; Bertsekas2005 Proposition3.2and backward-induction proof pp315–316; Kakade–LangfordLemma6.1 is a discounted analogue whose primary proof remains incompletely extracted. **Existing implication:** standard performance-difference/DP results cover the specialization; no novelty claim. **Independent proof:** C3and a finite-state exact-enumeration audit. **Classification:** independently derived specialization. **Uncertainty:** initial continuation estimates do not evaluate the whole occupancy-dependent sum; RNG/controller memory cannot be ignored. **Significance:** requires actual repeated-replanning intervention trajectories for rescue claims.

## ICP-Q1 — continuation-preserving latent decisions

**Exact question:** when do terminal P/E/Jrankings disagree with finite-timeQ^πunder specified U/G continuations, and does an information-matched terminal continuation reference reduce repeated-replanning regret at explicit total cost? **Assumptions:** frozen source roles, complete restoration, fixed native goal, policy/time/computation conditioning and source-clustered inference. **Ingredients:** ICP-C1–C3, value equivalence and directed reachability. **Closest references:** Grimm2020 §3/A.1; SoRB§§2.2–2.4/Algorithm1; PlanningLimits§§6.2–6.3; StopTheDreamauthor discussion; unresolved HaoranLi manuscript. **Existing implication:** generic rollout, value-aware representations, graph waypoints and outcome scoring are established; no prior theorem supplies the proposed application-specific findings. **Proof status:** no new theorem or general claim. **Classification:** unresolved. **Novelty uncertainty:** high pending primary-source access and prospective broader evidence. **Significance:** coherent contribution target, not authorization for a new scorer/allocator/architecture.

**Target-equivalence qualification:** if a published outcome scorer is trained on native episode success after a candidate prefix and a specified suffix policy, E[label|history,prefix] is our deployable continuation-value target by definition. StopTheDream may have exactly this semantics; its primary label-generation protocol remains unread. Introducing Q notation, budget conditioning or a lightweight success head does not establish originality. This is a standard conditional-expectation observation, with no new theorem claim.

## ICP-S1 — local binomial and finite-cohort seed uncertainty

**Exact statement:** Conditional on frozen contexts/pools and an estimation-only selector, let p_{i,b_i} and p_{i,u_i} be fresh-stream success probabilities. For N configurations, Clopper–Pearson intervals at individual error alpha/(2N) simultaneously cover their2N probabilities with probability at least1-alpha. Averaging [L_{i,b_i}-U_{i,u_i},U_{i,b_i}-L_{i,u_i}] bounds the finite-cohort mean effect. Identical executed prefixes under identical suffix conventions contribute exactly[0,0]. **Assumptions:** iid Bernoulli continuation streams within each fixed configuration/prefix, independent fresh versus estimation stream banks under the stated PRNG idealization, fixed stream counts; arbitrary dependence across configurations and paired prefixes is allowed. **Established ingredients:** binomial test inversion, Bonferroni/union bound and monotonicity of addition. **Closest sources/locators:** Clopper–Pearson1934, Biometrika26(4),404–413; SciPy1.11.4 and1.18.0 _binomtest.py::_binom_exact_conf_int and proportion_ci, inspected directly; existing ICP-C2. No newly accessible publisher proof is claimed in this verification. **Existing implication:** those standard ingredients fully imply the result. **Independent proof:** Campaign/SEED_AND_SOURCE_UNCERTAINTY.md S1–S2. **Classification:** standard consequence. **Novelty uncertainty:** no originality claimed. **Significance:** avoids substituting source-bootstrap variation for finite-state planner-seed uncertainty or reporting zero-width certainty from zero hits. It is not a population bound over unseen sources.

## ICP-S2 — exact-duplicate qualification of continuation regret intervals

**Exact statement:** Given simultaneous intervals for distinct prefix values p_a and selected b, finite-pool regret max_a p_a-p_b lies in [max(0,max_{a!=b}(L_a-U_b)),max(0,max_{a!=b}(U_a-L_b))]. A singleton pool has exactly zero regret; if selection is data-dependent, simultaneous coverage still covers it. **Assumptions:** the same declared continuation policy/context; deduplication means identical physical commands and suffix information/randomness conventions; no claim about uninspected actions. **Ingredients/closest references:** existing ICP-C2/IS-M2, interval arithmetic and finite maximization. **Existing implication:** elementary optimization implies the sharper self-comparison treatment. **Independent proof:** Campaign/SEED_AND_SOURCE_UNCERTAINTY.md S3, with rectangle-corner verification prepared separately. **Classification:** standard consequence. **Novelty uncertainty:** none claimed. **Significance:** preserves exact-zero identical-policy contrasts without confusing them with absolute recoverability or generalization.

## ICP-C5 — mean hitting time versus deadline continuation value

**Exact statement:** a smaller finite E[τ] need not imply a larger P(τ≤b) at a fixed deadline. Example: τ_A=20 surely; τ_B=5 with probability .9 and200 with probability .1; means20<24.5 but deadline10 success probabilities0<.9. **Assumptions:** fixed continuation policy and well-defined finite hitting times; this is an abstract finite distribution, not a simulator finding. **Ingredients:** expectation and CDF; usual stochastic order. **Closest textbook:** Shaked–Shanthikumar2007 §1.A.1, pp3–4, Eqs1.A.1–1.A.7; publisher preview and derivation from upper-set indicators to increasing test functions read. **Closest method:** SoRB §2.2 and §3.1 already supplies a distributional distance representation, not just a mean. **Existing implication:** standard stochastic-order theory implies the distinction; the distance distribution can supply deadline probabilities within its range under matching policy/calibration. **Independent proof:** explicit substitution in C5 and finite arithmetic audit. **Classification:** standard consequence / independently written elementary counterexample. **Novelty uncertainty:** no originality claimed. **Significance:** requires distinguishing goal-distance averages, deadline success and policy changes in graph/terminal-value comparisons. Primary textbook preview: https://page-one.springer.com/pdf/preview/10.1007/978-0-387-34675-5_1.

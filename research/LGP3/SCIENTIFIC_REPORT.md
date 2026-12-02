# LGP3 — validation outside PRISM's published fitting range

Completed2026-12-02. Accepted LGP2: `381de8ba48ecc0dcbdc4605c5b9aae962523aff9`. Prospective LGP3 freeze: `f60be3da7a4469deaf559dec227a551826e1464a`. All three fixed cells and nine actual controller episodes completed continuously, without tuning, replacement, retraining or a new scoring model.

## Main result and decision

**A selective efficiency benefit persists outside the published gradient-fitting range; a native-success advantage does not replicate.** Unguided NGC-best and PRISM mean initialization each succeed2/3. Gaussian fusion succeeds1/3. Mean-only reaches pair94's goal in25 actions instead of135, but both guided methods take longer than unguided NGC on pair95. Fusion improves goal margin on pair93 without succeeding and fails pair94, where the other two controllers succeed.

| Controller | Pair93 | Pair94 | Pair95 | Native successes |
|---|---|---|---|---:|
| P0: unguided NGC-best | Fail; terminal M4.901 | Success at135; M0.930 | Success at24; M0.967 | 2/3 |
| P1: PRISM mean initialization | Fail; terminal M5.379 | Success at25; M0.427 | Success at47; M0.983 | 2/3 |
| P2: PRISM Gaussian fusion | Fail; terminal M2.511 | Fail; terminal M7.825 | Success at49; M0.874 | 1/3 |

Failures use the full200-action budget. Success is the unchanged native condition M<1, where M=max(joint pusher/block position error/20, wrapped T-angle error/(π/9)). [All terminal/minimum margins, position/angle errors, paths, first hits and CPU](RESULTS.md).

**Decision:** retain P0 and P1 as the principal comparison baselines, preserve P2 as an informative alternative, and do not choose fusion as the default. The evidence supports a narrow investigation of when proposal guidance preserves useful candidate availability versus losing it or exposing NGC ranking errors. It does not yet justify an original method, another scoring head, value learning or hierarchy. The specific evidence and falsifiable follow-up are in [CONTRIBUTION_ASSESSMENT](CONTRIBUTION_ASSESSMENT.md). This controlled validation cycle is complete; no further execution follows from unused CPU.

## What independence means here

The original pinned PushT offset100/pair-seed0 file contains exactly seven episodes beyond the published fitting range, pairs93–99. The user prospectively fixes93–95, planner seed42:

| Pair | Original source episode | Start | Goal | Source length | Existing graph exclusion |
|---:|---:|---:|---:|---:|---|
| 93 | 16892 | 0 | 100 | 112 | Verified |
| 94 | 17307 | 94 | 194 | 204 | Verified |
| 95 | 17347 | 97 | 197 | 204 | Verified |

The pair file's SHA256 is `f39e8394a3335f7debb343c330a1756f4450338643a98b785eda6d975394650d`; its primary Git blob matches the retained source manifest. The graph is the same reconstructed5000-node NGC graph, with the same packed hash and source-defined evaluation exclusions. No new graph was built. Selected input hashes, mirror mapping and bounded access are in [SOURCE_VERIFICATION](SOURCE_VERIFICATION.json) and [run01](../../results/LGP3/01-prospective-source-inputs/inputs.json).

The pinned [official training source](../../references/LGP2/prism/train_prior_head.py) uses half-open fitting episodes[0,16817) and validation[16817,18685), selects the minimum-validation-NLL state, and fits its action scaler on the entire NaN-filtered action column. Thus all selected cases are **recipe-disjoint from prior gradient fitting, but inside the published validation range**. Validation could have influenced the released checkpoint selection; full-dataset normalization also uses information beyond the fitting range. The released artifact lacks an exact membership manifest, and world-model training exposure remains uncertified. These are not independently certified training holdouts. The mirror's train/eval names are transport partitions and do not change that statement. [Exact source lines and prior-art limitations](../../literature/LGP3_TARGETED_VERIFICATION.md).

All three goals are intermediate demonstration frames. The released MLP was trained with episode-end goals; this applicability limitation is preserved. No goal, success threshold, prior strength or task restriction was changed to favor guidance.

## Unchanged controller semantics and prospective alias correction

The official encoder/projector/dynamics weights, original released prior, image/action normalization, effective clipping and renormalization, full NGC, and executed history remain unchanged. Every query uses300 samples×30 CEM iterations,30 elites, the original covariance refit, final-mean scoring and best retention across9,001 sequences. P0 initializes mean0/std1. P1 uses the prior mean with std1. P2 uses the pinned Gaussian-product rule with scale1, variance epsilon1e−8 and initial std floor0.05. The horizon/execution block is25 primitive actions, with at most200 per episode. Later queries retain the published up-to-three-frame executed history.

The only implementation repair is tensor ownership: cloned prior tensors go into the solver while original mean/std tensors remain immutable for evaluator diagnostics. Per-query assertions enforce this. Before new outcomes, all three initial distributions match the old implementation, and an old LGP2 P1 query reproduces every9,000 sample/score, fitted mean, scored final mean, shortlist, selected index and RNG state exactly. [Regression audit](../../results/LGP3/02-immutable-prior-regression/audit.json). Historical aliased records and their additive LGP2 correction remain untouched. LGP3 requires no retrospective correction.

This remains an attributed adaptation of PRISM to the established NGC/CEM framework, not a reproduction of its complete MPPI experiment or a new algorithm. The prior's standard deviation describes demonstrated action spread; it does not certify physical uncertainty or safe decisions. PRISM already reports nonuniform mean-versus-fusion behavior under CEM ([v2 §IV-E/TableVI](https://arxiv.org/html/2606.07974v2#S4.SS5)); these new cases do not make that observation novel.

## Candidate availability at identical initial contexts

The following physically evaluated counts refer to the inspected16-plan shortlist, not the entire9,000-sample search or the reachable set. Native-hit means a candidate reaches M<1 at any of its25 simulated steps. The extra raw-prior mean is a separate evaluator diagnostic after deployment selection.

| Pair | P0 native-hit candidates | P1 native-hit candidates | P2 native-hit candidates | Best terminal M: P0/P1/P2 |
|---|---:|---:|---:|---|
| 93 | 0 | 0 | 0 | 1.960 /2.272 /1.626 |
| 94 | 0 | 8 | 0 | 2.393 /0.322 /4.188 |
| 95 | 9 | 3 | 0 | 0.719 /0.858 /1.066 |

Pair94 is direct evidence that mean-guided search can make useful candidates available outside the published fitting range. Its raw prior-mean sequence fails badly (terminal M11.378), while search finds eight native hits and selects one. Thus the improvement comes through guided search, not direct execution of a successful demonstrated-looking mean. Actual pusher path is430.1 versus1954.7 for unguided NGC; episode CPU is18.00 versus111.08 seconds, with one versus six replans.

Pair95 supplies the counterexample to uniform benefit. Unguided search already offers nine hits and selects one, succeeding at action24. Mean guidance offers three hits but does not select one initially; fusion offers none. Their later successes occur at47 and49 actions, with longer paths476.4/376.9 versus290.9. All raw prior means fail at these matched initial states. No initial raw-prior outcome selects deployed actions.

Fusion's initial mean standard deviations on pairs93/94/95 are0.434/0.586/0.387 versus1 for P0/P1. These are arithmetic averages across action coordinates, not confidence levels. PoG changes **both** the mean toward the default proposal and the covariance. The comparison therefore does not isolate narrowing as the cause. Existing CEM refits and action clipping add further effects; attributing every regression to uncertainty weighting would exceed the evidence.

## Residual mechanism attribution

**Retention is correct.** Every deployed plan attains the minimum predicted NGC cost among its scored9,000 samples and final mean; recorded optimization residual is zero. That certifies best retention among scored records, not global optimization or adequate physical coverage.

**Availability can fail despite a useful alternative proposal.** Pair94/P2's initial shortlist has no native hit and best terminal M4.188; P1's matched initial shortlist has eight. Pair95 shows the reverse advantage of the unguided proposal over guidance. This is a concrete proposal-dependent availability tradeoff under fixed information and per-query budget, not a learned-score intervention.

**Scoring can miss available success.** At pair95/P1's initial query, three candidates succeed, best terminal M0.858, but the chosen sequence reaches only M1.147. Evaluating NGC on actual encoded outcomes still selects that same candidate, with terminal regret0.289. Prediction correction alone therefore does not resolve this particular local delay. This does not prove representation ambiguity or that the readout is wrong as a long-horizon value; it shows a mismatch with the native short-horizon criterion.

At pair94/P0's query starting at action100, four candidates and the separate raw prior reach native success; the deployed sequence's minimum margin is1.082. The controller eventually succeeds at135. This is another local delay, not an unsuccessful full episode. Terminal margin and within-sequence first hit remain different quantities.

**Prediction error and readout mismatch coexist.** At pair94/P2's initial query, selected predicted NGC is3.976 and realized NGC61.246. Yet replacing predictions with realized NGC selects a physically worse candidate: terminal-margin regret rises from0 to8.975. Realized-NGC/physical-terminal-margin Spearman correlation in that pool is−0.621. This finite-pool example cautions against treating lower latent error as a sufficient physical-decision objective. It is not evidence that inaccurate prediction is generally beneficial.

**Pair93 remains unresolved.** All24 visited shortlists and their raw-prior diagnostics lack a native-hit sequence. Fusion reduces terminal/minimum margin to2.511/1.621 versus4.901/2.171 for unguided NGC, but nobody succeeds. This establishes a failure of the tested controllers and inspected candidates. It does not prove horizon insufficiency, global unreachability, or a need for a new encoder/value learner.

Across44 dependent queries, seven inspected pools contain hits and two do not select a hit. Four raw-prior diagnostics hit, one while the selected plan does not. These are diagnostic counts, not44 independent replications or prior-only controller results. Later own-policy averages are kept separate from matched initial contexts in [RESULTS](RESULTS.md).

## Relation to LGP2 and scientific limits

LGP2 reports0/3,1/3,1/3 native successes on pairs23–25, which overlap the published fitting recipe. LGP3 reports2/3,2/3,1/3 on the specified different cases. Do not pool those cohorts into a single success estimate or infer that fitting overlap caused the difference. Case geometry, goal convention and one fixed planner seed limit such an inference.

LGP3 supports selective mean-guidance efficiency beyond the fitting range. It does not establish higher native success, consistent guidance superiority, calibrated prior uncertainty, novelty or independent generalization. No third score head or stage6 method was implemented. Both guided configurations and all their negative findings remain preserved.

## Audit, computation and delivery

The independent audit reconstructs all44 CEM searches exactly from seed42, verifies retained selection, action transforms, all executed prefixes, matched initial contexts and20,537 source-native state checks. Direct functional evaluation of the original prior head has maximum error0; independent initialization arithmetic differs by at most1.18e−7. All immutable-prior records and frozen sources pass. This is an internal independent-calculation/source-conformance audit, not an external laboratory replication. [Verification](../../results/LGP3/07-independent-verification/verification.json).

**Scientific CPU:835.784563 /1,800 seconds**, eight successful accounted runs, no failed or unresolved reservation. One worker/thread and the5-GiB reserve were maintained. The nine episodes execute1,080 actual actions. Their44 queries score396,044 deployed model sequences plus44 evaluator-only scores and748 physical candidate replays (18,700 forward steps). The pre-evaluation old-case audit adds9,001 model sequences and one prior-head inference. P1/P2 use29 deployed prior-head inferences; P0's15 are diagnostic-only. Every inference, replay, import, analysis and figure run is charged. Episode CPU includes evaluator diagnostics; early success legitimately reduces total episode computation, while per-query budgets remain matched.

Only8,650,752 bytes of additional bounded source blocks were downloaded; model/prior/graph artifacts were reused. No full-dataset download, training, GPU or paid service occurred. The preservation audit confirms12,536 earlier tracked evidence blobs unchanged outside current navigation indices, all53 frozen files intact and268 copied source hashes valid. [Ledger](../../results/LGP3/runs.jsonl) · [final integrity](../../results/LGP3/FINAL_INTEGRITY.json) · [machine-readable summary](../../results/LGP3/06-matched-analysis/summary.json) · [queries](../../results/LGP3/06-matched-analysis/queries.json).

![Actual native margins in all nine controller episodes](../../results/LGP3/08-actual-trajectory-figure/native-trajectories.png)

Return this completed evidence for scientific review. No additional experiment, new algorithm or stage6 follows automatically from the remaining budget.

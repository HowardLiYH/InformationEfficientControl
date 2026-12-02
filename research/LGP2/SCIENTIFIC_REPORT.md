# LGP2 — PRISM-guided proposals under full NGC control

Completed 2026-12-02. Accepted LGP1: `abee4e2d48832188d7cfcc7d414c94e0f1a53d31`. Prospective deployment freeze: `df66b4e44bff76a2ea202797201ab878074cf4ec`. User-requested pause: `4c57766e7a34a244ce072604f5f3684f23a4b2b9`. No earlier scientific evidence or stopping decision was changed.

## Finding and decision

**Released PRISM proposal guidance produced actual native successes that unguided NGC did not achieve, but the result is mixed and neither initialization dominates.** All nine prospectively fixed controller episodes are complete. P0 succeeds0/3, P1 succeeds1/3, and P2 succeeds1/3. Each guided method succeeds on a different source episode; all methods fail the third. These are three paired source cases and one planner seed, not64 independent replications or an independent prior-training holdout.

| Controller | Pair23 terminal M | Pair24 terminal M | Pair25 terminal M | Native successes |
|---|---:|---:|---:|---:|
| P0: full NGC-best, unguided | 12.536 | 90.893 | 8.731 | 0/3 |
| P1: NGC-best, PRISM mean initialization | 0.862 | 12.868 | 8.975 | 1/3 |
| P2: NGC-best, PRISM Gaussian-product initialization | 9.103 | 0.918 | 9.029 | 1/3 |

Native success is the unchanged conjunction of joint pusher/block position error<20 and wrapped block angle error<π/9. Thus M=max(position error/20, angle error/(π/9))<1 exactly represents that condition. P1 first succeeds after128 actions on pair23; P2 after36 on pair24. All failures execute the full200 actions. [Complete position, angle, minimum margin, path length and timing table](RESULTS.md).

**Next decision: retain both attributed proposal-guided controllers as useful baselines and prioritize training-disjoint independent validation before choosing one or advancing to stage6.** Do not force fusion into the method or select a per-case oracle combination. No original algorithm, representation intervention, value learner or hierarchy is justified by these three cases alone. Proposal guidance warrants further validation; stage6 remains conditional and unimplemented. This phase is complete and returns for scientific review.

## Exact comparison and source compatibility

The only controller intervention is CEM initialization. P0 uses zero mean/unit standard deviation. P1 installs the unchanged released prior mean with unit standard deviation. P2 uses the pinned source product-of-Gaussians formula, scale1, variance epsilon1e−8 and initial standard-deviation floor0.05. All subsequently use the same300 samples×30 CEM iterations, top30 refit, sampled-mean convention, final-mean scoring, effective clipped actions, retained best, full5000-node NGC and executed-history evaluator. The physical horizon/execution block is25 actions, the task offset100 and maximum episode budget200 actions. No physical replay chooses deployed actions.

The official prior artifact is pinned to Hugging Face revision `4692768da32e6d022d10bc00e5cbf79e9eaa06d4`; source is pinned to `f985e31b9b9c4f4f9c7e15fd4de9bc360b9fa316`. All303 world-model state tensors, action scaling and evaluation-mode encoder/projector outputs match our existing frozen checkpoint. Prior image preprocessing preserves the source division-by255 arithmetic; existing model preprocessing is unchanged. Its511,076 parameters, output5×5×2, softplus-plus0.05 standard deviation and endpoint-goal training recipe are documented in [compatibility](COMPATIBILITY_AND_METHOD.md), with exact hashes and retained failed checks. No prior or world-model training occurred.

This is an attributed adaptation to NGC/CEM and our long-offset task, not a reproduction of PRISM's full MPPI protocol. The paper itself distinguishes CEM covariance refits from MPPI and does not find PoG uniformly superior to mean initialization on PushT ([PRISM v2, §IV-E/TableVI](https://arxiv.org/html/2606.07974v2#S4.SS5)). We preserve the published strong evidence without importing its success rates into this different contract. [Targeted source and mathematical register](../../literature/LGP2_TARGETED_VERIFICATION.md).

Source episodes5229,5744,5846 were selected prospectively by source order, excluded from the NGC graph, and evaluated with planner seed42. They fall inside the published prior training recipe's0–16816 range. The artifact does not provide an exact membership manifest. Consequently, new local evaluation does not mean unseen demonstration or checkpoint-training holdout. Goals for pairs23/24 are intermediate source frames; pair25's goal is the source episode end. The released MLP's episode-end training goals are an explicit applicability limitation, not changed to favor the method.

## Candidate availability at matched initial states

We physically replay the same16 retained/diagnostic candidates from each method's own search at identical initial states. This measures availability in the inspected shortlist, not all9,000 sampled plans or the reachable set. Later pools come from different policy trajectories and are reported separately.

| Pair | P0 best terminal M | P1 best terminal M | P2 best terminal M | Same raw prior-mean terminal M |
|---|---:|---:|---:|---:|
| 23 | 7.322 | 6.803 | 8.514 | 8.804 |
| 24 | 17.419 | 3.144 | 4.341 | 6.334 |
| 25 | 7.200 | 7.588 | 7.649 | 9.407 |

Guidance materially improves the inspected initial pool on pair24. P1 modestly improves pair23; P2 worsens it. Neither improves best terminal margin on pair25, although some minimum trajectory margins improve. No initial shortlist or raw prior sequence reaches native success within25 actions. Subsequent actual replanning, rather than post-hoc successful replay, produces the two successful episodes.

The additional raw prior-mean sequence is evaluator-only; it is not inserted into deployed selection beyond P1's normal first CEM sample. At pair24's initial state it is physically better than every inspected P0 candidate, yet both predicted and realized NGC rank it worse than P0's deployed sequence. Thus availability and scoring limitations coexist.

## Residual failure attribution

**Optimization bookkeeping is verified.** Every deployed selection attains the minimum recorded NGC score across9,000 samples and the returned mean. Optimization residual relative to those scored records is zero. This certifies retention, not a global optimum or adequate search coverage.

**Prediction error can change decisions.** At pair24/P1's initial query, the chosen sequence has predicted NGC1.368 but realized NGC66.667. The true prior-mean sequence has predicted NGC38.669 and realized NGC48.479, with physical terminal M6.334 versus6.660 for the selected sequence. This is a concrete prediction-induced ordering reversal. On P1's own pair24 contexts, mean selected terminal-margin regret is2.899; evaluator selection using realized NGC reduces it to1.375, without making that counterfactual a closed-loop result.

**NGC readout is not a native-margin certificate even with exact encoded outcomes.** At pair24/P0's initial query, NGC prefers its selected sequence both in prediction (7.065 versus38.669) and after actual encoding (8.014 versus48.479), although its physical terminal M is41.072 versus6.334 for the prior mean. The mismatch survives removal of latent prediction error for this pair. It does not establish representation non-injectivity or prove an encoder change is needed; graph/readout semantics and native physical geometry differ.

**Available short-horizon successes can be missed.** At pair23/P1, query4 starting at action100 has three successful candidates among16. The selected sequence misses (minimum M1.192), while the best available terminal M is0.870. Selecting the lowest realized NGC still gives terminal M about1.102. The controller subsequently succeeds at action128 after replanning. This is a local decision delay, not an unsuccessful full episode.

**The remaining universally failed case is not fixed by reranking a known successful inspected candidate.** Pair25 has no native-hit candidate in any of its24 inspected pools and no successful raw prior sequence there. Mean own-pool selected regrets are0.394/0.230/0.247 for P0/P1/P2; realized-NGC counterfactual regrets are0.390/0.306/0.282. This points to limited useful availability in the inspected pools, alongside possible longer-term progress issues. It does not prove all sampled plans fail, that25-step success is impossible, or that a value function/hierarchy would solve the case. No horizon or architecture change follows automatically.

Across the64 dependent visited queries, only three shortlists contain native hits; one such query does not select a hit. The corrected raw prior has one native-hit query, at a context where the selected plan also hits. Thus the diagnostics do not establish a strong prior-only closed-loop policy. Terminal25-step regret and first-hit native success must remain separate: pair24/P2 succeeds during its selected sequence even though that sequence's full25-step terminal M would be3.665. The real episode stops at first hit with M0.918.

## Audit, interruption and corrected diagnostic evidence

The explicit user pause interrupted pair24/P1 during its second search. Completed P0 and the first P1 query were preserved. On resume, replay of the25 saved executed actions matched every saved state, terminal image, initial information hash and prior encoding exactly; the solver RNG and goal cache were restored. The unfinished query was recomputed, with its earlier CPU still charged. The final independent recurrence audit verifies the resumed sequence from seed42, not merely its saved restart state. [Pause](PAUSE.md) · [resume](RESUME.md).

The first final audit detected an evaluator aliasing defect: P1's original prior tensor shared storage with the CEM mean, which the source solver overwrote after search. Pre-search initialization and deployed actions were correct, but22 extra "prior mean" diagnostic replays used the fitted mean. An additive correction reconstructs and checks all contexts, recomputes the original prior, and reruns only those22 evaluator scores/replays. No controller was rerun or changed. All faulty records and the failed audit remain preserved. [Correction details](DIAGNOSTIC_CORRECTION.md). Use run15's corrected analysis, not run11's superseded prior-only analysis.

The final independent audit passes all64 CEM recurrences and RNG states, initial distributions, action transforms, retained-best choices, matched initial contexts, execution prefixes and30,433 source-native state checks. Independently evaluated head error is0; largest independent initialization difference is1.56e−7. Corrected prior diagnostics are separately verified. This is an internal independent-calculation/source-conformance audit, not external replication. [Verification](../../results/LGP2/14-corrected-independent-verification/verification.json).

## Computation and preservation

Total scientific CPU is **1,218.429386 /1,800 seconds** across16 accounted runs, including failed checks, interruption, restoration, corrections, analysis and plotting. One worker and one numerical thread were used; every recorded free-space measurement exceeds5 GiB. No GPU, paid service, world-model retraining, new prior fitting or full-dataset download occurred. Only74,392,822 bytes of official model artifacts were downloaded, plus bounded source observations.

The64 completed searches score576,064 deployed model sequences plus64 original evaluator-only scores. P0's24 prior-head inferences are diagnostic-only; P1/P2's40 guide initialization. The alias correction adds22 evaluator scores and550 forward replay actions. Original diagnostics replay1,088 candidate trajectories (27,200 forward actions). Restoring the paused trajectory and correcting contexts adds reconstruction work; all CPU is measured. The old-context regression audit scores9,001 model sequences. The interrupted unfinished search has no saved exact query count, so we disclose its upper bound of9,001 additional sequence evaluations rather than pretending it was free or fully recorded.

Prior inference with frozen visual feature encoding takes0.054–0.199 CPU seconds per completed controller episode in these records, versus30.128–154.010 seconds for search. These local CPU timings include source implementation differences and are not GPU throughput claims. Early success shortens full-episode compute; per-solve model budgets are matched. Episode timing caveats for resumed P1 and evaluator work are explicit in [RESULTS](RESULTS.md).

[Resource ledger](../../results/LGP2/runs.jsonl) · [preservation audit](../../results/LGP2/FINAL_INTEGRITY.json) · [corrected machine-readable results](../../results/LGP2/15-corrected-matched-analysis/summary.json) · [per-query evidence](../../results/LGP2/15-corrected-matched-analysis/queries.json).

![Actual native goal margins for all nine controllers](../../results/LGP2/16-actual-trajectory-figure/native-trajectories.png)

## Claim status and stage6 boundary

| Claim | Status |
|---|---|
| Gaussian-product initialization formula and arithmetic | Established; attributed source specialization, independently checked |
| Frozen checkpoint/prior compatibility and action conventions | Verified implementation facts with documented preprocessing/training provenance limits |
| P1/P2 each recover one actual native success | Verified finite-sample outcome; descriptive evidence, not general superiority |
| Guidance consistently improves availability or fusion beats mean-only | Not supported; mixed results |
| Prior standard deviation certifies physical uncertainty | Untested and not implied by its action-distribution training |
| Prediction and native-cost/readout mismatch both occur | Direct finite-query evidence; no universal decomposition guarantee |
| Representation ambiguity causes the residual failure | Unestablished |
| A longer horizon/value learner/hierarchy is necessary or sufficient | Unresolved; not tested or authorized here |
| A novel method or theorem has been introduced | No |

Stage6 is a plausible future reference because long-term progress remains unresolved, but the current evidence cannot separate horizon limits from sampled coverage, prior goal-convention mismatch and readout errors. The immediate next evidence requirement is a matched, training-disjoint validation of the retained proposal-guided baselines, with prospective cases and the same native criterion. Assess access and compute before a new authorization; do not silently substitute training-overlap cases or begin value training from leftover CPU.

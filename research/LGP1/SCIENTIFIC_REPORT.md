# LGP1 — decision-focused fitting and search-integrated planning

**Stages 2–4 are complete. Neither fitted head demonstrated a reliable improvement over full NGC-best.** All five controllers completed both prospectively selected PushT offset-100 episodes, with 200 actions each and no native successes. Search integration caused severe deterioration for squared-error fitting on both cases and SPO+ fitting on one case. Preserve this negative result, the mixed improvements below and all historical evidence. No novel algorithm or theorem is claimed.

## Actual controller outcomes

The native goal margin is M = max(p/20, a/(π/9)), where p is the joint Euclidean position error of the pusher and block, and a is the wrapped T-block orientation error. Success requires M < 1 at some executed step. This definition exactly matches the pinned native simulator; it introduces no favorable threshold or penalty.

| Controller | Pair 21 terminal M | Pair 21 minimum M | Pair 22 terminal M | Pair 22 minimum M | Native successes |
|---|---:|---:|---:|---:|---:|
| Full NGC-best | 5.778 | 5.703 | 4.135 | 1.472 | 0/2 |
| Squared-error, shortlist reranking | 9.691 | 5.544 | 5.643 | 3.454 | 0/2 |
| SPO+, shortlist reranking | 5.564 | 5.406 | 8.783 | 5.402 | 0/2 |
| Squared-error, search integration | 321.941 | 8.483 | 333.909 | 6.727 | 0/2 |
| SPO+, search integration | 280.625 | 3.004 | 7.483 | 6.034 | 0/2 |

Every episode used all 200 actions; first-hit time is absent, not an imputed value of 200. These are actual executions with replanning at each controller's own visited states. They are not post-hoc successful candidate replays. [Complete outcome/ranking tables](RESULTS.md) and the [machine-readable summary](../../results/LGP1/08-final-matched-analysis/summary.json) include physical position/orientation errors, pusher path length, individual CPU times, query errors, elite quality and all paired contrasts.

![Actual native goal margins; logarithmic vertical scale](../../results/LGP1/10-actual-trajectory-figure/native-trajectories.png)

The early minimum of 3.004 for SPO-search on pair 21 did not persist: later decisions moved the system far from the goal. Reporting only its initial improvement would conceal this failure. Pusher path lengths of 8,275 and 8,227 for SE-search, compared with NGC's 2,568 and 2,127, describe much larger travel; no optimal-path ratio or invented effort penalty is inferred. Exact values are in the episode records.

## What was implemented and frozen

The [contract](EXPERIMENTAL_CONTRACT.md) was committed at `e58fd4f`; the fitted heads and deployed sources were frozen and pushed at `00a0becff9ba0a070d0fe8939d2c173ef7517e6e`, before evaluation outcomes. Pair 21 is source episode 5064/start 16 and pair 22 is episode 5121/start 54, the next source-order entries, with planner seed 42. Neither case was replaced or omitted.

Both heads use the same unchanged 28 deployable features, linear capacity, 143 distinct historical replay pools, 2,288 terminal native-margin labels and 21 source-episode groups. All previously inspected episodes are development evidence. Three episode-grouped folds refit normalization within each training fold; each episode has equal weight. Both losses select λ = 1 from the same prespecified grid {0.01, 0.1, 1}. Final fitting uses all development groups. The fitted coefficients and every grid/fold outcome are retained.

The established finite-set SPO+ loss is

\[
L_+(s,c)=\max_j(c_j-2s_j)+2s_{i^*}-c_{i^*},\qquad i^*=\arg\min_i c_i.
\]

Here c contains realized terminal native margins in one fixed pool; s contains predicted scores. We solve its regularized convex epigraph problem, not a new loss. The finite-pool selected-regret upper bound does not establish statistical consistency for these features or long-horizon control performance. The exact specialization, proof and checks are in [METHOD_AND_VERIFICATION](METHOD_AND_VERIFICATION.md), with [primary-source attribution](../../literature/LGP1_TARGETED_VERIFICATION.md). The author's Julia solver was inspected rather than executed (Julia is unavailable locally); an independently implemented simplex oracle, subgradient check and small primal–dual problem verify the specialization numerically.

Held-fold development selection regret is 0.492 for SE and 0.744 for SPO+, versus 0.471 for the untrained NGC score on those historical groups. SPO+ has slightly lower native-margin RMSE, 2.939 versus 2.999, while its decision regret is worse. These are development/tuning statistics, not fresh tests. This unfavorable evidence did not gate the planned controller evaluation.

Search integration evaluates the identical fitted score throughout all 30 CEM iterations, with fixed training normalization and best retention across all 9,000 samples plus the final mean. Reranking uses the same score only on the existing 16-plan NGC shortlist. No candidate-dependent z-scoring, physical-state input or outcome-dependent selection is used. The full NGC score remains a feature of the integrated head. We test a lightweight adaptation motivated by TRM; we do not reproduce TRM's neural architecture, task-pair training data or standardized hybrid objective.

All arms retain the frozen official LeWM, reconstructed full 5,000-node NGC graph, effective/clipped action transformation, source history convention, horizon of 25 actions, 25-action execution block and CEM 300×30/top-30 budget. Initial searches are shared only when inputs, objective and RNG state are identical. Later searches are independent controller executions. The chosen index is written before future physical replays; evaluator outcomes never enter deployment or refitting.

## Loss effect versus search effect

**Training loss:** At reranking, SPO+ improves terminal margin relative to SE on pair 21, but worsens it on pair 22. Under search integration it is less damaging than SE on both cases, but still worse than NGC on both and achieves no success. There is no consistent efficacy gain to retain from replacing SE with SPO+ in this tested linear model.

**Search integration:** For the identical SE head, integration increases terminal margin by 312.250 and 328.267 relative to reranking. For the identical SPO+ head, it increases margin by 275.061 on pair 21 and decreases it by 1.300 on pair 22. Thus the change is not uniformly harmful in every comparison, but neither integrated controller is competitive with NGC here. These contrasts concern two source episodes and one seed; no population effect, significance claim or universal rejection of decision-focused learning follows.

## Residual failure attribution

### Search selected its objective correctly, but that objective was unreliable

All 80 searches retained a minimum-scoring sampled plan or final mean. The zero residual is relative to the scored candidates, not a certificate of global CEM optimality. Independent calculations also verify the actual deployed reranking argmin. The earlier discarded-best-plan issue is not the cause of these outcomes.

The large excursions are native simulator outcomes under bounded relative commands. Its workspace-position clamp is commented out; imposing one now would change the benchmark. See the [source interpretation](../../literature/LGP1_TARGETED_VERIFICATION.md). Verified action consistency and exact simulator replay prefixes rule out the specific transformation/execution errors audited here, not every possible implementation defect.

### Optimizing the head exposes extrapolation and large physical-score errors

On the final pair-21 solve, SE-search predicts M = 2.647 for a plan whose realized terminal M is 321.941. SPO-search predicts 0.475 and realizes 280.625. On pair 22, SE-search predicts 2.535 and realizes 333.909. These are errors in a physical-margin prediction, not realized latent regret or a calibrated confidence interval.

Selected feature vectors exceed at least one development-coordinate range on 8/8 SE-search queries for both cases, 8/8 SPO-search queries on pair 21 and 6/8 on pair 22. The largest selected standardized coordinate is 52.41 for SE-search and 47.88 for SPO-search. Corresponding reranking counts are only 1/8, 1/8 for SE and 2/8, 0/8 for SPO. Range exceedance is a descriptive support diagnostic, not a probability or uncertainty certificate. Mean absolute selected native-score errors are 163.69/181.88 for SE-search, 105.15/1.99 for SPO-search, compared with 1.73/1.38 and 1.65/2.08 for their reranking uses.

This combination supports score exploitation and query-distribution shift as failure descriptions. It does not uniquely allocate error between the linear head, latent transition predictor and available observation history. The inherited raw-clipping-rate feature can also distinguish two raw plans with identical effective actions; its lack of physical-action invariance is documented, not silently fixed after outcomes. No encoder insufficiency theorem follows.

### Candidate ranking and candidate availability are separate limitations

Every score is evaluated on each exact saved pool. Across the 37 distinct pair-21 pools, mean physical selection regrets are NGC 0.876, SE 16.975 and SPO+ 16.740. Across the 38 pair-22 pools they are 0.756, 9.744 and 10.062. These descriptive averages include states generated by all five controllers, including the large excursions; they are not independent replications or causal estimates of policy value.

Restricting to NGC-generated pools avoids allowing the extreme integrated trajectories to dominate this comparison:

| Source pair | Distinct NGC-generated pools | NGC regret | SE regret | SPO+ regret |
|---|---:|---:|---:|---:|
| 21 | 21 | 0.316 | 0.945 | 0.466 |
| 22 | 22 | 0.732 | 0.924 | 1.357 |

Both learned scores still have worse mean selected regret than NGC on each source case. Some other diagnostics improve: on pair 21, SPO+ has higher sign accuracy and Spearman correlation on these NGC pools, and both learned heads improve the best member within their top three. This does not improve the actual selected candidate's average regret. Ranking, elite quality, prediction error and deployed outcomes must remain separate.

**None of the 75 distinct 16-plan shortlists contains a native-success trajectory within its 25-action replay.** This is evidence about the available shortlists at visited states, not all 9,001 model-scored plans, all physically possible plans or success after a different sequence of replans. A terminal-margin oracle on these shortlists is not an oracle long-horizon controller.

At the identical initial pair-21 state, SPO-guided search finds a better best available terminal margin (4.393) than NGC search (8.497), but this promising initial proposal does not translate into reliable closed-loop control. At pair 22, all generators retain a candidate with terminal margin 5.535; SE-search instead selects one with margin 37.195. The first observation shows that guiding search can change useful availability; the second directly shows a selection error despite an available better plan. Neither permits a single-cause explanation for the entire task.

Latent prediction errors remain measured separately in every query. They are not converted into physical regret without additional assumptions. Representation ambiguity, an unavoidable horizon limitation, and a need to retrain the world model remain unestablished by this experiment.

## Independent verification and computational cost

All ten scientific runs completed successfully and used **1,370.488316 / 1,800 CPU seconds**, with one scientific worker and one numerical thread. No world-model retraining, GPU or paid service was used. Minimum recorded free disk space was 10,710,204,416 bytes, above the 5-GiB reserve. The entire remaining budget is left unused; it does not trigger more episodes.

Each solve scores 9,001 model sequences. Integrated heads additionally score all 9,001; reranking heads score 16 for deployment. NGC feature extraction and counterfactual head scores retained for diagnosis are accounted separately from required deployment work. There are 720,080 logical controller-search sequence scores and 684,076 actually new scores after four verified initial-search reuses. These counts exclude the separately recorded correctness audits and evaluator encodings; all of their CPU is included in the ledger. The model, simulator replays, compression and bookkeeping are included in recorded run/episode CPU, so these timings are not pure real-time deployment benchmarks. Detailed per-episode logical/new searches and feature/head CPU are retained.

[Independent verification](../../results/LGP1/09-independent-final-verification/verification.json) checks all 80 solves, 35,290 source-native state decisions, effective-action arithmetic, best retention, selected indices and exact contact-replay execution prefixes. Independent component-wise head calculations differ from deployment by at most 5.33e−15. Frozen sources and coefficients match. This is an independently implemented arithmetic/source-conformance audit within this project, not an external replication.

[Final integrity](../../results/LGP1/FINAL_INTEGRITY.json) verifies 10,360 prior tracked blobs unchanged from accepted `1c8188cf7d242426937064d1b3ff6ce3832cb336`, apart from explicitly mutable current indices, plus all 242 per-run source-snapshot hashes. The official checkpoint and graph hashes remain unchanged. Neither source episode entered this fitting or graph construction; checkpoint-training overlap is not certified absent. Two source episodes and a single seed support a bounded preliminary conclusion only.

## Final decision and conditional roadmap

**Retain full NGC-best and the verified five-arm evaluation infrastructure; do not promote either current learned head as an improvement.** Keep the completed SPO+ and search-integration implementations as attributed, falsifiable components with negative and mixed evidence. This completes the authorized stages 2–4 continuously, without treating the unfavorable fitting outcome as a stop.

The next specific option worth scientific review is **stage 5: proposal guidance while retaining the established NGC objective**. It directly addresses limited observed candidate availability without first replacing NGC with an unreliable fitted objective. PRISM's released prior is structurally plausible for the frozen LeWM, but exact weight/normalizer/preprocessing identity, source-episode overlap and solver-API adaptation remain to be checked. Its published PushT results motivate comparing mean-only initialization with uncertainty-weighted fusion; weighting is not assumed superior. Those published offset-25 results do not establish performance at our offset 100. [Pinned conditional compatibility assessment](CONDITIONAL_REFERENCES.md).

This is a conditional recommendation, not demonstrated efficacy or permission to execute the next phase. No PRISM prior, DemoProp retrieval, value learner or hierarchy was loaded, trained or deployed. DemoProp's proprioceptive retrieval contract needs a separate matched-information assessment. Stage 6 remains deferred: absent a controlled proposal comparison, these failures do not establish that a value model or hierarchy is necessary. Preserve the single research program and return the completed stage-4 evidence for scientific review.

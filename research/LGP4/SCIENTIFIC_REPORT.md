# LGP4 — fixed-budget proposal portfolio

**Complete for scientific review. The fixed portfolio provides a small, context-specific efficiency/coverage benefit, but no native-success improvement across the two prospective cases. Adaptive allocation remains a separate, scientifically motivated question. Its physical allocation signal is not yet validated.**

Accepted LGP3: `b4a2aca2639c86f5be900d9bc11ed65ba6fc603d`. Prospective deployment freeze: `49b441abe1817107acdf14bc967aae9cedade254`. User interpretation amendment and fixed depth diagnostic freeze: `f8922f9b4131b89d85f80bc998c05584f18d666b`. Date:2026-12-02, user timezone. No learned score, ratio tuning, retraining, adaptive controller or stage6 implementation.

## Actual matched controller outcomes

| Controller | Pair96: terminal / minimum M | Pair97 first hit | Pair97 actual terminal M | Pair97 pusher path | Success |
|---|---:|---:|---:|---:|---:|
| U: full unguided | 9.335 / 4.991 | 25 | 0.927 | 381.6 | 1/2 |
| G: full PRISM mean-guided | 8.274 / 6.615 | 25 | 0.876 | 382.4 | 1/2 |
| UU: split two unguided starts | 8.831 / 4.788 | 24 | 0.727 | 331.1 | 1/2 |
| UG: split unguided/guided | 8.120 / 5.116 | 23 | 0.884 | 314.7 | 1/2 |

All pair96 episodes exhaust200 actions. Native success is unchanged, strict M<1. M is the maximum of normalized joint pusher/block position error and wrapped angular error. [Full results](RESULTS.md) include position, angle, path length, candidate margins, regret and CPU. Path length is not optimal-path efficiency. Terminal values at actual stopping times must not be confused with the25-step candidate replays: UG/pair97 stops at23 with M=.884; its full25-step replay ends at M=.758.

UG reaches pair97 one action earlier than UU and two earlier than either full search. Some efficiency benefit is already present in UU. UG's additional one-action improvement and richer inspected pool support a narrow proposal-diversity observation, not a population-level superiority claim. Pair96 terminal M is lowest for UG, whereas its minimum M and path are worse than UU. No arm dominates all physical metrics.

## Exact budget and information contract

All controllers use9001 deployment sequence scores/query. U/G:30×300 samples+one final mean. UU/UG:15×300+14×300+299 samples+two final means=9001. Both split starts retain population300/top30 except the last299-sample batch; each maintains its own mean, standard deviation, RNG and elites. Seeds42/43 are fixed. Mean/std are reset per replan as in the historical baseline; generator states persist. Scores use the identical frozen NGC objective and context, without per-start rescaling. The global best scored sample or final mean is retained; no physical outcome selects actions.

36 closed-loop queries,324,036 deployment scores,36 separate evaluator-only prior scores,897 actual actions. Development regression adds36,004 sequence scores (four9001-score searches), making360,076 scored sequences across the phase; all additional computation is charged in the CPU ledger. Each query inspects16 unique shortlisted candidates plus the raw prior mean:612 physical replays/15,300 diagnostic forward actions. The fixed depth supplement adds24 replays/600 forward actions and24 actual outcome encodings plus4 goal encodings, with no new CEM search or predicted-model sequence scores. Guided arms use18 deployed prior calls; U/UU's18 calls are evaluator-only. All36 calls and their image/head overhead are charged. Source prior fitting and pretrained world-model supervision are additional historical supervision, not training performed in this phase.

[Contract](EXPERIMENTAL_CONTRACT.md), [source verification](SOURCE_VERIFICATION.json), [deployment hashes](DEPLOYMENT_FREEZE.json), and [amendment](../../governance/LGP4_ALLOCATION_AMENDMENT.md) define the complete scope. Controllers froze before local outcomes. The supplement froze during pair96 execution, before its diagnostic replays, with fixed contexts96/97 and development94/95; it is not a second fresh evaluation cohort.

## Availability, depth and ranking

At the common initial pair97 context, U/G/UU/UG have5/4/5/7 native-hit candidates among16 inspected plans. UG's best terminal M is.632 versus.679 for UU; its initial retained candidate comes from the guided start. Both UG starts contribute inspected hits (2 unguided,5 guided). This isolates a local diversity benefit relative to two unguided starts, although shortlist construction samples only part of the searched bank.

At pair96, none of the32 visited shortlists or their raw prior diagnostics contains a native hit. Initial best terminal M is7.023/6.656/6.879/7.072: the mixed portfolio does not preserve full G's best inspected terminal quality. UG improves initial best trajectory M to6.240 but does not approach success. These finite-pool results do not prove global unreachability, insufficient horizon, representation insufficiency or a specific contact-model defect.

The fixed depth supplement replays candidates selected by predicted NGC after15 and30 iterations of the same full seed42 search. It includes the fitted mean at each depth; the15-iteration mean is already recorded/scored as iteration16 candidate0. These are individual candidate diagnostics, not additional executed controllers.

| Context | U: terminal M at15 →30 | G: terminal M at15 →30 | Interpretation |
|---|---:|---:|---|
| Development94 | 2.146 →2.458 | 1.639 →0.427 | Guided depth supplies a successful candidate; unguided depth worsens the selected physical outcome |
| Development95 | 0.712 →0.812 | 0.747 →1.147 | Deeper guided search replaces a successful retained candidate with a failing one |
| Prospective96 | 7.489 →7.023 | 6.916 →6.916 | Unguided depth helps margin; guided retained candidate already attained by15 |
| Prospective97 | 0.869 →0.927 | 1.530 →0.876 | Guided depth helps at seed42; full unguided search slightly worsens selected margin |

Predicted best scores never increase over these prefixes. Hence better model optimization is not monotone physical improvement. Pair97's guided seed43 half-search succeeds (terminal M=.758), whereas guided seed42 half-search fails (M=1.530): proposal competence also depends on stochastic search realization. These results support a real depth/diversity tradeoff but do not isolate a universal causal effect from two evaluation episodes.

There is also residual readout misalignment. On pair97, replacing predictions with actual encoded outcomes and selecting minimum realized NGC would choose a non-hit from the U, G and UU pools (terminal M1.286,1.067,1.417), even though their deployed selected candidates hit. UG's realized-NGC choice still hits. Therefore perfect latent prediction alone does not guarantee a better native decision. This is a finite-pool evaluator counterfactual, not an executed oracle policy. No representation ambiguity is established.

All4 pools with available hits in LGP4 selected a hit. The32 pair96 pools have none. Binary failures in these inspected pools are thus not attributable to discarding an available successful shortlisted plan. Nonzero continuous-margin regret and prediction/readout errors still occur. Later pools are policy-dependent; their averages are descriptive and cannot be pooled as matched-state causal evidence.

## Adaptive allocation assessment

The user's amendment is adopted: fixed50/50 success is not a prerequisite for studying adaptive allocation. Reproduced development evidence and the new depth diagnostics show complementary strengths and different returns to additional search. Closing the broader question on the uniform split alone would be unjustified.

There are deployable candidate signals: early best-score gap, recent predicted improvement, covariance contraction, and agreement with the frozen prior. Only stored score progress and prior-command agreement were inspected here; no signal was fitted or validated as an allocator. Specific counterexamples challenge simplistic rules:

- Pair94 at15 iterations favors U by predicted score4.423 versus4.456, and by preceding-five-iteration improvement1.837 versus1.645. Yet continued G, not U, yields the successful candidate.
- Pair97 at15 iterations favors G/seed42 by predicted score3.784 versus U's4.731, although G's selected candidate fails and U's hits. G/seed43 scores slightly worse3.827 yet succeeds.
- On pair95, deeper G becomes closer to the raw prior in executed-command RMS (.178→.169) while changing from hit to non-hit. Prior agreement is not a physical guarantee.

These are observed counterexamples to deterministic proxy interpretations, not a proof that useful contextual signals cannot exist. **A focused, bounded signal-validation investigation remains justified as the next research step; an adaptive controller's effectiveness is not established.** Its question should be whether deployable history/search statistics predict the physical marginal value of additional computation, with protected exploration and best retention. Any actual allocator must be compared with these four unchanged references under the same9001-score budget, counting probe/mean/prior work, and tested on prospectively separated contexts. Do not tune an allocation threshold on this evidence and then call these cases validation. [Contribution decision](CONTRIBUTION_DECISION.md) states the proposed question and falsification conditions; implementation is not launched here.

## Prior art and status

[Targeted verification](../../literature/LGP4_TARGETED_VERIFICATION.md) inspects TD-MPC2 §3.2 and pinned official `_plan`, POPLIN §4.1–4.2, classical multistart, mixture CE, adaptive CE and non-stochastic best-arm identification. LGP4 is neither a TD-MPC2/POPLIN reproduction nor a novel proposal-combination algorithm. Finite-union retention is standard. Existing adaptive-allocation theorems address their specified observed loss, not native physical utility of a misspecified latent score. No theorem-level original contribution is claimed.

| Finding | Status |
|---|---|
| Exact budget, source recurrence, actions/history/native execution | Independently checked implementation facts |
|1/2 success each; modest pair97 portfolio efficiency/availability benefit | Verified descriptive case evidence; limited generalization |
| Context/depth-dependent physical effects despite improving predicted scores | Reproduced candidate diagnostics, with development/evaluation distinction |
| Adaptive allocation can improve physical control | Unresolved hypothesis |
| A validated deployable physical allocation signal | Not established |
| Representation or long-horizon bottleneck | Untested by this contract |

## Validation, resources and preservation

Development regression reproduces full U/G samples, scores, final means, shortlist selections and RNG states bitwise. Split first4500 samples/scores exactly match the corresponding full U prefix. Independent audit reconstructs all36 searches, original prior-head outputs, both split means, effective actions and executed prefixes;16,817 native states checked. Extra depth verification checks24 selected candidates and624 native states. All tests pass. This is an independent calculation/source audit, not external replication.

Ten successful scientific runs use **755.376895 /1800 CPU seconds**, one worker/thread. No further scientific work follows from unused budget. Source episodes17551/17793 are recipe-disjoint from prior gradient fitting but overlap published validation/checkpoint selection and full-data normalization; exact released-artifact/world-model exposure is uncertified. Do not call them certified training holdouts.

A volume-level free-space drop crossed the5-GiB reserve during the final query of pair96. That cell completed before an exact-process suspension attempt found no remaining worker. Further work stopped, evidence was committed at `1b46e21dae4924d436a1a8aedb1e494c414beb81`, and the user freed space. Pair97 and diagnostics resumed with a process-group storage supervisor. **The reserve was not continuously maintained during that incident**; the ledger and [pause](../../results/LGP4/STORAGE_PAUSE.json)/[resumption](../../results/LGP4/STORAGE_RESUMPTION.json) records preserve it. No scientific setting or historical result changed. Administrative audit verifies13,237 unchanged prior tracked blobs and388 source snapshot hashes. Final preservation hashes are in [FINAL_INTEGRITY.json](../../results/LGP4/FINAL_INTEGRITY.json).

![Actual native trajectories](../../results/LGP4/10-actual-trajectory-figure/native-trajectories.png)

Stop for scientific review. Retain U/G as principal baselines and UU/UG as measured fixed-budget references. No ratio sweep, learned scorer, adaptive controller or stage6 has been launched.

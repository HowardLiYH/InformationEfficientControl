# LGP4 prospective experimental contract

Frozen before new evaluation outcomes. Accepted base: b4a2aca2639c86f5be900d9bc11ed65ba6fc603d. Date: 2026-12-02 (user timezone).

## Question and fixed controllers

Does splitting a fixed NGC search budget between independent unguided and PRISM mean-initialized searches preserve useful proposal diversity? This is an attributed multistart reference, not a novel algorithm or TD-MPC2/POPLIN reproduction.

| Arm | Initialization | Search schedule | Deployment sequence scores |
|---|---|---|---:|
| U | zero mean, unit standard deviation | 30 iterations ×300 samples, top30; final mean | 9001 |
| G | released PRISM mean, unit standard deviation | same as U | 9001 |
| UU | two independent zero means/unit standard deviations | first15×300; second14×300+299; top30 each; both final means | 4501+4500=9001 |
| UG | first zero mean; second PRISM mean; both unit standard deviation | same as UU | 4501+4500=9001 |

First RNG seed42, second43, persisted independently across replans. Both starts reset their distributions at each query, matching the full baseline's no-warm-start convention. A one-score asymmetry is unavoidable at odd total9001; it is assigned prospectively to the first start. No ratio tuning. No elite/distribution sharing or cross-start feedback. The second search gets the same seed43 in UU and UG. Full U/G call the historical solver and retention unchanged. Shorter search depth is the cost of an additional start, and is part of the restart comparison.

Retain the minimum predicted NGC score among every scored sample and all final means; no per-start standardization. All starts see identical current/goal images and executed action history. Final means win exact ties before sample order. Effective duplicate sequences may share a shortlist entry; require stored winning score agreement within historical floating-point tolerance. Same action scaling, clipping/renormalization, frozen LeWM, graph, horizon25 actions, up to8 replans/200 native actions, same native success criterion. No simulator state/outcome or future source actions enter selection.

## Prospective cases and resources

Select the next two unused eligible published offset100/pair-seed0 IDs96 and97, planner seed42, with second restart43. Source episodes17551/start0 and17793/start55. SPLIT.json is authoritative and source hashes are checked. Both must be excluded from the existing graph. No replacements, outcome selection, additional seed, published outcome inspection, or adaptive stopping by performance.

LGP3 worst observed episode CPU149.99 seconds: eight episodes conservatively require1200 seconds; reserve600 for selective input access, regression, independent verification, analysis and overhead. Three four-arm cells would approach1800 before verification and are not planned. One worker/thread, separate1800-second scientific ledger, hard per-run CPU limits, 5-GiB reserve. All model/simulator/numerical imports and failed runs are charged. CPU includes evaluator replay, prior inference and serialization; deployment scores are separately counted. Administrative text/source/hash/git operations do not run scientific computation.

These source episodes are outside published prior-gradient-fitting [0,16817), but within validation [16817,18685); validation affects checkpoint choice. Artifact lacks exact membership manifest. Full-data action normalization and unverified world-model training exposure remain. This is prospective controller evaluation on unused cases, **not certified independent training holdouts**. LGP2/LGP3 are development evidence only.

## Evaluation and safeguards

Execute all four complete closed-loop controllers per case continuously. Preserve native success, first-hit action, terminal/minimum native margin M, position/angle error, pusher path length, actions/observations, search records and CPU. M=max(joint pusher/block Euclidean error/20, wrapped angular error/(pi/9)); success is strict M<1. No added penalties or altered thresholds. Path length is descriptive, not distance-to-optimal efficiency.

Evaluate16 unique effective shortlisted plans after the deployment index is written: eight best unique sampled candidates, final mean(s), then earliest distinct samples to fill16. Split searches share one16-plan evaluator budget; coverage is of this inspected pool, not every one of8999 sampled plans. The two final means can leave one fewer early exploratory sample in split shortlists. Extra raw prior mean gets one model score and one25-step replay for every arm, always evaluator-only after selection. Thus9001 deployment+1 evaluator score/query,17 replays425 forward steps; prior is called once/query for all arms, deployed only G/UG. This additional offline supervision is diagnostic and never fitted. Retain immutable original prior tensors.

Measure candidate native-hit availability, best terminal/minimum M, selected physical terminal-margin regret relative to the16 inspected plans, latent prediction error, predicted/realized NGC ranking, and winning start. Initial contexts are matched; later contexts depend on each executed policy. Queries/candidates are dependent, not experimental replications. Report paired case outcomes with no population significance claim.

U versus UU estimates restart/depth tradeoff; UU versus UG isolates replacing the second initialization under otherwise identical split budgets; U/G versus UG assesses the complete fixed portfolio against principal baselines. Best-of-U/G based on physical outcomes is evaluator-only and never a controller.

## Verification and stopping

Before evaluation, compare full U/G against pinned development traces and first15 split iterations against the corresponding source recurrence. Check RNG separation, 9001 accounting, both means and global predicted-score retention. Independently reconstruct all stored CEM samples/recurrences, original-head outputs, native flags, action normalization and actual execution prefixes after evaluation. Correctness failures are preserved and resolved before dependent execution.

A portfolio improvement must concern actual control, interpreted alongside availability/regret and the UU control. Two cases cannot establish general superiority. If no meaningful advantage survives, conclude this fixed-allocation formulation; no ratio sweep or adaptive allocation implementation. If advantage appears, assess scientific justification for adaptive allocation, but do not implement it. Stage6 needs specific horizon evidence and remains unauthorized. Commit/push private main, then return for review.

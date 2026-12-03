# LGP5 — physical value of planning computation

LGP5 is complete for scientific review. The protected-exploration allocator did **not** demonstrate an improvement over the established references. The investigation nevertheless expands the evidence beyond pairs94–97: twelve new source episodes, 48 search streams, two dependent seed assignments per episode, exact counterfactual allocations, grouped fitting/calibration, and five actual controller executions on the prospectively fixed pair98. No evaluation-driven tuning, additional cases, new candidate scoring head or Stage6 work occurred.

The central limitation is demonstrated within this finite experiment: improving predicted NGC cost does not ensure physical improvement. The tested deployable signals did not reliably predict the marginal physical benefit of further computation. This is a negative result for this small fitted allocator, not a rejection of adaptive allocation as a research question.

## Contract, information and evidence units

The [prospective contract](EXPERIMENTAL_CONTRACT.md), [source split](SPLIT.json), initial freeze and [allocator freeze](ALLOCATOR_FREEZE.json) precede evaluation outcomes. Development uses six source episodes (pairs26–31); threshold calibration uses two (32–33); evaluation uses four (34,35,98,99). Each episode has streams U142/U143/G142/G143 and two paired seed assignments. These are twelve source episodes and repeated measurements, not 24 independent replications. All source episodes are excluded from the verified graph. Pairs26–35 overlap the published PRISM fitting range; pairs98/99 overlap validation/checkpoint selection. None is an independently certified checkpoint-training holdout.

The frozen LeWM, PRISM mean prior, effective-action map, CEM recurrence, NGC graph/objective, executed-history protocol and original offset100/200-action PushT task remain unchanged. U and G use full unguided or guided search; UU and UG use two independent half-budget distributions. A protects five iterations of each proposal, then allocates 25/5, 5/25 or 15/15 iterations. All deployable methods score exactly **9,001 sequences per query**, including final means. Scoring batches, prior inference and overhead differ and are reported separately.

Only probe statistics enter allocation. NGC alone selects the retained plan. Simulator states/outcomes supply offline allocation labels and evaluator diagnostics; they never select deployed actions. Supervision for the small allocator is additional to the much larger historical world-model/prior training, and is accounted separately.

Native margin is the maximum of the source position-state norm divided by20 and wrapped angular error divided byπ/9. The original strict margin<1 success test is unchanged. Terminal margin, minimum margin and first hit are distinct. Initial-context replay uses a fixed25-action sequence; actual controller episodes stop at native success or200 actions. Restricted physical availability/selection regret refer to 16 inspected plans per output, not all searched plans.

## Fitting and prospective outcomes

The five predeclared features summarize predicted best-cost difference, early predicted progress, log-standard-deviation difference, effective-action elite diversity and agreement with the frozen prior mean. Ridge regularization is selected by leave-one-source-episode-out validation; two separate episodes select an abstention threshold. This is empirical validation, not uncertainty calibration or a coverage guarantee. The [fit report](FIT_REPORT.md) records all choices.

The fitted model selects λ=100 with a nearly constant preference for additional unguided search. It chooses AU on all eight evaluation seed cells, exactly matching the development-selected static allocation. Every evaluation directional target favors AG, although several differences are very small: preference sign accuracy is0/8, target RMSE0.4090, and mean directional target0.1099. Development's mean target was−0.2864. These observations show a split-dependent preference failure; they do not identify a population distribution shift or establish that each mistake is consequential.

| Method | Evaluation mean terminal margin | Query hits / 8 dependent cells | Mean inspected selection regret |
|---|---:|---:|---:|
| U | 5.157029 | 2/8 | 0.101775 |
| G | 5.017421 | 2/8 | 0.060718 |
| UU | 5.228761 | 2/8 | 0.305397 |
| UG | 5.158566 | 2/8 | 0.199033 |
| Adaptive A | 5.164672 | 2/8 | 0.257531 |

These are four episode clusters, with equal numbers of seeds. All hits occur at pair98. Full-budget G has the lowest descriptive mean among these five methods, but there is no population superiority claim. [Complete individual outcomes](RESULTS.md) preserve every prospective cell and the additional cached current-best, progress and static allocation references.

The current-best heuristic has mean5.060299 and the progress heuristic5.159133. They are cached evaluator comparisons using deployable features, not additional actual closed-loop controllers. None validates the learned contextual mechanism. A correlation of0.537 for prior-distance difference is only an exploratory association over four episode clusters; it does not license post-hoc feature selection or a new fit. Current physical proposal quality and marginal allocation preference are different targets (evaluation correlation−0.0345 here).

## Search depth, initialization and counterfactual headroom

Across 240 adjacent saved depth transitions, **90 improve predicted NGC cost while worsening physical margin**:40/120 development,15/40 calibration and35/80 evaluation. These are dependent transitions within48 streams, not240 trials. The full-stream candidate action sets are nested because the current fitted mean appears as candidate0 in the next batch; different299-sample branches are not treated as nested. Scalar/batch numerical score differences are separated from physical changes.

Two stochastic initializations change the full-budget U/G physical preference on evaluation pairs35 and98; development pairs26,29,30 show the same phenomenon. The AU-versus-AG marginal preference changes sign between seeds on development26/30 and calibration33. Two seeds establish examples of sensitivity, not a conditional variance model.

The evaluator-only protected oracle chooses among the NGC-selected outputs of AU/AG/UG and obtains mean5.035560. A's mean regret to that finite oracle is0.129112; UG's is0.123006. An oracle over all six outputs, including U/G/UU, obtains4.958611. The0.076949 gap shows that protected exploration and restricted continuation choices can themselves exclude useful full-depth allocations. Indeed, full-budget G's mean is slightly better than the protected oracle's mean; a perfect predictor within this restricted allocator need not dominate G.

These oracles observe counterfactual physical outcomes. Their gains need not be predictable from deployable probe statistics. They are finite-bank opportunity diagnostics, not global planning optima, guarantees of learnability, or deployed baselines.

![Saved depth and allocation evidence](../../results/LGP5/15-descriptive-figures/allocation-evidence.png)

## Actual controller execution and residual attribution

All five actual pair98/cell0 episodes succeed at action25 on their first query. Terminal/minimum margins are U0.828383, G0.827286, UU0.718502, UG0.706849 and A0.940826. Position/angular errors, paths and CPU are in [RESULTS.md](RESULTS.md). Each uses9,001 sequence scores; episode CPU ranges13.25–13.57 seconds, including evaluator work. The complete worker uses70.412283 CPU seconds including initialization.

The actual result confirms deployability and the counterfactual reconstruction on this case. It does not show a success-rate gain, later replanning behavior or an observation-history advantage. Because every episode finishes at its first block, no later allocation decision has an observable previous-transition residual. Residual-conditioned marginal-value prediction remains untested; unavailable residuals were not imputed as measured zeros.

At this matched context, A's inspected pool contains10 native-hit plans and a best physical margin0.341949, whereas UG contains8 hits and best margin0.632975. Yet NGC selects A's worse margin0.940826 versus UG's0.706849. Better restricted availability can coexist with worse deployed selection; allocating more search cannot be evaluated only by candidate coverage.

Saved encoded outcomes also permit an evaluator-only correction of predicted NGC scores without new simulator actions. Across48 evaluation output pools (six configurations × two seeds × four episodes), realized-NGC selection improves terminal margin in26, worsens it in20 and leaves it unchanged in2. Its mean margin is5.327244 versus5.130201 for predicted-NGC selection; the physical best in each inspected pool averages4.946339. Both predicted and realized selectors have12 hits across these overlapping pools, all on pair98. These counts are not independent replications. Prediction correction alone therefore does not uniformly resolve native ranking; realized NGC remains an imperfect physical readout in this evidence. This does not prove representation ambiguity or require changing the encoder.

![Actual pair98 trajectories](../../results/LGP5/15-descriptive-figures/closed-loop.png)

## Mathematical status and prior art

[Mathematics](MATHEMATICS.md) distinguishes physical marginal computation value, finite-bank allocation regret and within-pool selection regret. Their definitions/decompositions and the misspecified-surrogate counterexample are standard consequences, not new theorems. Optional value of information under an optimal posterior-based decision rule does not imply nonnegative physical value when a fixed surrogate must choose the plan.

The [targeted audit](../../literature/LGP5_TARGETED_VERIFICATION.md) checks Hay et al.'s metalevel MDP, Cicirello–Smith maximum-reward allocation, Gagliolo–Schmidhuber dynamic portfolios and contemporary AdaReP assumptions. Their general concepts are established; their guarantees do not transfer automatically to dependent CEM and hidden physical utility. Access to the primary StopTheDream submission remains blocked. Its possible close overlap prevents any completed contemporary originality claim. No algorithm or theorem is promoted as novel, and no paper contribution is certified.

## Independent checks, resources and preservation

Independent implementations verify56 saved search streams,96 exact299-sample branches,1,590 recurrences,45,812 native-state calculations, all deployment budgets, retained choices and executed prefixes. A separate augmented least-squares implementation checks36 grouped fold predictions and threshold selection. These are independent calculations within this project, not an external replication. The final administrative integrity audit checks historical tracked evidence, checkpoint/graph/prior freezes and every per-run source snapshot.

**Sixteen resolved scientific runs use874.196781/1,800 CPU seconds**, serial worker and one numerical thread, including the interrupted run, fitting, audits and descriptive analysis. No further experiment follows from unused allowance. Recorded model sequence scores total506,244:461,088 context diagnostics,151 recovery diagnostics and45,005 actual planning scores. Context replays comprise1,682 plans/42,050 steps; closed-loop evaluator replays80 plans/2,000 steps; deployed controllers execute125 actions. The interrupted replay may have executed up to400 additional unrecorded steps; its CPU is fully charged. Saved-outcome readout adds1,682 scalar objective evaluations, no new model rollout or simulator action.

Actual prior inference occurs13 times for context work (12 logical contexts plus pair35 recovery) and3 times in closed-loop work. Run13's earlier count12 was a logical-context count; [run16](../../results/LGP5/16-final-attribution/attribution.json) corrects the accounting additively without altering raw results. Model-scoring equality is not a claim of identical total CPU or supervision.

The raw-free5-GiB storage guard paused run06 and its owned worker was safely terminated. Pair35 recovered exact saved searches without repeating optimization; all partial evidence and CPU remain. Raw reserve breaches are preserved and uninterrupted compliance is not claimed. A separate investigation found the earlier disk warnings conflated raw free blocks with macOS reclaimable availability: the latest native query reports9.494GB raw and231.670GB available for important usage. A sandboxed capacity query returned0 for the latter, while the native unsandboxed query succeeded; zero must not be reported as verified lack of capacity. The screenshot's large available capacity is consistent with these measurements. [Storage correction](../../governance/STORAGE_ACCOUNTING.md).

Only verified obsolete untracked TwoRoom download caches were removed, with SHA256 manifest; scientific results, checkpoints, graphs and the separate market-data database remain untouched. No world-model training, new proposal architecture, candidate score fitting, paid service, GPU or Stage6 execution occurred.

## Decision

Retain U/G and UU/UG references and the audited counterfactual infrastructure. Preserve A as a completed negative allocation baseline; do not promote or scale it as effective. The coherent scientific question remains open, with two specific evidence gaps: whether pre-computation observations predict continuation value beyond static preference, and how much attainable benefit survives fixed-readout ranking error. The current initial-context pilot and single successful full-episode case do not settle those questions. [Contribution decision](CONTRIBUTION_DECISION.md) specifies the review boundary and conditional next evidence requirement. No new phase is launched.

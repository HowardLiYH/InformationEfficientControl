# Prospective compute, sample size and storage plan

Planning estimates only, 2026-12-02. No workload was launched to obtain these estimates. The old 1,800-second LGP5 ledger is closed; its unused balance is not a budget for this study.

## Measured anchors

The four complete failed LGP4 pair96 episodes took U159.899, G157.842, UU134.907 and UG157.640 CPU seconds, each with eight queries/200 executed actions and retained diagnostics. Pair97's successful one-query episodes took15.03–16.21 seconds. LGP5's completed one-query cell is unsuitable as the sole forecast for a failure-heavy study. Sources: `results/LGP4/03-pair96-four-controller-cell/*/episode.json` and the corresponding pair97 run. Audit/runtime overhead outside those episode timers must be added.

Use **120–180 CPU seconds per baseline episode** as a planning interval, not a fitted runtime distribution. Short successes can be cheaper; expanded diagnostics, rendering, cold loads and storage can be more expensive. Horizon estimates below are extrapolations. The autoregressive code truncates attention history, but additional prediction steps, candidate population, rendering and graph costs still need profiling.

| Component | Prospective maximum | Low / high CPU hours | Basis and limitation |
|---|---:|---:|---|
| U/G/UU/UG full cohort | 200 episodes ×3 seeds ×4 =2,400 full episodes | 80 /120 |120–180 sec each, anchored in complete historical episodes |
| H50/H75/graph-waypoint contrasts |160 calibration/evaluation episodes ×3 seeds ×3 =1,440 full episodes |72 /192 |180–480 sec each; unmeasured horizon/diagnostic overhead, includes conservative allowance |
| Common-context search/depth bank |24 episodes ×3 seeds ×4 times ×4 streams =1,152 searches |4.8 /9.6 |15–30 sec/search; some work can reuse exact saved baseline search, but savings are not assumed |
| Prefix continuation bank |12×2×3×6×2×2 =1,728 continuations |28.8 /86.4 |60–180 sec/remaining-task rollout; early success reduces actual work |
| True-physics search and diagnostic replay allowance |32 searches at H25/H50 plus fixed-pool physical replay/probes |5 /30 |Most uncertain rate; must be measured before freezing final execution budget |
| Subtotal | |190.6 /438 |Does not assume independent outcomes or free oracle simulation |
| Implementation profiling, failed runs, independent audits, source preparation and analysis allowance |15% of subtotal |28.59 /65.7 |Explicit contingency, not extra uncharged science |
| **Total planning range** | |**219.19 /503.70** |Round to **220–505 single-core hours** |

At one continuously busy worker this is about9–21 days of CPU time; calendar time also includes source access, pauses and review. CPU-only feasibility is plausible, not yet verified for the full physical-search workload. No GPU, paid service, world-model retraining or additional compute provider is assumed or authorized.

The physics diagnostic alone contains 16×9,001×25 +16×9,001×50 =10,801,200 primitive simulated transitions, before repeated-search variants. Native-goal scoring avoids encoding; same-readout NGC requires rendered outcomes and encoder inference as well. It must not be described as a cost-free perfect model. Extra native-objective searches require a separately counted sub-contract inside the allowance, or are omitted prospectively before outcomes if profiling exceeds it.

## Resource matching and prospective profiling

Record per query: sequence scores, predicted future transitions, past-history work, final-mean evaluations, numerical audit re-queries, prior inferences, NGC/objective calls, physical simulator steps, encoder calls, CPU and wall time, peak memory and bytes written. Count source/graph preparation and oracle labels separately from deployment cost. All failures and interrupted work remain charged.

Before an execution authorization is finalized, propose a development-only profiling tranche of up to12 prespecified episodes, covering H25/H50/H75 and the true-physics path. It is part of the eventual study, not an efficacy gate or an extra experiment performed now. Use its *runtime and correctness* to fix batch sizes and total budget before opening calibration/evaluation. A negative control result does not cancel the predeclared core comparisons. A correct but unaffordable workload requires an explicit amended scale; do not quietly spend hundreds of hours under a thirty-minute authorization.

The total scientific budget should follow this measurement and desired precision, rather than force the study into another1,800-second cap. If only a substantially smaller budget is available, the honest alternative is a smaller explicitly exploratory attribution study, not a confirmatory doctoral result.

## Independent units and detectable effects

Let `D_e` be the difference in mean success over three seeds for an episode under two controllers. Then `D_e∈[-1,1]`. For120 independently sampled source episodes, the largest possible standard error is approximately `1/sqrt(120)=0.0913`; the corresponding normal95% half-width is0.179. This is a conservative planning calculation, not the final cluster-bootstrap interval and not a power guarantee. Seeds reduce conditional Monte Carlo noise but do not turn120 sources into360 independent tasks.

For a desired difference `d` and paired episode variance `v`, a conventional normal-approximation80%-power calculation is `n≈(1.96+0.84)^2 v/d^2`. At `d=.10`, `v=.20` gives157 source episodes; `v=1` gives784, before multiplicity and finite-sample adjustments. Development/calibration estimates determine a prospectively reviewed expansion if needed. Do not unlock test outcomes and then repeatedly enlarge the sample until significance. A200-episode overall study is considerably broader than the pilots but remains scoped to one physical task/model and imperfect training-membership information.

## Storage discipline

The earlier macOS warning was corrected in [STORAGE_ACCOUNTING.md](../../governance/STORAGE_ACCOUNTING.md). Raw unallocated capacity and available capacity including reclaimable space must be reported separately. A sandbox-zero capacity result is not proof of a full disk. Preserve the5-GiB reserve; verify native capacity and an actual bounded write before execution, and pause safely if the reserve cannot be maintained. No new deletion was done for this planning task.

At up to30,720 queries in3,840 full episodes, even1.5–3MiB of compressed search data per query implies approximately45–90GiB before richer diagnostics. Provision **60–120GiB durable capacity** if retaining complete search archives plus physical outcomes. This is an estimate, not space currently consumed. A compact independently replayable recorder may reduce it, but must be audited before promising a smaller requirement.

Store one content-addressed code/environment snapshot per implementation revision, not a copied source tree per run. Store source images once by hash, immutable input/graph/checkpoint references, executed trajectories, all selection scores, selected/diagnostic sequences and RNG checkpoints. Decide prospectively whether reconstructible full sampled-action arrays are retained or regenerated; never remove historical evidence to enforce the new policy. Stream bounded batches, flush resumable manifests, and evict only explicitly reproducible transport caches after verification. Avoid an unbounded observation database.

Large new archives need an explicit durable, recoverable storage destination before execution. Do not silently place tens of gigabytes in Git history, assume Git LFS/paid storage, or delete source/result records after pushing only summaries. Keep reviewable reports, manifests and compact evidence in the private repository; archival arrangements and checksum verification must be concrete before the study starts.

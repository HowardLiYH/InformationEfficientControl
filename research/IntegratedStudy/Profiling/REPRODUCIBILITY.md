# Reproducibility and implementation boundaries

All executions in this cycle are development-only. The accepted integrated-plan base is `bd1ebddb20346c1027d28f56463e58e0cf26dd42`; earlier scientific files are not edited. The current preparation is a new namespace, not a rewrite of AB, DAC or LGP evidence.

## Trace each result to its implementation

`results/IntegratedStudyProfile/runs.jsonl` records admission and completion of every scientific subprocess. Each run directory contains its command, base Git commit, content-addressed source freeze, CPU/wall time, peak process RSS, raw-space minimum, exit code and logs. `source_freezes/<hash>/manifest.json` identifies the exact new scripts, cohort lock and profiling contract present at admission. This records development edits without pretending all runs used the final source version.

All numerical workers use `/opt/anaconda3/bin/python3`, one numerical thread and offline checkpoint loading. The final summary records Python/package versions and hardware. CPU accounting includes imports, input preparation, failed runs if any, analysis and audits; a conservative 60-second allowance covers metadata/setup/supervisor overhead outside the numerical workers. Scientific CPU is distinct from elapsed time and from reading/writing the research plan.

`remaining_queue.py` is a serial, outcome-independent queue admitted through `run.py`; it stops on an execution failure. It is not an automation or permission to repeat completed work. Do not rerun this completed queue or create a fresh scientific ledger without authorization.

## What is preserved

- The source-role lock and the three accessed input pairs, including pinned source and byte-range records. No calibration/evaluation observations are opened.
- All sampled predicted CEM costs, fitted distribution history, RNG start/end states, final-mean score and retained selection. The eight-candidate diagnostic pool stores its action sequences and latent endpoints.
- Full executed physical states/actions and native first-hit flags, query input hashes, and the observation frames required for the executed-history interface.
- Fixed U/G prefixes and every repeated continuation, including failures. Prefix generation uses no physical outcome.
- Physical-pool replay traces, actual encodings and native/NGC costs for the prescribed privileged probes. These are separated from deployable U/G information.
- Immutable checkpoint/prior/graph identities and exact source-file blob checks. Existing large experimental archives and checkpoints are reused, not duplicated into this phase.

Intermediate 5- and 25-action latent predictions were added as diagnostic records before the horizon/cadence profiles. They come from already computed model rollouts and do not change scores or actions. Earlier continuation records use their existing 25-action terminal predictions; the source freezes make that instrumentation difference explicit.

## Independent calculation versus external replication

The audits compare the generalized H25 U/G searches against the unchanged attributed solver, reconstruct CEM samples and retention from stored RNG/distributions, independently compute elite mean/sample standard deviation in NumPy float64, and reconstruct native metrics, action transformations and history hashes. A complete physical trajectory and its restored suffix are re-executed exactly. Truncated source rollouts verify intermediate prediction alignment. A finite-state calculation checks the performance-difference specialization.

These are internal independently implemented checks, **not external scientific replication**. They do not independently re-run the learned model for every archived candidate. A future full study still needs its declared external/source audit and cross-machine tolerances.

## Prepared but not validated as full controllers

The longer horizons are measured single queries at initial and later history, not successful H50/H75 episodes. The physical-search profile uses 61 candidates per horizon, not 9,001-score physical controllers. `planning_contract.py` verifies prospective finite-task budget arithmetic only; the clipped H5/H10/H15/H20 controller path still needs implementation/source verification before evaluation. UU/UG reuse the established LGP4 reference and require compatibility/compact-record checks in the larger harness; they were deliberately not re-executed here.

The current fixed-H25 r5 profiles can imagine beyond the remaining task near its end. They preserve the frozen profiling contract and are not relabelled as horizon-clipped controls. The proposed full study corrects that boundary explicitly and accounts for the resulting transition counts.

For a larger campaign, add atomic per-query/trajectory checkpoints and verify interruption recovery before using long-running continuation batches. Stop/resume must preserve charged partial work and the original seed/context contract. No full-campaign worker, continuation-value learner, allocator or Stage6 model is launched by this preparation.

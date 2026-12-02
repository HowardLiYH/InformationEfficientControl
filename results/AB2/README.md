# AB2 evidence and reproduction record

Start with [baseline results](../../research/AB2/BASELINE_RESULTS.md), [residual analysis](../../research/AB2/RESIDUAL_FAILURE_ANALYSIS.md) and [decision](../../research/AB2/SCIENTIFIC_DECISION.md). This is a bounded CPU-port development/prospective diagnostic, not an independent published-benchmark reproduction.

| Records | Contents |
|---|---|
|01-source-pairs|Five original RGB/action/state slices, source-ID mapping and range-request log|
|02-interface-and-input-gates|Independent scaler arithmetic, exact PETS recurrence, all-five trajectory/image fidelity|
|03–04|Development pair 0, seeds 42/43; full episodes and complete candidate actions/costs|
|05-development-calibration|Fixed affine evaluator fit and exact development-input hashes|
|06–13|Four prospective pairs × two seeds; unchanged comparison settings|
|14-training-action-conventions|Complete cached action-column audit and training/evaluation std difference|
|15-matched-evidence-analysis|All episode metrics, common/own pool rankings/regret bounds, CSV and standalone figure|
|16-saved-candidate-witnesses|Post-hoc minimum-score versus returned-mean replay for all 45 solves; no new search|
|17-final-numerical-verification|Exact original-CEM mean reconstruction and final evidence checks|

Every run directory preserves its stdout/stderr and exact source snapshots plus SHA-256 manifest. The [ledger](RESOURCE_LEDGER.md) charges 557.160866 CPU seconds. All 17 scientific runs passed. In each cell, `B*/solve-*/iteration-*.npz` retains all 300 proposed normalized sequences, their predicted costs and saturation statistics for each of 30 iterations. Across 45 solves there are 405,000 queries, not independent replications. `returned.npz` includes the actual returned mean and prediction, first three sampled predictions, replanning observation and goal. `episode.npz` records every actually executed action, physical state and RGB frame until first success or 50 steps.

`common/data.npz` is the shared initial-context 11-sequence pool; `B*/own-*/data.npz` holds the four-sequence subset for that specific replan state. Each includes raw/effective actions, predicted and actual latents/costs, physical states, terminal RGB and stepwise success. Returned sequences are explicit. Full sampled-pool physical regret is not measured. The post-hoc witnesses remain separate from the prospective pool and original episode success counts.

## Source and runtime provenance

Reuse the unchanged [AB1 runtime manifest](../../references/AB1/RUNTIME_MANIFEST.json), checkpoint checksum and dependency information in [AB1 readiness](../../research/AB1/EXECUTION_READINESS.md). New inspected source pins are in [AB2 source manifest](../../references/AB2/SOURCE_MANIFEST.json). The official checkpoint weights and installed upstream dependencies remain gitignored in `cache/AB1`; their source URLs and checksums are committed. No full original dataset archive is required: the five exact slices are committed and larger read-only byte ranges are only cached locally. Original scientific repositories are not runtime dependencies for these model/planner evaluations.

The exact commands used are stored in `runs.jsonl`; wrappers and workers are in `scripts/ab2`. `run.py` sets thread/environment limits, snapshots sources, reserves CPU, enforces worker CPU/wall limits and records actual child resources. Paths derive from the repository root. AB2 imports the unchanged `scripts/ab1/model_runtime.py` helper and pinned runtime modules. B2 extracts no learning code: its adaptation is checked against the original PETS NumPy method.

For an independently authorized rerun, use a separate checkout/result namespace, restore checksum-verified checkpoint/dependencies, and retain these results as reference inputs. Do not overwrite this evidence or treat rerunning append-only labels as independent validation. The original command sequence was extraction → interface gates → pair 0 seeds 42/43 → freeze calibration → pairs 1–4 seeds 42/43 → source-convention audit → saved-data analysis → supplemental witnesses → final checks. Current phase instructions stop further scientific execution; these commands document provenance, not an automatic continuation.

## Integrity and limitations

[Historical assessment](historical_preservation_assessment.json) retains the old verifier's mutable Learning Allocation HEAD mismatch alongside matching pinned files/trees. All earlier scientific evidence, failed checks and accepted decisions remain preserved. The final integrity record checks source snapshots, scientific file preservation, ledger closure, data provenance and relative document links. The deliverable SHA-256 inventory excludes itself to avoid a self-reference.

Original LeWM uses a clip-level split; these episodes are not certified training holdouts. The source renderer differs by at most one uint8 level on the verified slices. CPU and upstream GPU numerical stacks differ. No NGC graph/checkpoint pairing was executed; no representation-information-loss claim or original contribution follows.

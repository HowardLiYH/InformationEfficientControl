# DAC2 evidence package

This separately authorized study fits and evaluates the unchanged DAC1 prototype. The historical failed DAC1 gate remains false. All new scientific work is recorded in [runs.jsonl](runs.jsonl), with immutable source copies, resource records, stdout and stderr for each attempt. No full checkpoint or dataset archive is duplicated here.

Start with the [scientific report](../../research/DAC2/SCIENTIFIC_REPORT.md), [complete results](../../research/DAC2/RESULTS.md), [resource accounting](RESOURCE_LEDGER.md) and [independent outcome verification](09-independent-outcome-verification/verification.json).

## Prospective records

- Native endpoints, exact controller configuration and reserved source episodes: [contract](../../research/DAC2/EXPERIMENTAL_CONTRACT.md), committed at `aba25e40150e7ff9fdb7ee7c4c4e4f68ca853f8a` before new outcomes.
- Source and inherited-code hashes: [source freeze](../../research/DAC2/SOURCE_FREEZE.json).
- All coefficients, normalizers and radii: [fitted freeze](../../research/DAC2/FITTED_ARTIFACT_FREEZE.json), committed at `5cc929e733dbea9beb0d666dd0afe060158ad64d` before evaluation.
- Complete optional L2 reference budget: [resource decision](../../research/DAC2/L2_RESOURCE_GATE.json), committed at `e62cf19` after all eight principal episodes and before either L2 outcome.

## Reading the records

`01-reserved-calibration-contexts` contains nine source-episode pools and actual encoded-outcome labels. `02-fit-and-calibrate` contains both ridge fits, the nine context scores, independent fixed-effects/all-pair checks, and `calibrators.npz`. `03-reserved-evaluation-contexts` contains the two initial evaluation pools generated after artifact freezing. `04` and `05` contain all four actual controllers on pairs 17 and 18. Subsequent reference, analysis, verification and figure runs are listed in the resource ledger.

For each actual controller, `episode.json` records the complete outcome; `episode.npz` stores actual states, images, actions, goal and native margins. Each `solve-*` directory preserves the full CEM search, the fixed 16-candidate shortlist, a deployment index written before simulator outcomes, all candidate traces and encoded outcomes, and separate predicted/realized/native-oracle diagnostics. `diagnostics.json` includes later replans prospectively specified in the contract. Counterfactual selections on these pools are not additional closed-loop episodes.

The first NGC search is shared only under an exact planner-input hash and saved CEM RNG restoration. Its cost is charged once in the resource ledger; every episode also records its standalone logical scoring count. Subsequent searches run at each controller's own visited states. L2 uses its own equally budgeted search objective and is a separate established reference, not another selector of the NGC shortlist.

## Reproduction and boundaries

The source environment and selective input provenance remain in [the DAC1 audit](../../research/DAC1/SOURCE_AND_PROTOCOL_AUDIT.md) and [DAC1 evidence guide](../DAC1/README.md). The official checkpoint and reconstructed full graph are hash-verified cache dependencies, not committed duplicates. `scripts/dac2/run.py` supplies the single-thread environment, CPU hard limit, disk check and source snapshot. Scientific workers are `context.py`, `fit.py`, `cell.py`, `analyze.py`, `verify.py` and `figure.py`; the exact commands actually used are in `runs.jsonl`.

Existing results must not be overwritten to reproduce them. A subsequent authorized reproduction needs a separate output/ledger namespace and the pinned dependencies. The wrappers reject unresolved runs and reservations exceeding the phase ceiling; they do not independently confer research authorization. After the final report, no additional execution follows from unused CPU.

The final [integrity record](FINAL_INTEGRITY.json) checks prior scientific files, frozen artifacts, all run snapshots, resource bounds and historical worktrees. [DELIVERABLE_SHA256.json](DELIVERABLE_SHA256.json) inventories the new package. These checks establish local consistency and preservation, not independent scientific replication or theorem originality.

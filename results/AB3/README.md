# AB3 evidence and reproduction record

Start with [matched results](../../research/AB3/MATCHED_BASELINE_RESULTS.md), [NGC reconstruction](../../research/AB3/NGC_FEASIBILITY.md), [residual attribution](../../research/AB3/RESIDUAL_FAILURE_ATTRIBUTION.md), [contribution selection](../../research/AB3/CONTRIBUTION_PROPOSAL.md) and [scientific decision](../../research/AB3/SCIENTIFIC_DECISION.md). The [resource ledger](RESOURCE_LEDGER.md) accounts all scientific executions, including interrupted access attempts.

## Evidence layout

- Run 01 checks selection/tie rules, source inputs and thread settings.
- Runs 02–11 execute actual B1-best/B2-best episodes on the ten old matched cells. `AB2_comparability.json` checks all 9,000 initial samples and costs plus fitted means against the pinned AB2 records. No later AB2 replan is substituted for a new episode.
- Runs 12–16 contain source-defined node selection, the 32-node access/encoding pilot, transport verification, a retained partial build and the complete graph reconstruction. Interrupted attempts retain explicit assessments. The source-image batch files preserve selected RGB observations, node indices and their frozen encodings.
- Subsequent NGC runs contain `ngc-cell.json`, actual `episode.npz`, all search records, mean and selected sequences, and fixed replay subsets. The resource ledger identifies exact run names and commands.
- Any additional source cases are the preselected pairs 5–6 only; a separate resource-gate record precedes their extraction/execution. Old and new cohorts remain separate in every result summary.
- Saved-data analysis produces `analysis.json`, a complete episode CSV/table and a standalone success figure. Attribution produces `attribution.json`; final numerical verification produces `verification.json`. No source or controller query is issued by these analysis workers.

Every solve preserves 30 `iteration-*.npz` files, each containing 300 proposed normalized sequences and their predicted scores. `returned.npz` is the original fitted mean. Best-return arms additionally preserve `selected.npz` and `selection.json`, with the recorded winner, origin and independent numerical re-query. The winner is selected exclusively from predicted scores. A recorded finite-pool minimum is not a certificate of global physical optimality.

`own-*/data.npz` contains five full-horizon diagnostic sequences: first-iteration candidates 0–2, mean and deployed plan. It stores proposed/raw/effective actions, actual physical states, success flags, terminal RGB, predicted and realized latents and both latent scores. NGC also preserves its predicted/realized objective scores on the same records. Actual episode traces stop at first success or 50 steps; diagnostic replays continue for all 25 steps. Their common prefixes are checked exactly. Scores and simulated sequences are queries, not independent statistical samples.

## Reproduction and source provenance

Reuse the unchanged [AB1 runtime manifest](../../references/AB1/RUNTIME_MANIFEST.json), [execution readiness](../../research/AB1/EXECUTION_READINESS.md), [AB2 source pins](../../references/AB2/SOURCE_MANIFEST.json) and [AB3 source pins](../../references/AB3/SOURCE_MANIFEST.json). The official weights/config and numerical dependencies remain in the gitignored `cache/AB1`, with committed source URLs/checksums. No full original archive or training is required for these records. Original historical research repositories are referenced, not copied as runtime archives.

The node-selection record maps all 5,000 original episode/frame identities to their exact public mirror rows. `nodes.npz` and source-image batches are committed. The 5,000 × 5,000 shortest-path array is a gitignored derived cache; the unchanged pinned `build_graph(nodes,15,'mutual')`, followed by float32 conversion, regenerates its values. `graph.json` records the graph source, node/value hashes and serialized-cache checksum. Cross-platform regeneration may have numerical differences and must be checked rather than assumed bitwise identical. Public-CDN signed transport URLs and credentials are not stored.

`runs.jsonl` preserves exact commands, reservations, CPU/wall use, exit codes, peak RSS and free storage. `scripts/ab3/run.py` enforces one serial scientific worker, one configured numerical thread, CPU limits and append-only run names, and snapshots every worker's sources. Four asynchronous HTTP connections during graph retrieval are I/O concurrency only. Source snapshots and hashes identify the implementation actually used even when later administrative or analysis files were added.

An independently authorized reproduction should use a separate checkout/result namespace, restore verified dependencies and derive the graph from the preserved node latents. Never overwrite these evidence directories or treat an identical rerun as independent scientific validation. The commands document the completed phase; they do not authorize further experiments or an original method.

## Interpretation and preservation

The NGC arm isolates an objective change inside the consolidated one-frame B1-best controller. It does not reproduce all published executed-history/action/return conventions. The graph is reconstructed, not a recovered author artifact. Source-distribution pairs are not certified checkpoint-training holdouts. The five-candidate diagnostic subset does not measure physical regret over all 9,000 samples. Retrospective error maxima and local margins provide no online coverage or hard-safety guarantee.

`FINAL_INTEGRITY.json` checks the accepted AB2 tree, prior scientific files, all five historical repositories, per-run source hashes, frozen contracts, ledger closure and documentation links. `DELIVERABLE_SHA256.json` inventories the final permitted deliverables and excludes itself. No previous scientific snapshot or stopping decision is rewritten.

# ApplicationBridge evidence

Final numerical audit: [03-final-contract-check](03-final-contract-check). Read [BASELINE_FEASIBILITY](../../BASELINE_FEASIBILITY.md) for interpretation and protocol limits.

- `reacher_reanalysis.json`: source-checked author-outcome aggregation and paired/episode-cluster intervals.
- `paired_outcomes.csv`: every pair summary, including failures; raw individual planner outcomes remain in `references/ApplicationBridge/ngc/results/ladder/reacher`.
- `upstream_timings.json`: reported GPU timing only.
- `ngc_cost_diagnostic.json`: exact-construction/source-code conformance and local sensitivity checks; synthetic, not a physical latent dataset.
- `cost_progress.json`: all finite-precision discrepancies.
- `environment.json`, `source_manifest.json`, `stdout.txt`, `stderr.txt`: replay/provenance.
- [runs.jsonl](runs.jsonl), [resource ledger](RESOURCE_LEDGER.md): all reservations and measured CPU; failed first run retained.

The contract was written before the first run. The final run added an episode-reuse audit after source scrutiny; its cluster bootstrap is labeled a sensitivity analysis, not substituted for the original pair bootstrap. No trained model was executed, no new simulator episode was generated, and no classical-control baseline was rerun.

Each run also contains `source/` snapshots of its exact worker, wrapper and pre-run contract, reconstructed/verified against that run's recorded SHA-256 before delivery. [Closing audit](closing_audit.json), [protected-artifact check](protected_artifact_check.json) and [historical preservation](historical_preservation.json) passed. All 169 protected base artifacts and seven requested historical snapshots are unchanged.

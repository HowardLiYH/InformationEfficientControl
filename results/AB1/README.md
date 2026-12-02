# AB1 raw evidence

Start with [scientific report](../../research/AB1/SCIENTIFIC_REPORT.md), [readiness](../../research/AB1/EXECUTION_READINESS.md), [decision](../../research/AB1/SCIENTIFIC_DECISION.md) and [CPU ledger](RESOURCE_LEDGER.md).

- `access/`: immutable source/checkpoint/data metadata and access/setup logs. No full dataset downloaded.
- `05-mapped-source-input-extraction/inputs.npz`: original-RGB 26-frame development slice, physical states/actions, source-mapped metadata and full-dataset action scaler.
- `06-frozen-model-source-replay-preflight/`: failed exact-RGB gate, retained.
- `07-cpu-port-fidelity-and-runtime/`: measured CPU-render discrepancy, strict checkpoint load, encoder/batch agreement and actual CPU preflight.
- `08-actual-planning-query-pilot/`: all 30×300 candidate commands, predicted latents/scores, five prospective simulator sequences, actions before/after saturation, actual terminal encodings and component diagnostics.
- `09-evidence-and-source-arithmetic-audit/`: all-score reconstruction, exact source scaler/replay check and raw-field correction.
- `11-review-figure-layout/`: final figure of the saved evidence with all trajectories in view.
- Every numerical run retains stdout/stderr and source snapshots with pre-run hashes. Runs01–06 used the initial wrapper's contract-name filter; the later CPU-fidelity amendment exists in the phase record and is included in run 08 onward, not falsely represented as part of run 06's original gate.

The `clipped_action_entries` raw field in run 08 counts float32 conversions as well as saturation and is misnamed. Use `strictly_outside_action_bounds` or run 09 `strict_saturation_counts` instead. The raw JSON is preserved. Run 09 source-scaler arithmetic leaves all terminal errors and successes unchanged.

The mirror/source mapping and exact simulator-state replay support these development inputs. No full original-archive/mirror byte-equivalence check or held-out benchmark replication is claimed. Raw candidate arrays are evidence, not a new learned model. See access manifests for external source licenses and checkpoint hashes; large runtime/checkpoint/range caches are excluded from Git.

# Storage readiness and active guard

A read-only native Foundation query on2026-12-03 returned7,940,648,960raw-free bytes and230,096,035,840bytes available for important usage. A sandboxed query returned0for important availability; that restricted result is not treated as a real capacity estimate. These are different accounting measures, not evidence that a disk with about230GB available is full.

[Apple's primary documentation](https://developer.apple.com/documentation/foundation/checking-volume-storage-capacity.md) specifies the important-usage query for data requested by the user. Use that value for the whole campaign's roughly12.3GiB conservative incremental requirement. Keep the existing5GiB **raw-free guard** for every active worker, with a buffer and safe checkpoint recovery. Requiring the entire multi-day envelope to be already unallocated would discard macOS's supported capacity measure; this refinement does not reduce the running raw-free guard.

Readiness additionally checks a small actual write/fsync/readback and requires raw headroom above the largest immediate bounded write. The guard may still pause if macOS does not reclaim space promptly or other applications consume it. Native available capacity is not a guarantee against future external storage changes. Do not preallocate the entire envelope, delete backups, empty Trash or remove unrelated files.

Only this campaign's reconstructible transport blocks are evicted after the extracted observations and hashes are safely recorded. Completed-query temporary restart journals may be removed only after all scientific archives and their hash-checked completion marker are durable; interrupted checkpoints and existing historical records remain. This prevents retaining redundant restart state indefinitely. Final query costs, RNG/distributions, retained plans, executed trajectories and result hashes remain preserved.

No evaluation observations have been accessed for this storage check. Exact current guard values, the write probe and readiness outcome will be recorded with the campaign checks.

Native Foundation recheck before the final implementation audit returned11,946,586,112raw-free bytes and234,102,697,984important-usage-available bytes. The machine meets the whole-envelope capacity estimate and immediate raw-reserve checks; the actual write/fsync/readback test remains part of the final readiness audit. See results/IntegratedStudyCampaign/native-storage-capacity.json.

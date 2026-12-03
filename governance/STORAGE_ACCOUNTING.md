# macOS storage accounting correction — 2026-12-02

`shutil.disk_usage(...).free`/`df` measure currently unallocated filesystem capacity. They do not include all capacity macOS can reclaim for user-requested writes. Apple's Foundation `volumeAvailableCapacityForImportantUsageKey` is the appropriate availability query for user-requested data; the opportunistic key addresses speculative/background downloads. [Primary documentation](https://developer.apple.com/documentation/foundation/checking-volume-storage-capacity).

During LGP5, a direct platform query reported7,426,871,296 bytes immediately free and229,602,766,912 bytes available for important usage. No Data-volume snapshots were listed. Thus earlier statements that the Mac had only a fewGiB available were misleading. Preserve the recorded raw-free guard pauses, but do not equate those readings with total usable storage or repeatedly ask the user to delete files without checking platform availability and our own caches.

For the already frozen LGP5 phase, the conservative5-GiB raw-free guard remains unchanged; raw capacity recovered above it. Record both meanings explicitly. Before future phases, specify which capacity the reserve refers to and use platform-aware capacity reporting. Do not silently change a scientific resource contract or promise reclaimable space has already been released.

The separate PopAgent `pilots/hyperliquid/state/observations.sqlite` stores market observations and chained events under that project's5GB local retention cap. It is not a container for LGP5 files and is not changed by this investigation. Its local-only evidence is not equivalent to uploaded summary results.

Completed TwoRoom range-download caches were untracked and unused by PushT. Remove only these verified disposable blocks; preserve file hashes in results/LGP5/REMOVED_DOWNLOAD_CACHE.jsonl.gz and accounting in CACHE_CLEANUP.json. Do not delete scientific results, checkpoints, graphs, other projects' databases or system-managed data as a generic cleanup.

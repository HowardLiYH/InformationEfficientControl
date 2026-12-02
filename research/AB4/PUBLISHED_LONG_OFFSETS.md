# Published long-offset gate

The released primary archive was inspected **before local experiment selection/execution**, with aggregate reanalysis performed under the AB4 ledger. Its216 evaluations cover the project-checkpoint main ladder. AB4 extracts only the 36 relevant TwoRoom offset 50/75 files, verifies the archive checksum and each released-file checksum, matches every pair identity to pinned pair files, and verifies native budget=2×offset. [Aggregate and per-file counts](../../results/AB4/01-published-outcomes/published.json).

| Checkpoint/evidence | Offset | L2 | NGC | Interpretation |
|---|---:|---:|---:|---|
| Project seed3072, independently aggregated released records |50|593/900 (65.9%)|900/900 (100%)|No local offset 50 campaign justified |
| Same released project records |75|246/900 (27.3%)|851/900 (94.6%)|A bounded investigation can add controller-specific attribution |
| Official LeWM checkpoint, paper Table 7 only |50|61.9%|99.8%|Distinct checkpoint; not substituted for released project records |
| Official LeWM checkpoint, paper Table 7 only |75|28.0%|95.1%|Residual exists in published full protocol, but not yet attributed to a missing method |

Each 900-outcome row comprises 300 source pair entries across three pair seeds, each repeated under three planner seeds and averaged within pair in the paper. We do not infer independence across pair sets or perform a new significance test. The 900 outcomes and repeated queries are not 900 independent physical replications. No local rate is pooled with these records or with offset 25.

Primary sources: [artifact manifest](https://github.com/youzunzhi/ngc-latent-manifold/blob/1312d35b62d7f643af494ae3954c10725cfab1ca/artifacts.json), [reproduction guide](https://github.com/youzunzhi/ngc-latent-manifold/blob/1312d35b62d7f643af494ae3954c10725cfab1ca/REPRODUCING.md), [NGC v1](https://arxiv.org/html/2610.25013v1), §5.2,5.4 and AppendixC–D. The released archive does not supply official-checkpoint supplementary raw outcomes; those figures remain author-reported table values. No claim of accessing those missing per-pair records is made.

Offset is time separation in a source trajectory, not a monotone difficulty or geometric-distance certificate. All selected cases cross rooms by the source sampling definition. A new graph is unnecessary: the exact AB3 source-defined exclusion union already covers offset 75/pair-seed0. Four new episodes are selected using the written first-four-in-source-order rule, excluding the seven AB3 episodes; checkpoint-training independence is not certified. The [contract](EXPERIMENTAL_CONTRACT.md) documents incidental exposure to one published JSON during schema inspection after the rule was fixed. No local outcome existed at the contract commit.

Published oracle-predictor and training-seed studies already discuss prediction and graph-shortcut mechanisms. Those analyses concern different subsets/checkpoints/graphs and cannot certify the cause of our local episodes. They also prevent treating those broad mechanisms as original discoveries. The [targeted register](../../literature/AB4_TARGETED_VERIFICATION.md) records the exact comparison and history distinctions.

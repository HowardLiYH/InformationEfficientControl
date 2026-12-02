# NGC reconstruction and controlled comparison

## Source and data reconstruction

The source recipe is pinned at `youzunzhi/ngc-latent-manifold@1312d35b62d7f643af494ae3954c10725cfab1ca`. The encoder/predictor is the official `quentinll/lewm-tworooms@77adaae0bc31deab21c93740d1f8bb947cd0bdec` checkpoint, whose weight SHA-256 is `566f223624ea4bfb39dbfe6ae731198dd6ea73b7b8919fed6b1ecafca810f7dd`. The graph is newly reconstructed from verified source observations. We have not recovered the authors' serialized graph or established bitwise equality with that artifact.

The mapped NFWM dataset is pinned at `6ea3ba8f4614b9741cea10e7c12b7ea95f691b1a`. Its public split mapping restores the original 10,000-episode order and 920,809 rows. We reproduce the pinned dataset's four-frame clips at frameskip five: 730,809 possible clips, with 657,729 selected by the source 0.9 training split at seed 3072. The author node sampler uses seed 0, selects 5,000 distinct episodes and excludes all 290 evaluation episodes across the offset-25/50/75 source pair files. Node selection is independent of planning outcomes. Mirror train/eval labels do not certify original checkpoint-training membership.

The installed source `random_split` and pinned `training_clips`/`sample_rows` functions are executed from their inspected ASTs; dataset clip indexing matches the pinned `Dataset.__init__`, lines 48–55. We map selected original rows back to public mirror byte ranges and read the actual stored RGB observations. We do not generate replacement graph observations from a privileged simulator. The renderer is used only for the 32-node fidelity pilot.

The pilot chooses 32 evenly spaced node indices before encoding or outcomes. Each downloaded image agrees with the source simulator renderer within one uint8 level; the maximum encoding difference between batch and singleton execution is 5.8413e-6. Encoding 32 images takes 0.507161 CPU seconds. The full build uses batches of 32 on one CPU numerical thread, with frozen parameters and no gradients. Pilot images are checked exactly against their full-build source images and their encodings are compared at the frozen tolerance.

Graph construction imports the author's `build_graph` unchanged: mutual 15-nearest-neighbor links, Euclidean edge weights, shortest inter-component bridges and all-pairs shortest paths. Query evaluation imports the unchanged float32 `NGCCost`, using four anchors and its direct-versus-graph branch. No physical positions are used in graph construction, edge selection or deployed action selection.

## Completed graph checks

The complete graph has 5,000 nodes and no component bridges. All graph distances are finite, symmetric and zero on the diagonal. Maximum pilot/full-batch encoding difference is 1.8656254e-5, within the frozen tolerance. Run 16 charges 225.636025 CPU seconds and 4,105.9067 wall seconds, dominated by network retrieval; its graph-build/compression segment takes 14.353024 CPU seconds. Runs 12–16 together charge 265.151918 CPU seconds, including both interrupted attempts. The resumed build transfers 1,943,535,616 additional byte-range bytes. The full resource ledger also includes earlier access traffic and cached ranges.

[Graph record](../../results/AB3/16-ngc-source-graph-prefetch/graph.json) · [node latents](../../results/AB3/16-ngc-source-graph-prefetch/nodes.npz) · [source selection](../../results/AB3/13-ngc-selective-frames-pilot/node-selection.json). The graph-distance float32 SHA-256 is `af9b3b68e42d2207993512eea14b36ceafa9ef09c59926464636c478ab715166`.

## Access engineering and retained attempts

Run 12 first tried to enumerate pixel-chunk metadata for all 5,000 nodes before the pilot; this was unnecessarily slow and was explicitly interrupted. Run 13 instead completed the same fixed sampling with a small selective pilot. Run 14 verified public-CDN connection reuse against known cached byte ranges, including exact Content-Range, length and byte equality. Run 15 encoded the first 288 nodes with serial transport before an explicit interruption. Run 16 retains those completed batches unchanged and continues the identical selection with four asynchronous HTTP connections in one I/O event loop. There is one scientific worker/process and one numerical thread throughout; the four connections do not run four encoders or planners.

All interruptions, CPU charges, source snapshots and completed partial records are preserved. They are access-engineering attempts, not failures of NGC as a controller. No source graph size or benchmark setting was reduced to obtain feasibility. Range caches are disposable, gitignored transport data. The actual selected pixels, node identities, encoded latents, source hashes and graph-distance hashes are retained as scientific evidence. The large all-pairs cache is derivable from the committed node latents and unchanged graph code.

## What the matched comparison means

The [pre-outcome NGC contract](NGC_COMPARISON_CONTRACT.md) changes only the terminal objective of B1-best. It preserves current-image observations, exact effective-action scoring, original Gaussian CEM, all-iteration best retention, final-mean inclusion and the 300/30/30 search budget. Initial iteration action draws must exactly match B1-best at the shared state. Each arm then replans at its own visited states. No post-hoc replay is counted as an NGC controller episode.

The paper's main protocol supplies up to three executed-history frames at stride five and the associated executed action blocks. Its candidate/action conventions and fitted-mean return also differ from our consolidated arm. The source original-LeWM comparability branch uses a current-image policy but still does not include our action-consistency and retention changes. Accordingly, this is **NGC cost in the consolidated B1-best controller**, not a full reproduction of the published protocol. History effects are unmeasured. NGC's offline source-image access and graph construction cost are an additional information/compute resource, and must be reported alongside online solve cost.

Published official-checkpoint offset-25 results remain strong: 99.8% under the main NGC protocol, and 100% in the author's original-LeWM comparison, with different evaluation populations and conventions. These figures come from [the primary paper](https://arxiv.org/html/2610.25013v1), Appendix C, Tables 6–7. Our small paired diagnostics cannot establish superiority over or contradict those population results.

Final graph and episode measurements are recorded in the matched-baseline report and the AB3 resource ledger. Source code, access details and claim limits are indexed in [the targeted literature register](../../literature/AB3_TARGETED_VERIFICATION.md).

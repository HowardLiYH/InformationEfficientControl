# PushT source and protocol audit

The task remains the published offset 100 image-goal manipulation problem, with its native200-action limit. The frozen contract precedes local candidate outcomes. Published aggregate evidence establishes room for investigation; it does not establish that prediction calibration is the missing ingredient.

## Verified source chain

The [source manifest](../../references/DAC1/SOURCE_MANIFEST.json) pins NGC at1312d35b62d7f643af494ae3954c10725cfab1ca and its declared stable-worldmodel revision4506b1a40c4e9feacdac4150903480afe101639f. The official LeWM PushT checkpoint is revision22b330c28c27ead4bfd1888615af1340e3fe9052, weights SHA25648938400ae3464c9680731287f583a9cb516f55a8ec64ea13a91be47fb15b607. Strict state loading, evaluation mode and inference-only world-model calls are retained. A constructor message about creating a ViT precedes checkpoint loading; it is not evidence of training a new model.

The original observation archive revision is655cd446b9929369d7d406001da85c15d1457850. Selective access uses the mapped nfwm mirror at6ea3ba8f4614b9741cea10e7c12b7ea95f691b1a. Complete action/episode-length/offset hashes match its logical-integrity manifest; action normalization uses the restored original episode ordering. The origin-losslessness statement remains the mirror author's attestation, because the13.1-GB original compressed archive was not independently downloaded. Selected images and metadata have retained hashes. Mirror train/eval partitions are not checkpoint-training holdouts.

The19 prospective start/goal observation pairs were retrieved before candidate outcomes. They come from19 distinct source episodes, in source order, with8 development,9 calibration and2 evaluation episodes. Future evaluation start/goal inputs are allowed context information; no evaluation future rollout or label is used to choose the method. The graph recipe excludes the union of all source pair-seed0 episodes at offsets25,50,100, beyond just these19 episodes.

## Native execution and established corrections

The source simulator uses relative two-dimensional actions, scale100, and published policy clipping to[-1,1]. Future model actions are inverse-normalized, clipped, then normalized again, matching what the simulator receives. Native success requires joint pusher/block positional error<20 and wrapped T-angle error<π/9. The inherited0.95 coverage attribute is not the active native termination rule. No threshold or physics was modified.

Rest-start initialization zeros the two agent-velocity components. The source full-history contact replay reconstructs the physics solver by replaying the executed event history. Pose-only state copying is insufficient. The pilot verifies bitwise-identical contact replay and native success arithmetic. CPU rendering differs slightly from the saved initial image: mean absolute difference0.380813 and maximum80 in uint8 units. This is a reproduction limitation, not silently corrected data.

CEM retains the source300 samples×30 iterations,30 elites, variance1, horizon5 packed action blocks of5 primitive actions. Every solve additionally scores its fitted mean:9,001 scored sequences. Best-candidate retention uses predicted scores only. The common shortlist contains16 distinct effective action sequences by the frozen selection rule. Corrected/uncertainty selectors use that shortlist; the separate L2 baseline has its own equally budgeted L2 search.

Later replans use up to3 real frames at stride5 and their2 intervening normalized executed action blocks, as in published NGC HistoryPolicy. Replanning occurs every25 executed actions, or execution stops at native success, up to200 actions. The initial context necessarily has one frame. Effective future actions and best retention distinguish this consolidated baseline from untouched published raw-action/fitted-mean runs. Differences must not be attributed to the NGC readout alone.

## Feasibility and limitations

The corrected [pilot](../../results/DAC1/04-physics-model-cem-pilot-corrected/probe.json) took11.627137 scientific CPU seconds for one full L2 search. It verified action consistency, native thresholds, full contact replay, three-frame history and batch/single encoder agreement (maximum difference5.96e-6). Native physics dependencies match the author pins: pygame2.6.1, pymunk7.3.0, shapely2.1.2. Python and some numerical-library versions differ; this is a CPU reproduction, not bitwise recovery of the author GPU evaluation.

All recorded source outcomes, graph provenance, new context results and resource limits are linked from the [evidence index](../../results/DAC1/README.md). The full5,000-node mutual 15/four-anchor graph is reconstructed from source observations, not recovered as the authors' exact stored artifact. Lossless packed float32 graph storage changes neither its nodes nor distances. Asynchronous transport uses one process/event loop; scientific numerical work remains one worker/thread.

## Published aggregate outcome audit

All54 released PushT outcome files match the author's provenance hashes, pair identities and2×offset budgets. They use the project checkpoint: at offset50, L2 has390/900 outcomes successful and NGC568/900; at offset 100, L2 has115/900 and NGC251/900. Each denominator is300 source pairs evaluated with3 planner seeds, not900 independent physical pairs. The official-checkpoint Table 2 percentages (offset 100:12.2% L2 and20.3% NGC) are a separate published result; corresponding full released official-checkpoint raw outcomes were not present in this archive. No checkpoint, method or offset results are pooled.

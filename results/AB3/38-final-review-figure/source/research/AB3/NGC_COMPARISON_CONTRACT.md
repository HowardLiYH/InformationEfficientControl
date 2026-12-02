# Conditional NGC comparison, fixed before NGC planning outcomes

Proceed only after a complete source-verified 5,000-node graph and within the global AB3 ledger. This is a newly reconstructed graph using the official checkpoint, not a recovered author graph or a full published-result reproduction. Preserve source node selection, mutual 15-neighbor links, component bridges, four anchors and the author's unchanged float32 cost implementation.

## Controlled comparison

Execute NGC with the **same B1-best action transformation, Gaussian CEM search, return rule, one-current-image interface, 300/30/30 budget, 25-step plan and 50-step episode** as the completed L2 B1-best arm. The only planner objective change is the source NGC terminal cost. All ten old pair/seed cells are fixed; compare each with its pinned L2 B1-best record. Verify identical first-iteration action draws at the shared initial state. Later search populations and visited states can differ because the objective differs.

The published main NGC protocol instead uses up to three executed-history frames at stride five and recorded clipped action blocks at replans. Its candidate scorer prepends executed actions and passes proposed candidate actions to the predictor; its policy clips deployed commands. Our controlled comparison uses AB2 effective candidate actions throughout and one-frame replans. The author's original-LeWM comparability branch also uses a current-image policy but does not include our best-retention/action-consistency changes. Consequently, label this **NGC cost in the consolidated B1-best controller**, not the complete author protocol. Improvement or degradation relative to our L2 arm isolates this controlled objective change, not all differences from the paper. Main-protocol history effects remain unmeasured.

For each solve retain all 9,000 samples and costs, final mean, selected sequence and predictions. Mean is scored once; the selected plan is re-queried once for a numerical audit without revising selection. Counts: 9,001 selection scores plus one audit score. Diagnostic replay uses the same five sequences (first three, mean, deployed), records both L2 and NGC predicted/actual costs, full-horizon distance and any-step success, and verifies the deployed state prefix. Objective-only evaluations of stored latents are counted separately from predictor calls. No simulator information chooses actions or graph edges.

NGC is discontinuous at some branch/anchor changes. Preserve recorded selection scores and separately report any re-query discrepancy; do not silently replace the selected plan. A large discrepancy triggers investigation with the retained query before claiming numerical comparability. Zero recorded pool residual does not establish global optimization or physical control reliability.

## Resource and optional cohort gate

One scientific worker/process and one numerical thread. Graph retrieval may use four asynchronous HTTP connections in one I/O event loop; this creates no parallel model or numerical workers. Source transport checks verify exact Content-Range, byte length and cached-byte equality. Maintain >=5 GiB free and record all scientific CPU, including access pilots, interrupted attempts and graph construction. No training or GPU.

Reserve up to 60 CPU seconds per NGC episode, accounting actual charges, and retain at least 100 seconds for closing analysis. After the ten-cell NGC comparison, apply the already frozen optional-pair gate (four cells × 160 seconds plus closing reserve). If those pairs are executed, run NGC on the same four new pair/seed cells only if an additional four × 60 seconds plus closing reserve fits. This selection is fixed before any new-pair outcome. No new case is added in response to success or failure. Report old and new cohorts separately.

No original methodological contribution follows automatically. The entry gate ends with evidence, attribution and one contribution-selection decision.

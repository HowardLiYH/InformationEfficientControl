# AB1 prospective development diagnostic contract

Date: 2026-12-02. Base `b43b2fcf7c94aebd08633f50233798f5df908283`. No outcome-driven pair selection. This contract is recorded before any model inference or simulator candidate evaluation.

## Principal and fallback gate

First seek exact NGC main-protocol Reacher checkpoint, original 5,000-node graph or reconstructible original rows, start/goal observations, physical states, action statistics and pinned runtime. No replacement graph, lossy image substitution or reduced CEM. The inspected release has no node cache/traces; a third-party converted dataset explicitly JPEG-reencodes images and does not establish equivalence. A complete original archive exceeds local storage. Execution requires resolution of these inputs.

If that gate fails, the **single fallback is published LeWM on TwoRoom**, using the official frozen checkpoint and its original L2 cost (not an NGC run with a weakened graph). Keep the original 224-pixel preprocessing, five blocks of five actions, 300 CEM samples, 30 iterations, 30 elites, action scaling, model weights and simulator dynamics. Runtime CPU port and any input adaptation must be explicitly recorded and checked; no silent reproduction claim. Acquire exact original observations by selective source access if possible. Lossy conversion alone does not meet unchanged-observation fidelity. Do not expand to another task if this fallback fails.

## Prospective subset and execution

For either task, use pair seed 0, offset 25, **first pair in file order (pair_id 0)**, planner seed 42. One initial solve is the bounded inference/planning pilot, not a complete closed-loop campaign or success-rate estimate. Select pair_id 1 only if the first succeeds technically and a prereported CPU projection leaves adequate reserve; no outcome-based replacement. Reacher pair0: episode27/start144. TwoRoom pair0: episode26/start50. No previously observed success/failure is used to select these pairs.

Run the unchanged complete CEM solve. Record all sampled candidate actions and predicted scores when storage permits; evaluate in the simulator the fixed subset **candidate indices 0,1,2,3 of iteration 0 plus the returned action sequence**, deduplicated only by identical actions. The optimizer return may be a refitted mean rather than a sampled candidate; evaluate it separately. Include its exact predicted terminal latent and score. The subset is intentionally small for development; never call its minimum the global optimum or all-pool minimum. A second solve/cost/seed is not automatic.

Record action coordinates before and after the source-defined inverse scaling/clipping. Replay identical initial states and candidate sequences independently. Report terminal and any-step success separately. Preserve original stopping semantics; the planned horizon is 25 physical steps. Check reproducibility of one replay and batching/numerical agreement without changing tolerances after outcomes.

## Measurements and interpretation

For every evaluated candidate: predicted and actual terminal latents, prediction norm, predicted latent score, realized latent score, physical error/success and actions; computational CPU/wall/peak-memory/disk. For NGC also direct/graph branch, exact float64-distance reference, four-anchor identities/gaps and local margin, observed crossings and roundoff differences. No NGC margin is invented for an L2 fallback.

Use existing AB-M2 finite-candidate comparison with physical cost normalized by a **fixed source-defined scale** (TwoRoom world width 224 px, Reacher 0.05-rad success threshold). Any retrospectively measured calibration envelope covers only the finite evaluated candidates, not a population certificate. Measure returned-score gap against evaluated candidates and, where available, all sampled predicted scores; it is not a global optimizer residual. Representation loss requires an ambiguity argument or an information-matched estimator test; a large prediction error alone cannot establish it. A branch change or failed sufficient margin alone is not evidence of meaningful physical harm.

## Budget and reproducibility

Additional 1,800 scientific CPU seconds; one worker/numerical thread, CPU only. Reserve every run, save exact run sources, failed runs, raw arrays, package versions and source/checkpoint/data hashes. Do not delete historical evidence. No full Reacher archive. No numeric inherited disk floor was found in the accepted phase; use an additional conservative **5 GiB free-space operational floor**, without lowering any existing reserve, and check before every large acquisition. Avoid duplicating archives and extracted data. Explicitly record setup access failures separately from scientific runs. Stop for scientific review after AB1; AB2–AB5 are roadmap only.

# Frozen AB4 experiment: offset 75 only

## Evidence and sample

AB4's independently aggregated released project-checkpoint outcomes: offset 50 NGC 900/900, offset 75 NGC 851/900. Published official-checkpoint Table 7 is a distinct source: 99.8% and 95.1%. This justifies a **small offset-75 diagnostic**, not a new performance-estimation campaign. No offset-50 or 200-episode offset-25 extension.

Use offset75/pair-seed0 source pairs **0, 2, 3, 4**, episodes **27, 82, 170, 218**, start steps **21, 12, 6, 2**, respectively, planner seed **42** for every arm. Selected by the preceding written first-four-new-episode rule, with no change after selection. One published project-checkpoint raw outcome file was inadvertently displayed during schema inspection after that rule was fixed; these cases are **outcome-independently selected, not fully blinded**. No local longer-offset outcome has been accessed. These are source-distribution cases, not certified checkpoint-training holdouts. Four physical pairs are the replication units; query counts and replans do not enlarge n.

All selected episodes are excluded from AB3's 5,000-node graph (union of source pair-seed0 evaluation episodes at all three offsets). Reuse the exact official checkpoint and AB3 graph; no additional node selection or rebuilding. Hashes and dataset provenance remain in AB3. The graph is our source-conforming reconstruction, not the recovered authors' graph.

## Controllers and native task

Run actual full episodes with **B1-best** and **NGC-B1-best** on each case. One current image plus goal image; no privileged state enters model, score, graph or action selection. Effective candidate transform is normalize(clip(inverse-normalize(a),−1,1)); actual physical actions use the same clip. Preserve AB2/AB3 CEM: Gaussian, 300 candidates ×30 iterations, 30 elites, variance scale1, horizon5 packed blocks of5 actions, no unused warm-start tail; seed42 reset per episode and persistent generator across replans. Score the final mean and preserve the lowest predicted score among it and 9,000 samples; ties prefer mean then earliest sample. Record one selected-plan audit without changing selection.

Native episode budget **150 physical steps** (2×75); execute a full 25-step plan or stop at first native success (strict Euclidean error <16 px), then replan. No weak B1-mean/B2 campaign. Identical initial candidate draws across arms are checked; later populations differ with objective and visited states.

## History protocol gate, fixed before outcomes

The published main protocol retains up to three **real executed-history frames at stride5**, with the two intervening clipped/normalized action blocks; its scorer prepends these to raw proposed candidates, and it returns the final fitted mean. This differs in history, candidate-action handling and return rule from our controlled arms.

If any one-frame **NGC-B1-best** episode fails, run the **full source published NGC protocol** from the original start for every such case in ascending source order, under a dedicated 600-CPU-s reserve; use the unchanged source HistoryPolicy/HistoryCostEvaluator where feasible. Also run history-conditioned effective-action best-retention on the same failed cells if the remaining reserve covers worst-case execution plus closing analysis. The latter is an attribution bridge, not the published protocol or a novel method. If only L2 fails and NGC succeeds, geometric NGC already resolves that binary failure; history execution is unnecessary to claim resolution by an existing baseline. If neither fails, do not spend reserve on extra episodes. No untested history correction may be declared ineffective. If resource/access/conformance prevents a needed check, label the residual **unresolved attribution**, not a contribution gap.

## Measurements

Preserve all candidate sequences/scores and returned/deployed predictions per solve. Replay fixed five diagnostic sequences: iteration0 candidates0–2, final mean, deployed plan. Independent simulator outcomes remain evaluator-only and cannot affect deployed choices. Replanning episodes are the principal outcome, not post-hoc candidate successes. Diagnostics continue all25 steps even after first hit; distinguish terminal score from any-step success.

Record full success/first-hit time, terminal/minimum Euclidean goal error, actual traveled center-path length (px), net progress/path length and source-trajectory path length as a descriptive reference (not an optimality guarantee), native collision/stall traces, predicted versus actual latent scores and errors, ranking/reversal against Euclidean and the authors' doorway-distance proxy, NGC anchor/branch changes, selection residual and fixed-pool coverage. The doorway proxy is not the exact native collision geometry or a certified shortest path; do not use it to alter success. Search coverage comprises 9,000 queried proposals, mean, uniqueness/effective-action diversity and the five replayed candidates, not certified global coverage.

## Resource accounting and stopping

AB3 measured search is approximately9.86 CPU s/L2 solve and12.33/NGC solve. Six replans each gives about133 CPU s per paired cell before setup/diagnostics; four pairs justify a700-CPU-s main allocation, with600 reserved for conditional history. Every run uses the serial AB4 wrapper, one thread, 5GiB reserve, explicit per-run CPU caps, global1,800 CPU-s limit including failures/imports/source extraction/analysis. Reserve at least100 for closing analysis. No GPU/training/original method. Shorter successful episodes do not authorize more cases.

After these fixed cases and necessary conditional checks, close the bounded attribution study. Select an original contribution only if a consequential mechanism survives all applicable established methods and targeted prior-art verification. No new architecture, optimizer, estimator or speculative branch is implemented. Commit/push evidence to private main and return for scientific review.

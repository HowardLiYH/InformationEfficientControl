# LGP1 actual matched results

Two prospective source episodes; native success by200 actions is primary. M<1 is native success; lower M is better. Every prespecified arm is included.

| Pair | Controller | Success | First hit | Steps | Terminal M | Minimum M | CPU s | Own-pool regret |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 21 | NGC-best | 0 | None | 200 | 5.778 | 5.703 | 132.14 | 0.170 |
| 21 | SE-rerank | 0 | None | 200 | 9.691 | 5.544 | 123.55 | 0.710 |
| 21 | SPO-rerank | 0 | None | 200 | 5.564 | 5.406 | 126.94 | 0.356 |
| 21 | SE-search | 0 | None | 200 | 321.941 | 8.483 | 142.88 | 40.174 |
| 21 | SPO-search | 0 | None | 200 | 280.625 | 3.004 | 127.54 | 35.947 |
| 22 | NGC-best | 0 | None | 200 | 4.135 | 1.472 | 123.85 | 0.573 |
| 22 | SE-rerank | 0 | None | 200 | 5.643 | 3.454 | 110.28 | 1.036 |
| 22 | SPO-rerank | 0 | None | 200 | 8.783 | 5.402 | 115.38 | 2.372 |
| 22 | SE-search | 0 | None | 200 | 333.909 | 6.727 | 135.70 | 41.892 |
| 22 | SPO-search | 0 | None | 200 | 7.483 | 6.034 | 141.38 | 1.917 |

Episode CPU includes diagnostics; reused initial searches are charged once in the ledger. Logical standalone search CPU and additional feature/head scoring are in summary.json. Own-policy pool regret is not a matched-state causal comparison.

## Scores on identical saved pools

| Pair | Score | Distinct pools | Physical regret | Sign accuracy | Spearman | Top3 mean regret | Native M RMSE |
|---:|---|---:|---:|---:|---:|---:|---:|
| 21 | NGC | 37 | 0.876 | 0.690 | 0.497 | 0.693 | n/a |
| 21 | SE | 37 | 16.975 | 0.470 | -0.057 | 16.356 | 52.453 |
| 21 | SPO | 37 | 16.740 | 0.518 | 0.046 | 16.245 | 52.159 |
| 22 | NGC | 38 | 0.756 | 0.673 | 0.442 | 0.432 | n/a |
| 22 | SE | 38 | 9.744 | 0.473 | -0.063 | 9.297 | 36.919 |
| 22 | SPO | 38 | 10.062 | 0.452 | -0.125 | 9.542 | 37.079 |

NGC is evaluated by physical choice/ranking, not unscaled NGC-versus-native RMSE. Native-M prediction errors are separate from latent transition error. Pools/candidates are dependent diagnostics.

## Common initial states: available candidates

| Pair | Controller | Generator | Best terminal M | Best trajectory M | Native-hit candidates | Selected terminal M |
|---:|---|---|---:|---:|---:|---:|
| 21 | NGC-best | NGC | 8.497 | 7.842 | 0 | 8.701 |
| 21 | SE-rerank | NGC | 8.497 | 7.842 | 0 | 8.638 |
| 21 | SPO-rerank | NGC | 8.497 | 7.842 | 0 | 8.701 |
| 21 | SE-search | SE | 10.461 | 8.044 | 0 | 10.810 |
| 21 | SPO-search | SPO | 4.393 | 4.393 | 0 | 4.532 |
| 22 | NGC-best | NGC | 5.535 | 5.328 | 0 | 6.145 |
| 22 | SE-rerank | NGC | 5.535 | 5.328 | 0 | 5.834 |
| 22 | SPO-rerank | NGC | 5.535 | 5.328 | 0 | 7.346 |
| 22 | SE-search | SE | 5.535 | 5.328 | 0 | 37.195 |
| 22 | SPO-search | SPO | 5.535 | 5.328 | 0 | 8.879 |

75 distinct replayed shortlists, 80 visited solves. Available physical outcomes refer only to16 shortlisted candidates, not every9001 model-scored plan. The three NGC-proposer initial pools are identical and are not three independent replicates.
Full record: `results/LGP1/08-final-matched-analysis/summary.json`.

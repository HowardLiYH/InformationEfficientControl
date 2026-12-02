# LGP2 actual matched outcomes

All prospectively fixed P0/P1/P2 cells. Lower native M is better; success requires M<1 at an executed step.

P1 prior-only diagnostics use the additive correction overlay; original records and the superseded initial analysis remain unchanged. Actual controller outcomes and16-candidate pools were unaffected. See [diagnostic correction](DIAGNOSTIC_CORRECTION.md).

| Pair | Controller | Success | First hit | Steps | Terminal M | Minimum M | Position error | Angle error | Pusher path | CPU s |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 23 | P0 | 0 | None | 200 | 12.536 | 7.322 | 250.722 | 2.512 | 2355.1 | 135.40 |
| 23 | P1 | 1 | 128 | 128 | 0.862 | 0.862 | 15.021 | 0.301 | 1855.6 | 103.94 |
| 23 | P2 | 0 | None | 200 | 9.103 | 7.339 | 182.067 | 2.695 | 1880.7 | 150.11 |
| 24 | P0 | 0 | None | 200 | 90.893 | 21.530 | 1817.861 | 0.321 | 3790.1 | 159.90 |
| 24 | P1 | 0 | None | 200 | 12.868 | 4.822 | 257.366 | 0.213 | 3694.7 | 136.17 |
| 24 | P2 | 1 | 36 | 36 | 0.918 | 0.918 | 11.488 | 0.321 | 723.5 | 31.27 |
| 25 | P0 | 0 | None | 200 | 8.731 | 6.457 | 174.620 | 2.837 | 1905.9 | 137.88 |
| 25 | P1 | 0 | None | 200 | 8.975 | 6.085 | 179.499 | 2.926 | 1776.1 | 141.87 |
| 25 | P2 | 0 | None | 200 | 9.029 | 6.263 | 180.581 | 2.803 | 998.9 | 150.40 |

CPU includes evaluator diagnostics. Resumed pair24 P1 includes its inherited complete query and continuation/reconstruction; interrupted unfinished-search and startup overhead are charged in the phase ledger, not all attributable to this episode column. P0 prior inference is diagnostic-only; deployable model-scoring budgets are matched per solve. No optimal-path efficiency claim.

## Common initial contexts

| Pair | Controller | Best available terminal M | Best trajectory M | Native-hit candidates | Selected terminal M | Prior-mean terminal M | Prior-mean trajectory M |
|---:|---|---:|---:|---:|---:|---:|---:|
| 23 | P0 | 7.322 | 7.287 | 0 | 8.074 | 8.804 | 8.804 |
| 23 | P1 | 6.803 | 6.803 | 0 | 6.803 | 8.804 | 8.804 |
| 23 | P2 | 8.514 | 7.458 | 0 | 8.580 | 8.804 | 8.804 |
| 24 | P0 | 17.419 | 17.419 | 0 | 41.072 | 6.334 | 6.334 |
| 24 | P1 | 3.144 | 3.144 | 0 | 6.660 | 6.334 | 6.334 |
| 24 | P2 | 4.341 | 2.092 | 0 | 4.423 | 6.334 | 6.334 |
| 25 | P0 | 7.200 | 6.270 | 0 | 7.919 | 9.407 | 9.407 |
| 25 | P1 | 7.588 | 6.085 | 0 | 7.588 | 9.407 | 9.407 |
| 25 | P2 | 7.649 | 6.263 | 0 | 7.649 | 9.407 | 9.407 |

Available candidates refer to the16-plan shortlist. The prior mean is an additional evaluator-only replay; it does not extend the deployed selection set. Later states differ between controllers.

## Later own-policy diagnostics

| Pair | Controller | Queries | Mean selected regret | Mean realized-NGC oracle regret | Shortlists with native hits | Prior-mean hit queries | Unselected available hits |
|---:|---|---:|---:|---:|---:|---:|---:|
| 23 | P0 | 8 | 0.797 | 0.541 | 0 | 0 | 0 |
| 23 | P1 | 6 | 0.407 | 0.399 | 2 | 1 | 1 |
| 23 | P2 | 8 | 0.098 | 0.049 | 0 | 0 | 0 |
| 24 | P0 | 8 | 11.209 | 11.253 | 0 | 0 | 0 |
| 24 | P1 | 8 | 2.899 | 1.375 | 0 | 0 | 0 |
| 24 | P2 | 2 | 1.246 | 0.041 | 1 | 0 | 0 |
| 25 | P0 | 8 | 0.394 | 0.390 | 0 | 0 | 0 |
| 25 | P1 | 8 | 0.230 | 0.306 | 0 | 0 | 0 |
| 25 | P2 | 8 | 0.247 | 0.282 | 0 | 0 | 0 |

These averages include the initial query and all later policy-dependent queries. They are descriptive, not matched-state causal comparisons. Realized-NGC selection is evaluator-only, with first-index tie handling; it is not an executed controller. Queries/candidates are dependent.
Full evidence: `results/LGP2/15-corrected-matched-analysis/summary.json` and `queries.json`.

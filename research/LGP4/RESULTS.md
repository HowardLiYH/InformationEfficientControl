# LGP4 actual matched outcomes

All prospectively fixed U/G/UU/UG cells. Lower native M is better; success requires M<1 at an executed step.

| Pair | Controller | Success | First hit | Steps | Terminal M | Minimum M | Position error | Angle error | Pusher path | CPU s |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 96 | U | 0 | None | 200 | 9.335 | 4.991 | 186.709 | 2.176 | 2228.0 | 159.90 |
| 96 | G | 0 | None | 200 | 8.274 | 6.615 | 148.003 | 2.888 | 2399.8 | 157.84 |
| 96 | UU | 0 | None | 200 | 8.831 | 4.788 | 176.614 | 2.002 | 1957.1 | 134.91 |
| 96 | UG | 0 | None | 200 | 8.120 | 5.116 | 116.067 | 2.834 | 2354.5 | 157.64 |
| 97 | U | 1 | 25 | 25 | 0.927 | 0.927 | 18.331 | 0.324 | 381.6 | 15.95 |
| 97 | G | 1 | 25 | 25 | 0.876 | 0.876 | 17.514 | 0.254 | 382.4 | 16.21 |
| 97 | UU | 1 | 24 | 24 | 0.727 | 0.727 | 7.872 | 0.254 | 331.1 | 15.03 |
| 97 | UG | 1 | 23 | 23 | 0.884 | 0.884 | 17.685 | 0.261 | 314.7 | 15.48 |

CPU includes evaluator diagnostics. U/UU prior inference is diagnostic-only; deployable model-scoring budgets are matched per solve. No optimal-path efficiency claim.

## Common initial contexts

| Pair | Controller | Best available terminal M | Best trajectory M | Native-hit candidates | Selected terminal M | Prior-mean terminal M | Prior-mean trajectory M |
|---:|---|---:|---:|---:|---:|---:|---:|
| 96 | U | 7.023 | 6.516 | 0 | 7.023 | 8.260 | 8.138 |
| 96 | G | 6.656 | 6.402 | 0 | 6.916 | 8.260 | 8.138 |
| 96 | UU | 6.879 | 6.618 | 0 | 6.952 | 8.260 | 8.138 |
| 96 | UG | 7.072 | 6.240 | 0 | 7.072 | 8.260 | 8.138 |
| 97 | U | 0.823 | 0.823 | 5 | 0.927 | 4.720 | 4.720 |
| 97 | G | 0.876 | 0.876 | 4 | 0.876 | 4.720 | 4.720 |
| 97 | UU | 0.679 | 0.679 | 5 | 0.869 | 4.720 | 4.720 |
| 97 | UG | 0.632 | 0.603 | 7 | 0.758 | 4.720 | 4.720 |

Available candidates refer to the16-plan shortlist. The prior mean is an additional evaluator-only replay; it does not extend the deployed selection set. Later states differ between controllers.

## Later own-policy diagnostics

| Pair | Controller | Queries | Mean selected regret | Mean realized-NGC oracle regret | Shortlists with native hits | Prior-mean hit queries | Unselected available hits |
|---:|---|---:|---:|---:|---:|---:|---:|
| 96 | U | 8 | 1.067 | 0.643 | 0 | 0 | 0 |
| 96 | G | 8 | 0.448 | 0.467 | 0 | 0 | 0 |
| 96 | UU | 8 | 0.862 | 0.864 | 0 | 0 | 0 |
| 96 | UG | 8 | 1.101 | 1.376 | 0 | 0 | 0 |
| 97 | U | 1 | 0.105 | 0.464 | 1 | 0 | 0 |
| 97 | G | 1 | 0.000 | 0.191 | 1 | 0 | 0 |
| 97 | UU | 1 | 0.191 | 0.738 | 1 | 0 | 0 |
| 97 | UG | 1 | 0.126 | 0.143 | 1 | 0 | 0 |

These averages include the initial query and all later policy-dependent queries. They are descriptive, not matched-state causal comparisons. Realized-NGC selection is evaluator-only, with first-index tie handling; it is not an executed controller. Queries/candidates are dependent.
Full evidence: `results/LGP4/06-matched-analysis/summary.json` and `queries.json`.

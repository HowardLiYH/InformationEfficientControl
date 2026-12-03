# LGP5 complete matched outcomes

Native terminal margin is smaller-is-better. Native success uses the original strict M<1 rule. The initial-query rows are fixed 25-action counterfactual replays, not full-episode controller outcomes. Two seed cells share each source episode.

## Prospective initial queries

| Pair / seed cell | U | G | UU | UG | Adaptive | Protected allocation oracle |
|---|---:|---:|---:|---:|---:|---:|
| 34 / 0 | 4.537073 | 4.368675 | 4.987163 | 4.385461 | 4.416892 | 4.303012 |
| 34 / 1 | 5.081762 | 4.120565 | 4.987163 | 4.987163 | 4.976274 | 4.618142 |
| 35 / 0 | 8.857502 | 8.775420 | 8.815647 | 8.815647 | 8.859886 | 8.815647 |
| 35 / 1 | 8.857332 | 8.861326 | 8.815647 | 8.824457 | 8.833045 | 8.824457 |
| 98 / 0 | 0.828383 | 0.827286 | 0.718502 | 0.706849 | 0.940826 | 0.706849 |
| 98 / 1 | 0.728786 | 0.778953 | 0.718502 | 0.749540 | 0.826103 | 0.749540 |
| 99 / 0 | 6.214089 | 6.231808 | 6.393730 | 6.405682 | 6.253203 | 6.252031 |
| 99 / 1 | 6.151303 | 6.175336 | 6.393730 | 6.393730 | 6.211147 | 6.014803 |

## Four-episode descriptive aggregates

| Method | Mean terminal margin | Query hits / 8 dependent cells | Mean inspected selection regret |
|---|---:|---:|---:|
| U | 5.157029 | 2/8 | 0.101775 |
| G | 5.017421 | 2/8 | 0.060718 |
| UU | 5.228761 | 2/8 | 0.305397 |
| UG | 5.158566 | 2/8 | 0.199033 |
| A | 5.164672 | 2/8 | 0.257531 |
| current_best | 5.060299 | 2/8 | 0.184260 |
| progress | 5.159133 | 2/8 | 0.251992 |
| static | 5.164672 | 2/8 | 0.257531 |
| allocation_oracle | 5.035560 | 2/8 | 0.196376 |
| all_bank_oracle | 4.958611 | 2/8 | 0.080515 |

The oracle rows use evaluator-only physical outcomes; they are not deployable controllers. The protected oracle ranges over AU/AG/UG; the all-bank oracle also includes U/G/UU. Candidate coverage is restricted to 16 inspected plans per output, not every searched plan.

## Actual closed-loop cell: pair98, seed cell0

| Controller | Native success | First hit | Terminal / minimum M | Position error | Angular error (rad) | Pusher path | CPU seconds |
|---|---|---:|---:|---:|---:|---:|---:|
| U | True | 25 | 0.828383 / 0.828383 | 16.567658 | 0.064405 | 328.955786 | 13.246773 |
| G | True | 25 | 0.827286 / 0.827286 | 16.545726 | 0.025181 | 341.180851 | 13.273662 |
| UU | True | 25 | 0.718502 / 0.718502 | 14.370038 | 0.060495 | 328.724943 | 13.380457 |
| UG | True | 25 | 0.706849 / 0.706849 | 14.136974 | 0.013491 | 331.139889 | 13.571351 |
| A | True | 25 | 0.940826 / 0.940826 | 18.816517 | 0.073028 | 327.838743 | 13.528487 |

All five episodes finish at the first 25-action block. This is actual controller execution, but supplies no later replanning/history comparison and cannot estimate a population success advantage. Each controller scores exactly9001 deployment sequences; prior and allocation overhead are reported separately.

## Evidence

Exact cells, depth curves and transitions: results/LGP5/13-matched-analysis. Realized-score diagnostics: run14. This generated table and final corrected accounting: run16. All development/calibration rows remain in the machine-readable evidence; no row was excluded after observing outcomes.

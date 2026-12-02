# AB2 residual failure analysis

**A concrete remaining failure is loss of already discovered good action sequences when the planner returns its fitted mean.** This survives exact action consistency and bounded sampling. It is an established optimizer issue, not evidence that the latent representation lacks control information. Other readout and prediction limitations also remain, so correcting this one component is not proved to solve every case.

## What the interventions establish

| Component | Evidence | Warranted conclusion / limit |
|---|---|---|
| Action interface | Same B0 sequences have mean latent error 16.1046 raw versus 4.0018 effective; source conversion independently matches bitwise | Large extrapolative command mismatch is real. B1's changes concern scoring and indirectly alter search; they do not guarantee better physical decisions. |
| Optimization / plan return | B1 and bounded B2 both contain successful saved candidates but return failing means; original-CEM means reconstruct exactly from last elites | A feasible, already evaluated alternative was discarded. This is a specific decision-selection defect, not a missing-representation proof. |
| Latent prediction | Bounded B2 still has nonzero errors; better predicted candidates can have worse realized scores/performance | Interface correction does not make the frozen predictor exact or eliminate model exploitation. |
| Readout calibration | Realized squared latent distances can rank a physically worse terminal state ahead of a better one; 27/30 calibrated envelopes remain vacuous | Units and a scalar fit do not supply the required physical ordering or uniform certificate. This matches existing NGC motivation. |
| Representation ambiguity | No equal-representation/different-control-demand construction, belief sufficiency test or matched decoder identification was performed | Unestablished. Neither prediction error nor a non-isometric latent metric implies information loss. |
| NGC branch/anchor instability | No verified graph/checkpoint pairing executed | Untested in AB2. The AB0 synthetic counterexample is not promoted to a practical NGC failure. |

## Exact saved-candidate witnesses

All witness selection is post hoc and based solely on each solve's stored predicted costs, with the tie rule fixed before replay. No new CEM search, hyperparameter tuning or counterfactual closed-loop controller was executed.

| Context | Returned mean: predicted cost / terminal px | Stored minimum: predicted cost / terminal px | Physical meaning |
|---|---|---|---|
| Development pair 0/seed 42, B1 initial solve |334.3745 /57.1304|24.0956 /1.9096|Saved iteration 2/candidate 202 succeeds at step 21; returned plan never succeeds. |
| Prospective pair 3/seed 42, B2 second solve |242.8512 /52.2778|45.8069 /3.7123|Saved iteration 0/candidate 120 succeeds 15 steps after replan, within the existing episode's remaining 25 steps. |
| Prospective pair 3/seed 43, B2 second solve |242.7383 /52.1005|95.4452 /2.6535|Saved iteration 1/candidate 81 succeeds 12 steps after replan; returned mean fails. |

The two B2 witnesses have **zero saturated action coordinates**. The same initial state and goal are replayed, and both predicted and actual latent costs favor the saved candidate. For seed 42 the realized scores are 81.7741 (saved) versus 296.7610 (returned); for seed 43 they are 34.5342 versus 296.7136. Thus neither mismatched actuator commands nor a readout preference for the returned plan is needed to explain those particular choices. A successful alternative already existed in the search record. This does not prove global optimization or characterize the geometry of every elite mode.

For B1 and B2, saved-minimum sequences succeed while the mean never succeeds in 1/12 and 4/16 solve contexts, respectively. Contexts come from the original controller's visited states and are not independent trials. In initial-horizon replays only, saved minima succeed 9/10 for B1 and 6/10 for B2 versus 8/10 and 4/10 returned means. **These are not full-episode success rates for a best-retention controller.** No such controller was run.

The reverse evidence is also retained. At development pair 0/seed 43, B2's second solve has predicted costs 276.2788 (saved minimum) versus 276.3965 (returned). Physical distances are 58.7263 versus 43.1634, and actual latent costs 328.5283 versus 313.4165. Better predicted score is physically worse; both fail. Across all B2 solve contexts, the saved minimum has a larger terminal distance in 5/16. Pure optimization improvement therefore has no universal physical-improvement implication.

## Why a latent readout issue remains distinct

On development pair 0/seed 42, common candidate `fixed-gaussian-2` has realized latent cost 295.6151 and physical distance 38.9310px; B0's returned candidate has realized latent cost 476.1153 but is physically closer at 18.0253px. These are **actual encoded terminal images**, so this pairwise readout reversal persists if prediction were exact. Both miss the 16px threshold; it is a distance-order witness, not a success-versus-failure witness. A positive affine calibration cannot reverse this ordering.

This shows that squared latent distance is not a globally faithful physical-distance readout on the sampled set. It does not show two states have the same representation or prove no downstream readout could succeed. NGC already addresses non-Euclidean latent geometry and reports strong official-checkpoint TwoRoom results. The present study has not shown a limitation surviving that comparator.

## Prior-art consequence and next scientific question

Pinneri et al., [CoRL 2020 §3.3, Algorithm 1 line25 and AppendixE.3](https://proceedings.mlr.press/v155/pinneri21a/pinneri21a.pdf), explicitly separates executing a best sampled trajectory from executing the fitted mean. Its bounded/clipped search and elite retention are established. Therefore the immediate defect cannot support a claim to invent best-candidate retention, clipping, or another encoder.

The narrow follow-up question is **whether decision failures remain after established best-candidate preservation is applied under the verified action interface**. That is the first baseline-consolidation gate for any AB3 formulation. A source-verified NGC comparison remains necessary before attributing a surviving readout problem to an unmet scientific need. The evidence does not yet justify original method development, a new architecture, or a transfer of linear-system guarantees. Keep latent decision reliability as the single research program; propose only the component-specific follow-up for scientific review.

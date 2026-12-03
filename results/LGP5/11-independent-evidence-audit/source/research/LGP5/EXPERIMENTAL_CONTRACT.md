# LGP5 prospective contract

Status: fixed before LGP5 model/simulator outcomes. Accepted base8719cbb0151cd0f2786acbc0ea4c1c50b8988871. This is an attributed allocation experiment, not a claim of a novel optimizer or theorem.

## Question and evidence unit

Can image/history and search statistics predict the *marginal native physical value* of additional computation under an imperfect frozen world model? The physical label is the published native margin M=max(position-state error/20, wrapped angular error/(pi/9)); native success is strictly M<1. Do not alter physics, native thresholds or offset100/200-action task. Terminal margin, minimum margin and first hit are separate outcomes; no invented success penalty.

Twelve new source episodes: pairs26–35,98,99, ascending IDs without outcomes. Six development(26–31), two calibration(32,33), four prospective evaluation(34,35,98,99). All source episodes are graph-excluded. Seeds142,143. Four independent streams U142,U143,G142,G143 at each initial context. Two paired seed assignments swap U/G seeds and use the other U for UU. These are dependent repeated measurements, **not24 independent episodes**. Exact IDs/assignments in SPLIT.json. Earlier94–97 are historical development only. Source episodes26–35 fall in published PRISM fitting range;98,99 in validation/checkpoint-selection range. None is a certified checkpoint-training holdout. Mirror split is not our research split.

The planned scale is48 complete30-iteration search streams,24 matched initial-context seed cells and one complete five-controller full-episode cell(pair98, first seed assignment). The single full-episode cell cannot estimate a population success advantage. Broad matched-context mechanistic evidence is the principal deliverable. Replays are not substitutes for actual closed-loop outcomes.

## Matched searches and exact accounting

Frozen LeWM, PRISM mean prior, NGC graph/objective, effective-action map, best retention and executed history. Full U/G:30×300 samples +1 final mean =9001 sequence scores. UU/UG: first start15×300+mean; second14×300+299+mean =9001. Starts maintain separate means, standard deviations, elites and RNG. Source recurrence: candidate0=currentmean, top30, sample standard deviation(correction1).

Adaptive A: protect five300-sample iterations on **both** U/G; compute deployable signals without model calls. Either continue U to25 and leaveG5, or U5/G25, or U15/G15. The long25th iteration has299 samples; equal allocation uses299 on second15th iteration. Two final means are scored once at completion. Every choice totals8999 samples+2means=9001, including exploration. Retain best predicted NGC candidate across both starts, never physical outcomes. Prior inference and allocation overhead are additional compute and reported.

For counterfactuals, full streams are shared as exact prefixes. At15/25, independently branch the actual299-sample Torch call from saved RNG/mean/std; do not truncate a300 batch. Score final means at depths5,10,15,20,25,30 plus branch means. Every diagnostic scoring call is charged offline; intermediate diagnostic means never inform deployed allocation. Branch endpoints do not advance the original stream RNG. Reconstruct exact prefixes for U/G/UU/UG and both directional allocations. No importance-sampling or i.i.d.-candidate claim.

## Counterfactual labels and signals

Let P be the shared3000-sample protected pool, a_N(P)=argmin predictedNGC, and J(a)=native terminal margin of independent25-action replay. For allocation b in {U25/G5,U5/G25,U15/G15}, Δ_b=J(a_N(P))−J(a_N(P∪additional_b∪finalmeans_b)). This is evaluator-only realized marginal physical value, possibly negative. Compare with current best physical proposal and predicted-score gain. Oracle over the three **NGC-selected allocation outputs** measures allocation headroom; oracle over inspected physical candidates measures ranking headroom. Neither is a deployed method or upper bound over all possible plans.

Five predeclared scalar signal differences(G versusU, exact signs in code): current predicted best, improvement fromiteration1to5, average log covariance standard-deviation contraction, effective-action elite diversity, selected candidate agreement with frozen prior mean. Fit only an allocation preference; do not change any candidate score. At initial contexts no executed transition is available, so observable residual is unavailable. Do not encode that absence as a measured zero. Preserve later observed prediction errors as diagnostics; this phase does not learn a residual-conditioned allocator from unobserved initial residuals.

Ridge predicts y=J(U25/G5)−J(U5/G25), positive favoringG. Feature standardization fitted on six development episodes. λ∈{1,10,100}, selected by leave-one-source-episode-out prediction error; equal episode weight, two seeds per episode. Fit using development only. Calibrate abstention threshold τ∈{0,.25,.5,1}×development target RMS; |prediction|≤τ returnsUG15/15. Choose lowest average calibration terminal margin, ties prefer largerτ. This is empirical threshold selection, **not an uncertainty/coverage certificate**. Freeze fitted artifact before accessing new evaluation outcomes. No efficacy gate. Additional cached references: choose current predicted best arm; choose recent predicted-progress arm; choose best static directional allocation from development. These are simple established allocation heuristics, not claimed reproductions of Bayesian metareasoning.

## Outcomes and safeguards

Inspect16 unique effective plans per matched output, selected by fixed predicted-cost shortlist rule (eight best samples, final means, early samples); include selected plan. Independent replay of union deduplicates computation only. Report physical candidate coverage/hit counts, selected and best-available margin, selection regret, realized latent/NGC error, per-streamdepth5/10/15/20/25/30 curves, seed sensitivity and counterfactual allocation regret. Coverage is of the inspected pool, not all9001 candidates. Evaluator physical labels cannot enter search/selection. Candidate queries and paired seeds are clustered by source episode.

Then execute U/G/UU/UG/A at pair98/seed cell0, all200-action budgets or native success. Later contexts are policy-dependent, distinguish from initial matched comparison. Keep current prior immutable. Record executed state/action prefixes and native flags; replay equivalence must pass.

## Resources, correctness and stopping

Maximum1800 scientific CPU seconds, serial worker, one numerical thread,≥5GiB storage. LGP4 worst full episode about160CPU; five-arm worst about800.48 streams estimated~600–800CPU, selective input access/fitting/audits about100, leaving narrow headroom. Reserve at least~800 for full cell where measured runtime permits. Freeze all cases now; technical resource exhaustion may truncate only in fixed order, never by observed efficacy. Charge failed runs too. No additional experiments merely because budget remains. Use source snapshots and resource ledger each run; storage process-group guard. Independent recurrence, budget, native geometry, selection, split and immutable-history checks required. Return for scientific review after completed bounded work or exact execution blocker.

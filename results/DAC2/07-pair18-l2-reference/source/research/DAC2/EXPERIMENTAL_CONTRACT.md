# DAC2 prospective contract — actual fitting and native-goal evaluation

Accepted DAC1: `a82e981159e5e5e94bcf3ed236f8b135b30b32b0`. This separately authorized study preserves the failed DAC1 gate. No replacement oracle gate is imposed. Freeze this document before new simulator outcomes; freeze fitted coefficients and radii in Git before evaluation.

## Fixed method and source information

Reuse DAC1's frozen official PushT encoder/predictor, source simulator, action statistics, full 5,000-node mutual-15/four-anchor graph, complete contact replay and published executed history. Preserve offset100, native200-step budget, horizon5 blocks×5 primitive actions, CEM300×30/30 elites, variance1, planner seed42, effective action consistency and all-iteration best retention including the scored final mean. Shortlist construction is unchanged:8 distinct global best samples, final mean if distinct, then iteration0 samples until16 distinct effective plans. No world-model or graph retraining/reconstruction.

Import `scripts/dac1/calibration.py` unchanged:28 deployable features, development-only standardization, ridge penalty1; pointwise29 parameters including intercept, relative28 parameters with within-context centering. Preserve inverse-Gram scales, floor1 for nonself pairs, and zero self radius. The target remains realized encoded-outcome NGC cost minus predicted NGC cost; no native-goal margin or privileged physical feature is a fitting target or deployment input. Pointwise upper-score and relative minimax-regret rules are unchanged. Stable ties follow existing code, with the source raw-best mean tie convention retained for uncorrected NGC.

## Episodes and freezing

Development: the8 existing DAC1 contexts (pair0–7); reuse exactly their saved features, costs and labels. Calibration: fixed reserved pair8–16;9 distinct source episodes. Evaluation: fixed untouched pair17 (source episode3428, start25) and pair18 (episode4454, start2), in that order. The source split is DAC1 `SPLIT.json`; no reassignment or additional pairs in this bounded study. Goal/source inputs already retrieved in DAC1 are not future outcomes or certified checkpoint-training holdouts.

Fit coefficients using development only. Calibrate using one maximum normalized residual per calibration context, across16 candidates or all240 ordered nonself differences. Nine calibration scores yield the ninth order statistic (maximum) for the nominal90% construction. Preserve coefficients, mean/scale, precision matrices, q values, source hashes and effective sample size before evaluation. No evaluation tuning or selecting a new method/target after outcomes.

## Primary and secondary endpoints

Primary: actual closed-loop native success by200 primitive actions, stopping at first hit. The native condition is joint pusher/block position error p<20 pixels AND wrapped T-angle error a<π/9. Define evaluator-only M=max(p/20,a/(π/9)); M<1 is exactly the same strict condition. Record terminal M and minimum M over the actual trajectory (including initial state) separately, terminal p/a, first-hit time, steps and CPU. If an initial state already satisfies native success, report time0; do not modify the success condition.

Published workload proxy is secondary; it is not zero at every exact image goal. Also retain selected25-step prediction error, realized latent regret, ranking/sign accuracy and top3 elite regret. Diagnostic plans run all25 steps even if an intermediate hit occurs; record terminal and minimum margin, first-hit and any-hit separately. A deployed controller stops on its first hit. Terminal25-step candidate scores must not be conflated with its earlier deployed hit state.

## Matched controllers and later contexts

Execute four principal selectors on each evaluation pair: uncorrected NGC-best, pointwise correction, pointwise upper-score, and relative-regret. Each uses the same NGC proposer/shortlist rule, information access and fixed fitting/calibration data; it replans at its own visited states. No evaluator output enters action selection. Save the deployed index before future candidate replays are accessed.

At every visited replan0–7 (steps0,25,...175 unless native success terminates), preserve all16 evaluator-only physical candidate replays. Thus later contexts are specified prospectively, not chosen by observed failures. On every common pool compare predicted-NGC, realized-NGC oracle and minimum-terminal-M oracle; separately retain the minimum-trajectory-M oracle. These oracle choices are diagnostics, never deployed controllers. Candidate plans/replans are dependent observations, not independent replications; the two source episodes are the evaluation units.

All four methods are also rescored on each observed common pool for matched query-level diagnostics, including their selected latent/native outcomes, ranking and coverage. This does not substitute for their own closed-loop episodes. Initial searches may be shared by exact planner-input hash with saved/restored CEM RNG state, as already implemented; report both actual new scoring sequences and standalone logical9,001 sequences per solve. Each controller still physically executes and replans independently. Full contact replay must match the actually executed selected prefix bitwise.

After both complete four-method cells, run the separate L2-best controller on pair17 then18 only if the complete two-episode worst-case budget fits. It uses its own equally budgeted L2 search and the same action/history/retention/native-goal contract. No weaker principal comparison or post-hoc method omission funds L2. No additional evaluation contexts are selected.

## Uncertainty interpretation and resource allocation

Report pointwise simultaneous context coverage and relative all-pair context coverage separately from selected-plan/selected-row coverage. Describe q as a normalized error radius, not a posterior standard deviation. Conditional90% coverage requires exchangeable calibration and fresh contexts with a frozen entire proposer/model/label map; neither deterministic source-order splitting, pretrained checkpoint overlap nor selector-induced closed-loop shifts verifies this premise. No certified safety, repeated-replan or selected-plan population guarantee is claimed. Regret bounds refer to realized NGC costs, not M or success.

New maximum1,800 scientific CPU seconds, one worker and numerical thread, at least5GiB free storage. Preallocate up to180s calibration queries,10s fitting,45s initial evaluation queries, up to700s per complete principal cell and80s closing/verification; actual unused reservations are available to the complete L2 reference pair. These are ceilings/projections, not mandatory expenditures. DAC1 measured about13–14s per initial full solve; budget later solves conservatively at22s plus replay/recording overhead. No extra exploratory campaign consumes principal-comparison budget. Every scientific import/failure/run is charged; runtime hard limits and per-run snapshots are retained. No GPU, paid resources, architecture changes or new world-model training. Stop for scientific review after results and authorized private-main commit/push.

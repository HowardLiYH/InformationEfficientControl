# LGP1 fitted method and verification

This is established SPO+ versus squared-error linear fitting, and an adaptation of search-integrated scoring informed by TRM. No novel algorithm/theorem or faithful TRM reproduction is claimed. DAC3 remains a separate concluded formulation.

## Mathematical specialization

For a fixed K-candidate pool, c,s∈R^K are true terminal native margins and predicted scores. Let i*=argmin c and i_hat=argmin s with deterministic ties. The feasible decisions are simplex vertices e_i; minimizing cᵀw over their convex hull selects a minimum-cost vertex. Substituting this set into Elmachtoub–Grigas's support-function definition gives

\[
L_+(s,c)=\max_j(c_j-2s_j)+2s_{i^*}-c_{i^*}.
\]

Choosing j=i_hat inside the maximum gives L_+≥c_i_hat−c_i*−2(s_i_hat−s_i*)≥c_i_hat−c_i*, because s_i_hat≤s_i*. It is a maximum of affine functions of s. These are **standard consequences**, not original propositions. They concern a realized finite pool, not optimal long-horizon policy regret. The general paper's Fisher-consistency assumptions are not established for our data/model class.

The source's oracle subgradient is2(e_i*−e_j), j=argmin(2s−c). Independent vertex-oracle arithmetic and central differences agree on120 fixtures (maximum difference6.09e−10); a separately solved small dual has an absolute primal–dual gap below1e−14. The original Julia package was **inspected, not executed**. Our constrained solver differs from its SGD implementation while optimizing the same attributed loss. [Audit evidence](../../results/LGP1/01-spo-reference-audit/audit.json).

## Actual fit

143 distinct pools,2,288 replay labels and21 historical source episodes;28 unchanged features. Folds use pair modulo3, with all normalization refitted within each training fold and equal episode weights. Both losses select λ=1 from{.01,.1,1}. Development selection regret: SE0.4921, SPO+0.7442. These are tuning-set results, not independent evaluation. All grid/fold outcomes and optimizer records are preserved in [fit.json](../../results/LGP1/02-grouped-head-fitting/fit.json). No adverse fitting result gates the planned episodes.

The native-M scale and intercept are restored for reporting. The SPO+ intercept is chosen by training mean residual; it cannot affect choices. This capacity-matched comparison does not isolate the loss from DAC3 retrospectively: the data, weighting/normalization and validation procedure differ from DAC3. Within LGP1 those choices are matched.

## Search semantics

Fixed training normalization gives a single score function across candidate sets and all CEM iterations. No online z-scoring, hybrid weight, learned uncertainty, physical state input or replay-based selection. The mean is separately scored; global best retention preserves the source's mean-preferred tie handling. Effective-action duplicates keep the lower search score, important because the unchanged feature map includes raw-command clipping frequency. This metadata dependence is an inherited modeling limitation; it is not silently removed or called physically invariant.

The old pair19 audit exactly reproduces all9,000 source CEM actions/scores, final mean/score and RNG state, plus shortlist predictions and best choice. Independent head arithmetic agrees within1.78e−15. Actual model calls through both integrated score branches also agree within1.78e−15. Changing model batch size produces a maximum feature difference9.55e−5; this is retained as floating-point behavior, not hidden as bitwise equality. [Runtime audit](../../results/LGP1/03-old-context-runtime-audit/audit.json) · [score bridge](../../results/LGP1/04-integrated-score-audit/audit.json).

Raw search features are additionally recorded for diagnosis in NGC-proposer arms. Their feature-extraction time is diagnostic overhead, not required NGC deployment computation. Integrated arms need those features. Logical/new model scores, deployed head scores and diagnostic head scores are counted separately. Physical coverage is observable only for the16 replayed plans, not all search samples. The two new episodes remain outside fitting and graph construction but are not certified checkpoint-training holdouts.

# Residual failure attribution and mathematical status

## What the controlled intervention establishes

At offset 75, B1-best fails on pairs3 and4 after 150 physical steps. Keeping its model, observations, effective action transformation, retention, horizon and CEM budget fixed while substituting the existing NGC readout succeeds on both. NGC-B1-best also succeeds on pairs0 and2. Thus an established geometric readout is sufficient to resolve **every binary failure tested here**. This is a controlled within-case result, not a population theorem or proof that any particular sampled ranking reversal caused a complete episode failure.

The failure traces show B1-best wandering near the doorway on pair3 and moving toward the lower boundary on pair4. NGC's path on pair3 remains circuitous:72 steps,435.98 px traveled, versus the source trajectory's first native hit at 70 steps/433.70 px. The source trajectory is not optimal. These observations do not establish a scientifically consequential efficiency gap surviving all established protocols. No ad hoc inefficiency threshold was introduced after outcomes.

## Fixed-query evidence beyond success

The five queries per solve are iteration0 candidates0–2, the fitted mean and the deployed sequence. They are dependent, method- and state-conditioned diagnostics, not independent replications or exhaustive physical search. Diagrams and raw trajectories distinguish full25-step replay endpoints from the controller's first-hit stopping time.

| Diagnostic across each method's visited states | B1-best | NGC-B1-best |
|---|---:|---:|
| Actual planning solves |16|7|
| Solves with selected prediction-versus-realized ranking reversal |9|5|
| Solves with selected realized-cost versus Euclidean-distance reversal |11|2|
| Solves with selected realized-cost versus doorway-proxy reversal |11|0|
| Deployed25-step replay fails while one of the other four replayed queries succeeds |0|0|
| NGC diagnostic branch changes, predicted to realized |0/80|2/35|
| NGC diagnostic anchor-set changes |68/80|30/35|
| Existing sufficient local-radius condition passes |0/80|0/35|
| NGC cost change exceeds latent-error norm |21/80|5/35|

NGC geometry on B1-generated queries is evaluator-only analysis; B1 still deploys L2 scores. Denominators describe different visited-state distributions and cannot establish a between-method statistical rate comparison. A zero count of successful alternative queries is limited by five-query coverage, not evidence that no successful action exists. Each solve has9,001 distinct proposed and effective sequences, but only the fixed five are physically replayed. All23 retained choices attain the recorded pool minimum; global optimization remains untested.

## Meaning of the mathematics

For a fixed goal let \(\widehat c_i=C(\widehat z_i,g)\) denote predicted score, \(c_i=C(z_i,g)\) realized latent score, and \(d_i\) the separately measured physical terminal distance for candidate \(i\). A prediction-ranking reversal compares the signs of \(\widehat c_i-\widehat c_j\) and \(c_i-c_j\). A readout-ranking reversal compares \(c_i-c_j\) with \(d_i-d_j\). These comparisons separate two descriptive discrepancies; neither alone establishes causal episode failure.

The established finite-candidate regret comparison requires a valid common-scale physical calibration error and uniform query-error bound. AB4 has retrospective errors on five queries, not those prospective uniform premises. Therefore it does not convert small average latent error into physical reliability or calibrated uncertainty. Zero pool optimization residual removes only the recorded-pool return error.

For NGC the reused local theorem additionally needs the prediction error to remain within the branch/anchor margin radius. None of the 35 NGC-controller diagnostic queries meets that sufficient condition. Its failure does not imply that the actual score must be unstable, or that the controller must fail. The observed score changes exceeding latent-error norm are consistent with the previously established absence of global 1-Lipschitz regularity; all four NGC episodes still succeed. No new certificate, theorem or discontinuity mechanism is introduced. See [mathematical provenance](../../literature/MATHEMATICAL_PROVENANCE.md).

## Surviving uncertainties

| Possible mechanism | Evidence status | Scientific conclusion |
|---|---|---|
| Action-interface mismatch / loss of best sampled plan | Independently checked and consolidated | No remaining implementation defect established on this audit |
| Terminal-readout geometry | Controlled NGC intervention resolves both binary failures | Existing method suffices on these cases; no new readout justified |
| Latent prediction error | Nonzero errors and ranking reversals observed | Some decisions differ from realized latent ordering; no demonstrated unresolved native-success need |
| Planning-query uncertainty | No calibrated estimator or repeated population coverage | Unresolved as a general research issue; not a locally established contribution gap |
| Representation ambiguity | No matched-observation/different-required-control witness | Not demonstrated; do not infer lost state information from score/prediction failures |
| Global search coverage | Only9,001 model-scored sequences and five physical replays per solve | Not certified; no new optimizer justified |
| History and full published protocol | Source mechanics audited; no history-aware model episode run | Conditional trigger not met because all NGC episodes succeed. History benefit and efficiency effects remain unmeasured; no claim of full-protocol equivalence or ineffectiveness |

The doorway proxy is a published descriptive metric, not exactly the native collision geometry. Native success remains strict16px Euclidean error, and no physical state or retrospective outcome selects deployed actions. There is no justified original mechanism to implement from this bounded evidence.

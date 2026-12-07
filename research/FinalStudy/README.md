# Can a Latent Planner Leave the Task Recoverable?

[Revision details and previous paper](EDITORIAL_REVISION_20261206.md)

Final research package, 6 December 2026. The focused PushT study is complete. The evidence supports an empirical account of when a short-horizon choice costs subsequent recoverability. It supplies neither a new deployable algorithm nor a statistically resolved positive average effect of the continuation selector.

## Read and present

| Deliverable | Files |
|---|---|
| Submission-style technical report | [Paper PDF](paper.pdf), [editable manuscript](paper.tex), [methods](methods.tex), [related work](related.tex), [references](refs.tex) |
| 11.6-minute interview talk | [Slides](interview.pdf), [editable Beamer source](interview.tex), [speaker notes](interview_notes.md) |
| 28.3-minute technical talk | [Slides](technical.pdf), [editable Beamer source](technical.tex), [speaker notes](technical_notes.md) |
| Oral examination preparation | [Foundations, worked examples and 15 technical questions](INTERVIEW_STUDY_GUIDE.md) |
| Scientific assessment | [Claim-to-evidence matrix and reviewer objections](CLAIMS_AND_REVIEW.md), [mathematical audit](MATHEMATICAL_AUDIT.md), [originality and research history](PRIOR_ART_AND_HISTORY.md) |
| Production provenance | [Independent production closeout](../IntegratedStudy/T4Production/PRODUCTION_CLOSEOUT.md), [post-launch amendment](../IntegratedStudy/T4Production/FOCUSED_AMENDMENT.md), [original contract](../IntegratedStudy/Campaign/CONTRACT.md) |

## Key results

From 24 preassigned evaluation sources, four were already absorbed at the intervention time. Among 20 active sources, action selection changed on four. The estimation-bank gain was 7.19 percentage points. On 16 independent assessment seeds the chosen action plus U continuation produced 55 hits versus 34/320 for the original action plus U. The equal-source difference was +6.56 points, with a conservative 95% interval of −6.26 to +14.36 points. Two changed decisions produced clear observed suffix-dependent gains, one succeeded during the chosen prefix, and one produced a net loss. These are internal simulator results. The broader source-stratified comparison favored established prior guidance by 12.08 points (77 vs 48 successes out of 240 each, source-bootstrap interval +5.83 to +18.33).

## Data and software

All data derive from private scientific commit **8e098d4533722aacd49ffc5efee8d3240053a632**. The production handoff was **324a31caf6afeed4534457fdac1a4487366199b3**. The original 1,704-job manifest, 1,656 primary and five supplemental completion records, one archived partial, 42 unstarted exclusions, and 99 historical Mac jobs retain their original identities. This analysis includes no calibration outcomes and no pooled Mac/T4 data.

| Analysis file | Unit and use |
|---|---|
| [Compact extraction](outcomes.json.gz) and [retrieval code](retrieve.py) | Digest-verified job results, episode query summaries, candidate score vectors, source metadata and amendment. Job result hashes link back to the full private archive. |
| [Primary analysis](analyse.py), [summary](summary.json) | Source and seed comparisons, prefix deduplication, tie rules, interval calculations. |
| [Context table](contexts.csv), [estimated prefix values](prefix_values.csv), [timing of fresh hits](fresh_hit_timing.csv) | Denominators, absorption, marginal and simultaneous intervals; fixed-prefix hits versus subsequent replanning. |
| [Controller reference](broad_sources.csv), [episodes](episode_comparisons.csv), [matched controls](control_contrasts.csv) | Broad source pairs, hits, costs, first-hit and native margin; per-control matched comparisons. |
| [Continuation outcomes](policy_outcomes.csv), [cell intervals](policy_cells.csv), [continuation costs](continuation_costs.csv) | Actual retained stream-level outcomes, matched U contrasts, resource costs. Episode CPU sums include repeated execution attempts as recorded; production ledger remains authoritative. |
| [Pool order](pair_order.csv), [full-pool diagnostics](replay_pools.csv), [supplementary statistics](diagnostics.json) | Descriptive context-level attribution and policy witnesses. |
| [Independent checker](review.py), [sensitivity/figure script](diagnostics.py), [pool checks](pool_checks.py), [supplement tables](supplement.py) | Reproduction, numerical audit and diagnostics. |
| [Source effects figure](source_effects.pdf), [cumulative first hit](first_hit.pdf) | Vector figures included in the manuscript and talks. |
| [Talk content](talks.json), [talk builder](build_talks.py) | Rebuild editable decks and notes from one text source. |
| [Resource accounting](ACCOUNTING.md) | Closed production costs, additional local processing and bounds. |

## Reproduction

Use Python 3.10+ with NumPy, SciPy and Matplotlib, and a LaTeX distribution with Beamer, TikZ, booktabs and latexmk. From this directory, run the following sequentially. The included compact data suffice for an offline build. Only the optional retrieval step requires authenticated read access to the private repository via the GitHub CLI. It costs no simulator or model queries.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export MPLBACKEND=Agg LC_ALL=C
# Optional: python3 retrieve.py
python3 analyse.py
python3 diagnostics.py
python3 pool_checks.py
python3 supplement.py
python3 review.py
python3 build_talks.py
latexmk -pdf -halt-on-error paper.tex interview.tex technical.tex
```

The original execution and statistical verification are pinned in [the final audit](https://github.com/HowardLiYH/InformationEfficientControl/tree/8e098d4533722aacd49ffc5efee8d3240053a632/results/ColabProduction/final-audit). Regenerating source-level tables and rendering presentations uses no Colab runtime. No subsequent scientific campaign is scheduled.

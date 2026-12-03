# Integrated continuation study: completed development profiling

**Completed for scientific review, 2026-12-03.** Implementation, mathematical preparation, the prospectively specified development profiles and independent internal checks are complete. Scientific CPU is **5,818.112951 / 7,200 seconds** (1.616 hours), including failed work, audits and a conservative setup allowance. One worker and one numerical thread were used. No calibration/evaluation observations, new learner, world-model update, allocator or Stage 6 training were accessed or executed.

The revised whole-study recommendation is **180 single-worker CPU hours**, including a 25% reserve, with continuation experiments first and restricted restart/diversity controls. This is a measured-input forecast for review, **not execution authorization**. The larger campaign has not started. The [execution contract](EXECUTION_CONTRACT.md) specifies the prospective experiments and statistical limits; the [generated budget](../../../results/IntegratedStudyProfile/23-prospective-cost-design/BUDGET.md) gives the cost breakdown.

## Scientific conclusion at the present evidence level

The implementation now measures the probability of completing the native task after a fixed executable prefix and a specified remaining controller. It also distinguishes endpoint prediction, endpoint readout, execution cadence, horizon and computation. It does not yet establish consequential continuation-value regret or a successful correction.

All 39 recorded development trajectories fail native success. That count consists of **32 continuations of two fixed prefixes at one source configuration**, plus seven controller trajectories on two sources. It is not a 39-source sample, a population success-rate estimate, evidence that the physical configurations are unreachable, or a reason to cancel the integrated investigation. The continuation estimates are imprecise, and the remaining controller may itself be weak. The appropriate next study measures those distinctions across the locked source cohort and later visited configurations.

The precise candidate contribution is an independently verified account of **terminal-ranking errors in policy-conditioned continuation value and their consequences under actual repeated replanning**, followed by a correction only if established terminal-value and reachability methods leave a consequential gap. A new value head, encoder, hierarchy or theorem is not presumed. The [contribution specification](CONTRIBUTION_SPEC.md) records the falsifiable claims and close-prior-art requirements.

## Fixed inputs and information contracts

The accepted integrated-plan snapshot is `bd1ebddb20346c1027d28f56463e58e0cf26dd42`. The [profiling contract](CONTRACT.md) and [cohort lock](COHORT_LOCK.json) were committed before new source observations. The lock fixes 40 development, 40 calibration and 120 evaluation episode identities. Only the first three of twelve predetermined original-file development pairs were accessed:

| Profile context | Original pair | Source episode | Start → goal frame | Goal qualification |
|---|---:|---:|---:|---|
| D0 | 43 | 8830 | 15 → 115 | Intermediate frame in a 167-frame source |
| D1 | 82 | 14659 | 30 → 130 | Intermediate frame in a 156-frame source |
| D2 | 92 | 16452 | 0 → 100 | Endpoint in a 101-frame source |

These are new local development inputs, **not training holdouts**. They lie in the published PRISM gradient-fitting recipe range. Exact released-artifact membership remains unverified; validation/checkpoint-selection and normalization exposure qualifications remain. Endpoint-goal prior training may differ from intermediate-goal tasks, but no favorable goal restriction is imposed. The 87 proposed extended evaluation tasks still need the official nontrivial-start predicate; episode length alone does not certify their eligibility. No outcome-based replacement is permitted.

U is unguided NGC-best; G uses the unchanged PRISM mean initialization with the same NGC objective. Both preserve frozen LeWM, action transformation, best retention, native physics, three-frame executed history and the 200-action task. A full H25 query scores 9,000 sampled sequences and the fitted mean. Evaluator-only E selects among eight recorded candidates using the encoded physical endpoint and NGC. J selects using native terminal margin. Neither supplies privileged information to U/G.

The inspected source's native success event requires a four-coordinate position error below 20 and wrapped angular error below π/9. The descriptive margin is

\[
M(x,g)=\max\{\|x_{1:4}-g_{1:4}\|_2/20,\;|\operatorname{wrap}(x_5-g_5)|/(\pi/9)\}.
\]

Thus success is M < 1, without altering the native criterion. The position term includes the source's pusher and block coordinates. M is a geometric diagnostic, not a new reward or a completion probability.

## The central mathematical object

For a complete physical/history/controller configuration y at time t, an executed prefix a and a declared remaining randomized controller π,

\[
Q_t^\pi(y,a)=\Pr(\text{native success by action }200\mid y,\text{execute }a\text{ then }\pi),
\qquad R_C^\pi=\max_{a\in C}Q_t^\pi(y,a)-Q_t^\pi(y,a_{\rm selected}).
\]

The future search stream is sampled; it is not fixed inside y. Contact/history restoration and the past are fixed. Q depends on the continuation policy, remaining time and computation. It is different from optimal-control value, immediate M, terminal candidate-cost regret, predicted/realized NGC costs and latent prediction error. It also differs from the deployable conditional average over hidden physical states given permitted observations.

The [mathematics document](CONTINUATION_MATHEMATICS.md) derives the terminal continuation identity, finite-pool estimation/regret bounds, repeated-decision telescoping identity and a simple distinction between mean hitting time and deadline success. These are established results or standard specializations, not original theorems. A fixed-pool empirical maximum needs simultaneous uncertainty or independent assessment. Initial counterfactuals do not establish repeated-policy rescue; subsequent visited states and actions must actually be executed.

## Repeated continuation profiles

D0's U/G prefixes were generated with planner seed 442 before physical outcomes. Each fixed 25-action prefix was followed by U and G separately using paired continuation seeds 7442–7449. Each suffix runs all remaining replans to native success or action 200. Fixed-prefix physical states agree exactly across seeds and policies.

| Fixed prefix → continuation | Native success | Mean terminal M | Terminal M range | Mean CPU seconds per trajectory |
|---|---:|---:|---:|---:|
| U → U | 0/8 | 7.9467 | 7.7566–8.1249 | 116.98 |
| U → G | 0/8 | 9.8897 | 5.7952–11.1273 | 118.11 |
| G → U | 0/8 | 7.3214 | 7.1104–7.5738 | 121.28 |
| G → G | 0/8 | 7.3565 | 7.1901–7.5017 | 116.39 |

Each marginal two-sided 95% Clopper–Pearson interval is [0, 0.3694]; its one-sided 95% upper limit is 0.3123. These calculations assume the declared independent Bernoulli-stream idealization; the fixed PRNG bank is a Monte Carlo implementation of it. They are not simultaneous four-comparison intervals. U/G values are separate, and repeated seeds are not independent source episodes. Zero observed paired discordance is not zero population uncertainty.

For the two initial prefixes, predicted NGC / realized NGC / native terminal margin are U **63.3226 / 64.2040 / 9.4153** and G **43.0142 / 52.4033 / 7.5450**. Their latent endpoint MSEs are 0.06875 and 0.50496. G has better terminal costs but larger latent error in this instance. The observed continuation success estimates remain tied at zero with wide intervals. Consequently neither a consequential Q-ranking reversal nor zero true Q-regret is established.

![Development continuation uncertainty and measured cost](../../../results/IntegratedStudyProfile/24-figures/profiling.png)

## Actual execution-prefix and privileged-selector trajectories

Every row below is a complete actual trajectory, not a successful replay substituted for controller execution. All seven run to 200 actions without a native hit; first-hit time is censored. Detailed position/angular errors, path lengths, physical states and query records remain in the archived results.

| Source / controller | Executed prefix | Queries | Total model sequence scores | Terminal M | Minimum M | Episode CPU seconds |
|---|---:|---:|---:|---:|---:|---:|
| D0 U | 25 | 8 | 72,008 | 8.5158 | 7.5688 | 150.45 |
| D0 G | 25 | 8 | 72,008 | 7.4154 | 6.6782 | 149.24 |
| D0 U, full query budget | 5 | 40 | 360,040 | 9.9278 | 8.0449 | 726.94 |
| D0 U, episode score cap | 5 | 40 | 72,008 | 6.1023 | 5.4329 | 153.83 |
| D2 U / P | 25 | 8 | 72,008 | 3.3347 | 3.2861 | 150.04 |
| D2 privileged E | 25 | 8 | 72,008 | 3.3711 | 3.2861 | 140.73 |
| D2 privileged J | 25 | 8 | 72,008 | 9.0902 | 8.8514 | 145.01 |

Costs in this table are measured inside episode execution; worker imports/setup and audit work are additionally charged in the phase ledger. E/J perform eight extra physical replays per query, separately recorded. Runtime variation prevents treating one faster episode as a computational advantage.

The full-budget r5 arm spends five times the sequence scores and about 4.83 times U/r25's episode CPU; it does not improve this case. The capped arm redistributes the same 72,008 scores over 40 queries, changing population and elite count. Its better margin in this case does not isolate observation feedback from reduced per-query search or stochastic initialization. The initial U/r25 and U/r5/full search is exactly matched. These fixed-H25 profiles imagine beyond the remaining task near the final r5 queries, as declared before execution. The proposed full controls explicitly clip H to remaining time and must audit that new path before evaluation; the current records are not relabelled.

E/J intervene at every query. At the identical D2 initial pool, P and E both choose index 0, terminal M = 11.2318; J chooses index 5, M = 9.8596 but realized-NGC regret 39.5276. No candidate in that eight-plan pool reaches native success. Predicted versus realized NGC disagrees on 6/28 pairwise orders, and realized NGC versus native margin on 20/28. These are dependent finite-pool diagnostics, not replications or continuation-value comparisons.

Across E's eight visited pools and J's eight visited pools, each has 64 candidate views and no native hits. Their later contexts differ by policy; the common initial pool appears in both summaries. P/E ranking disagreements are 43/219 and 123/224 nontied pairs respectively; predicted-NGC/native-margin disagreements are 73/212 and 163/224. Candidate availability is limited to the inspected pools. E's failure does not show prediction fidelity is unimportant; J's failure does not prove physical impossibility or irrelevance of useful intermediate progress. J is an endpoint-margin selector, not a first-hit or continuation oracle. The native block path length is zero under this D2 J trajectory, despite its initially preferred endpoint score.

![Complete development trajectories, with unchanged native success boundary](../../../results/IntegratedStudyProfile/24-figures/trajectories.png)

## Horizon, physics, memory and storage measurements

At D1, H25/50/75 each uses 9,001 sequence scores. The initial context has one observation frame; the restored later context has three. These are query profiles, not H50/H75 closed-loop success results.

| Horizon in native actions | Future latent transitions per query | Initial CPU seconds | Later-history CPU seconds |
|---:|---:|---:|---:|
| 25 | 45,005 | 13.28 | 15.89 |
| 50 | 90,010 | 26.69 | 29.04 |
| 75 | 135,015 | 38.87 | 42.04 |

Longer lookahead approximately scales transition cost, while also increasing optimization dimension. Equal sequence counts do not mean equal computation. The proposed H75 equal-transition reference uses 3,000 scores at H75, including its mean, versus 9,001 at H25, with separately counted encoder/history overhead. This is approximate transition matching, not exact CPU matching.

True-physics CEM was profiled at each horizon with two 30-candidate iterations plus the final mean. Its recurrence used native terminal margin; both realized-NGC and native costs were instrumented. H25's two batches cost 0.702 and 0.692 seconds, plus 0.042 seconds for the mean. Rendering/encoding dominates: encoder costs alone are 0.544 and 0.542 seconds, compared with 0.047 and 0.046 seconds for simulation. A native-margin-only implementation could omit that encoding, but it has not been measured as a full controller. No 9,001-score physical-model controller was executed. The forecast distinguishes the measured components and this unmeasured optimization.

Hardware is Apple M2, 16 GiB installed RAM. Peak worker RSS was **1.248 GiB**. Minimum raw free space was **6.557 GiB**, above the unchanged 5 GiB guard; no reserve breach occurred. The final scientific run recorded about **31.84 MiB** of new results and the retained selective transport cache is **8 MiB**. Final documentation/manifests add only small administrative files; exact delivery bytes are in FINAL_INTEGRITY.json.

The read-only platform capacity check separately reported approximately 10.19 GB raw free and 232.35 GB available for important usage, including reclaimable capacity. These are different quantities. No claim of a full disk follows from the raw figure, and no historical evidence was deleted. The forecast includes Git/temporary packing, not only visible result files.

## Verification and preserved limitations

The [independent audit](../../../results/IntegratedStudyProfile/19-independent-audit/audit.json) checks 353 searches, 10,590 CEM updates, 39 complete trajectories and 344 executed-query history hashes. Original U and guided P1 searches agree exactly in scores, fitted mean, mean score and effective retained actions. Independent NumPy float64 elite mean/sample-standard-deviation calculations differ by at most 9.06×10⁻⁷. Full physical trajectory reexecution and restored suffix are exact. Fifteen truncated source rollouts check prefix prediction alignment; maximum absolute discrepancy is 1.01×10⁻⁵ within the declared tolerance. Intermediate predictions are taken from existing rollouts without extra deployed scores.

These are independently implemented **internal checks**, not external replication. Checkpoint/prior/graph hashes and source blobs match. Historical scientific modifications relative to the accepted base are empty. The locked cohort is unchanged, and calibration/evaluation observations remain untouched.

One summary-only run failed because the sandbox denied a hardware metadata query. Its charge and error are retained as run 21. Hardware was verified read-only and summary generation recovered in run 22 without rerunning controllers. Run 02's metadata named `pusht.py`; the actual imported and inspected source is `env.py`. The later audit records this correction without changing the historical numerical record.

See [reproducibility](REPRODUCIBILITY.md) for content-addressed source freezes, per-run implementation identity, dependency versions and remaining full-controller audits. The larger campaign still needs atomic interruption recovery, clipped horizon paths, full physics-controller and compact UU/UG compatibility checks. Passing numerical budget arithmetic alone does not validate those controllers.

## Prior art and contribution decision

[Bertsekas's rollout analysis](https://www.mit.edu/~dimitrib/ADP-MPC.pdf), Propositions 3.1–3.2, already supplies base-policy improvement/error arguments under its assumptions. Classical MPC terminal-set and decrease assumptions have not been proved for NGC/PushT. [Value equivalence](https://arxiv.org/html/2011.03506) already formalizes Bellman-operator preservation for specified classes. None becomes a new theorem here.

[SoRB](https://arxiv.org/html/1906.05253) already uses directed goal-conditioned distances, distributional values and replay-buffer waypoints. Its categorical distance distribution can support deadline probabilities within its range under suitable calibration/policy matching. It would be incorrect to describe it as only a mean-distance method. NGC nodes alone do not reproduce SoRB's learned policy/value. [The Planning Limits of Latent World Models](https://arxiv.org/html/2609.39235v1) replans after each control step and tests privileged expert subgoals; this makes our cadence control essential and prohibits importing its subgoals as deployable supervision.

[StopTheDream's author discussion](https://openreview.net/forum?id=3N6YHQlPlv) has substantial overlap through outcome-trained plan scoring and continuation reruns. Its exact label-generation/continuation protocol remains unread because the official PDF access was blocked; no alternate route was used to bypass that rejection. If its labels are success after a prefix followed by a specified controller, it may already target precisely Qᵖⁱ. The Haoran Li workshop manuscript remains unlocated. These are explicit contribution-level originality limitations. The [targeted register](../../../literature/INTEGRATED_CONTINUATION_VERIFICATION.md) and [mathematical provenance](../../../literature/MATHEMATICAL_PROVENANCE.md) distinguish inspected statements/proofs from unresolved leads.

The profiling evidence supports **a better-defined and feasible attribution study**, not a newly validated method. Continue the integrated question through the proposed repeated-continuation, cadence, horizon and privileged-trajectory controls only after resource review. Do not reopen allocator tuning or infer that representation learning is necessary. If established terminal/reachability or feedback controls resolve the failures, preserve that result. If a continuation-ranking deficit survives, assess a single correction against those references with separate fitting authorization and an explicit originality audit.

## Delivery and next boundary

All profiling blocks and scientific analyses are finished. The [consolidated execution contract](EXECUTION_CONTRACT.md) recommends 180 CPU hours including reserve; an optional fixed precision subset raises the forecast to 204 hours. A separately reviewed published-pairs-only scope costs about 153 hours but changes breadth and power; it is not an outcome-dependent fallback. The full recommendation retains the locked 120-source evaluation reservation and gives repeated continuation measurement first priority.

No larger-study execution, calibration access, learner fitting or Stage 6 work begins from unused profiling resources. Return this completed evidence and proposed contract for scientific review.

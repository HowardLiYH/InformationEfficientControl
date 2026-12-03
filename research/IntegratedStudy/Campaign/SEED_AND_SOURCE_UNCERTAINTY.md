# Separate seed uncertainty from source variation

This analysis preparation implements the frozen campaign contract. It changes no controller, source, continuation seed, tie rule or stopping rule. The results below are standard consequences of binomial confidence intervals, simultaneous coverage and elementary algebra, not proposed original theorems. Numerical validation passed serially in run55-statistics-verification at0.592153CPU seconds:108interval comparisons against independent sums/bisection (maximum error1.455e-12),8regret corner checks, dependent-source examples and boundary/invalid-input cases. A numerical grid check is not the proof of general coverage; the argument and assumptions below remain necessary.

## Objects and conditioning

For source/configuration i, let C_i be the already frozen, deduplicated prefix set. Condition on the evaluator's complete restored state, executed observation/action history, fixed goal, remaining time, candidate construction and declared continuation policy. For the fresh-assessment contrast, also condition on every estimation outcome and the resulting chosen prefix b_i. The reference prefix is u_i. No assessment outcome enters selection.

Let X_{i,a,s} be the indicator of native success when prefix a is executed and the declared controller then replans until native success or the 200-action deadline, using continuation stream s. Define p_{i,a}=E[X_{i,a,s}] under the specified distribution of fresh planner randomness. This is policy-conditioned continuation value, not optimal reachability. The simulator contributes no new injected noise. The probability interpretation assumes that the fixed pseudorandom stream bank behaves like independent stream draws across s. Deterministic seed labels alone are not a proof of this idealization.

Outcomes for different prefixes, policies and sources can share a stream index and be dependent. The calculations below do not assume independence across prefixes or across sources. They do require the binomial model separately for each fixed i,a: independent, identically distributed Bernoulli trials across stream indices. Reusing identical commands with identical continuation inputs/randomness is an exact duplicate, not another trial.

## S1: local binomial intervals

For k native hits in n fixed, nonadaptively stopped streams, the equal-tailed Clopper–Pearson interval [L(k),U(k)] at error probability eta is obtained by binomial-tail inversion. For 0<k<=n, L solves

    P_{p=L}(Binomial(n,p) >= k) = eta/2;

set L(0)=0. For 0<=k<n, U solves

    P_{p=U}(Binomial(n,p) <= k) = eta/2;

set U(n)=1. In particular U(0)=1-(eta/2)^(1/n), so a zero-hit count retains a positive upper limit. A one-sided upper interval instead uses eta in place of eta/2; never conflate these two limits.

For completeness, the coverage argument is test inversion. At a fixed true p, the upper-tail probability P_p(K>=k) decreases with k. The event that this tail probability, evaluated at random K, is below eta/2 is an upper tail with probability at most eta/2. Monotonicity of the tail in p makes that event exactly the lower-endpoint exclusion p<L(K), up to harmless endpoint ties. The analogous lower-tail argument bounds p>U(K) by eta/2. The union bound gives P_p(p outside [L,U])<=eta. Discreteness makes coverage conservative. This is the classical argument, independently written here for clarity.

The installed SciPy 1.11.4 implementation, scipy/stats/_binomtest.py, functions proportion_ci, _findp and _binom_exact_conf_int, uses these same equations and explicit k=0/n boundary cases. The official SciPy 1.18.0 implementation was also inspected at _binom_exact_conf_int: it vectorizes the tail roots but preserves their semantics. References: [SciPy documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html), [versioned source](https://github.com/scipy/scipy/blob/v1.18.0/scipy/stats/_binomtest.py), Clopper–Pearson (1934), Biometrika 26(4),404–413. The publisher full text was not newly accessible in this verification; do not describe this source-code check as a fresh reading of that original proof.

## S2: finite-cohort fresh-assessment effect

For the N active prospective configurations, the estimand conditional on the estimation-selected prefixes is

    Delta_N = (1/N) sum_i [p_{i,b_i} - p_{i,u_i}].

Build intervals for the two probabilities at every nonidentical-prefix configuration. Allocate eta=alpha/(2N) to each interval, retaining this conservative allocation even if some prefixes coincide. The union bound supplies simultaneous coverage at least 1-alpha. It requires no independence across sources or paired prefixes. On that event,

    L_{i,b_i}-U_{i,u_i} <= p_{i,b_i}-p_{i,u_i}
                              <= U_{i,b_i}-L_{i,u_i}.

Averaging lower and upper endpoints gives a conservative interval for Delta_N. If b_i and u_i have identical executed commands and identical subsequent policy inputs/randomness conventions, the difference is identically zero; use [0,0] for that contrast. This exact equality does not identify either absolute value. If all choices coincide with U, the finite-cohort intervention effect is exactly zero for that selector, not a bootstrap inference from failed trials.

The same arithmetic can include sources absorbed before the designated action50 context as zero intervention effects with the original prospective denominator, provided that target is explicitly called the scheduled-intervention effect. Report this separately from the active-context target. Structural ineligibility and unfinished jobs are missing for this target, not zero effects or successes. The frozen source lists and all denominators remain visible.

These intervals address fresh-stream uncertainty at the finite observed cohort. They are not population intervals for arbitrary new source episodes. They can be wide; no alternate interval is selected because this one is inconvenient. Per-configuration intervals shown without a family correction must be labelled marginal. Any simultaneous statement across additional policy families requires its own stated error allocation.

## S3: finite-pool regret and exact duplicates

For a selected prefix b and fixed policy, R_b=max_{a in C}p_a-p_b is nonnegative. On a simultaneous interval event,

    max(0, max_{a != b}(L_a-U_b)) <= R_b
          <= max(0, max_{a != b}(U_a-L_b)).

The exclusion a!=b matters: p_b-p_b is exactly zero and should not be replaced by U_b-L_b. Deduplicate physically identical prefixes first. For a singleton set both bounds are exactly zero. A selector chosen from the same estimation outcomes remains covered by this argument when coverage holds simultaneously for all candidates. Its empirical maximum remains optimistically selected and is not a fresh estimate of its value; the actual independent assessment is still required.

If a deterministic fixed prefix itself reaches the native goal, the existing continuation identity ICP-C1 yields p_a=1 at that exact restored simulator state for every suffix stream. This structural fact may be reported separately from empirical counts after independent trajectory verification. It neither cancels any predeclared execution nor claims robust real-world reachability.

## Source replication and reporting

The primary U/G comparison averages the two fixed planner-seed outcomes within each source before comparing sources. Source-cluster resampling keeps methods, seeds and paired diagnostics together and preserves the original-pair versus extended-task strata. It estimates variation across an assumed exchangeable source distribution conditional on the particular seed bank. The finite metadata cohort is not a certified random sample of all physical tasks, nor a certified checkpoint-training holdout. State these qualifications beside any population interpretation.

A source bootstrap and S2 answer different questions. Neither is silently substituted for the other. If a source bootstrap degenerates because every observed difference is zero, report that degeneracy; it is not a zero-width certificate about unseen planner streams or unseen sources. The actual finite-cohort seed interval and raw paired counts remain available.

Fresh-assessment contrasts, main U/G contrasts, per-policy floor diagnostics and repeated-query explanatory measures remain distinct families. Small-seed FN/FE/GW outcomes establish observed feasibility or failure under those references, not physical impossibility. Query counts and candidate counts never enlarge the number of independent source episodes.

Prediction errors also require matched time: compare a five-action forecast with the actual five-action outcome only when five actions were executed. Do not compare a planned25-action terminal latent with a trajectory stopped after an earlier native hit and call it a25-step prediction error. Full candidate replays and actual receding-horizon trajectories are separate evidence.

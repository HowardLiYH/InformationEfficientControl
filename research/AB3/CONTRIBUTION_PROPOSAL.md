# Contribution selection: independently validate the existing-method explanation

**Decision: do not select or implement an original method at this gate.** B1-best and NGC-B1-best each solve every tested cell, including the four prospective additions. No residual binary-success limitation survives both established comparators. The one concrete proposal for scientific review is an **implementation-controlled empirical attribution study of frozen LeWM planning reliability**. It is a conditional evaluation contribution, not a novel encoder, optimizer, theorem or certified paper contribution. No further execution is authorized by this proposal.

## Exact problem

For physical pair i, planner seed s, unchanged frozen model F/E, action interface T, horizon and query budget, let S_i,s(M) be actual 50-step closed-loop success of controller M, and let tau_i,s(M) be its first-hit step, right-censored at 50. Fix the initial source image/goal and let each controller subsequently visit its own states. The primary paired quantities over a prospectively specified source-pair distribution are

$$\Delta_{\rm ret}^{(j)}=\mathbb E[S(Bj\text{-best})-S(Bj\text{-mean})],\quad j\in\{1,2\},$$
$$\Delta_{\rm NGC}=\mathbb E[S(\mathrm{NGC\text{-}B1\text{-}best})-S(B1\text{-best})].$$

The question is how much apparent decision unreliability remains after exact action handling and established best retention, and whether an existing geometric readout adds success or time-to-goal improvement under this controlled interface. It is not whether every world model is reliable. Source-pair expectation, finite observed averages and checkpoint-training independence must remain distinct.

## Proposed mechanism and why it matters

The mechanism is controlled attribution using existing components: preserve the scored candidate pool, compare the fitted mean with its predicted-cost minimum, execute both as actual replanning controllers, and independently replay identical diagnostic action sequences to distinguish prediction, readout and search effects. The preserved finite-pool comparator inequality and local NGC conditions organize this evidence; neither is a new mathematical contribution.

AB3 supplies concrete motivation: mean-return failures disappear under B1-best on both cohorts, while B2 retains failures with demonstrably worse initial search minima. NGC remains strong and has fewer mean steps than B1-best. Prediction reversals persist even in successful controllers, and a conservative regularity condition certifies none of their diagnostic queries. These facts make unsupported representation-defect attribution a real methodological risk in this selected framework. They do not establish a general criticism of the published methods.

## Closest solutions and originality assessment

- Pinneri et al., CoRL 2020/PMLR 155, §3.3, Algorithm 1 and Appendix E.3 already establish best-sequence/mean handling. PETS supplies the bounded recurrence. Clipping, bounded sampling and retention are not contributions.
- [NGC](https://arxiv.org/html/2610.25013v1), §3 and Appendices C/F, directly addresses latent geometry and already provides strong official-checkpoint results. It is the strongest relevant existing readout here. Our controlled arm preserves its cost but differs from the full main history/action/return protocol.
- The inspected [LeWM resolution-collapse source](https://github.com/OliverZ-dot/lewm-resolution-collapse/tree/f7c234c2262b7fa6844da3fa70d0a01e2ed6a15f) already compares planner candidate predictions, realized latent costs and physical endpoints, and investigates horizon-dependent rankings. Candidate-ranking diagnostics or earlier-horizon objectives alone are not novel. Its full paper and numerical claims were not independently verified here.
- The finite-comparator inequality is implied by existing approximate-value comparisons; the NGC local condition follows from classical norm, order-statistic and Lipschitz arguments. No theorem-level originality remains to be claimed for these reused tools.

**Correctness assessment:** complete recorded-pool selection checks, exact initial-search matching, executed-prefix checks, source fidelity, frozen checkpoint/source hashes and ledger checks support the local empirical statements. They do not constitute independent external validation. **Originality assessment:** no new algorithm/theorem is present, and evaluation-method overlap is substantial. A possible future contribution would be the independently validated, source-specific attribution result and its practical implications. Whether that result is sufficiently distinctive for publication remains unresolved. No result is promoted as a paper contribution now.

## Necessary assumptions and expected improvement

The controlled interpretation requires identical initial observations/goals, model/scaler versions, effective actions, planning budgets and return-selection information; own-state closed-loop execution; outcome-independent case selection; and no simulator access in deployment. Source fidelity and graph sampling must remain verified. NGC's additional offline observations/build cost must be disclosed. Claims remain within the one-frame controller protocol unless an independently matched history comparison is separately authorized.

Expected benefit is better scientific attribution and a measured estimate of established-method headroom. AB3 suggests retention can remove avoidable failures, but **does not predict a numerical population gain, uniform speed improvement, or equivalence of L2 and NGC**. If established methods continue to solve the task, the useful result is to avoid an unnecessary new learner and locate the remaining evidence gap. Lower terminal model cost does not imply lower first-hit time.

## Concrete future evaluation contract for review, not execution

Use the same TwoRoom checkpoint, graph recipe, effective-action mapping, current-image interface, 25/50-step horizons and 300/30/30 CEM budget. A prospective extension could use source-file pair entries **7–26**, seeds **42 and 43**, with all five arms above, fixed before accessing their outcomes. These would be new to this investigation, not certified checkpoint-training holdouts. Preserve per-pair seed clustering; do not treat forty cells as forty independent physical tasks. Report all episodes, censored steps, physical error, query counts, costs and ranking diagnostics. Avoid method tuning or replacement cases.

Before interpreting a remaining failure as a new-method opportunity, require a repeated failure under both B1-best and NGC, verify source/action/return correctness, and identify a matched-query mechanism with consequential physical error. Merely finding a prediction residual, a failed sufficient bound or a B2-only failure does not pass that gate. A separate implementer/reviewer should check the action/scaler and selection paths on a fixed subset; repeating the same code alone is not independent validation.

Measured costs suggest approximately **3,000–4,500 additional single-thread CPU seconds**, plus source-access wall time and integrity work, for forty cells × five arms with the current cache. This exceeds the present phase's remaining authorization and would require a separate resource contract. No training, architecture branch, broad benchmark search or new foundational study is proposed.

## Falsification and stopping criteria

The extrapolation that established consolidation explains most apparent failure is falsified by prospectively observed, reproducible physical failures that persist under both strongest arms after implementation checks. The associated claim of a small incremental NGC benefit is falsified by a reproducible matched NGC advantage; AB3 is too small to assert equivalence. A proposed representation remedy would additionally require evidence of information loss beyond predictor/readout/search effects, which is currently absent.

Conversely, if the strong established arms continue to solve the prospectively selected cases, do not invent a new algorithm. Report the saturated success metric, remaining time-to-goal differences and the specific need for independently validated consequential failures before method development. If the attribution itself proves already established or scientifically minor, it remains useful reproducibility infrastructure rather than a forced paper contribution. This preserves the sustained research direction while enforcing the present evidence gate.

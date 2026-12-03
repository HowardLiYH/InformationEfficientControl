# LGP4 targeted methodological verification

Read on2026-12-02. Purpose: distinguish policy proposals, shared-mixture optimization and independent starts; no broad novelty search or new theorem is asserted.

## TD-MPC2

[Hansen, Su and Wang, arXiv:2310.16828v2, §3.2, Eq.(6)](https://arxiv.org/html/2310.16828v2#S3.SS2) uses policy-generated trajectories alongside Gaussian proposals and bootstrapped reward/value scoring. [Official source, pinned332f19e4aba4bffe2dc736f45ea7f7bdc585903a](https://github.com/nicklashansen/tdmpc2/blob/332f19e4aba4bffe2dc736f45ea7f7bdc585903a/tdmpc2/tdmpc2.py), `_plan`: generates policy trajectories before the MPPI loop, reserves their slots each iteration, samples remaining slots from the evolving Gaussian, selects shared elites, and updates weighted mean/std with bounds. It also shifts the preceding plan. The code selects an elite using Gumbel sampling; do not simplify its implementation to deterministic fitted-mean execution. Source and MIT license are archived in references/LGP4.

LGP4 instead keeps two independent CEM distributions and uses NGC. We import neither its learned reward/Q nor its training or complete policy. This is a mechanism reference, not a TD-MPC2 reproduction. A common mixture with shared elites is scientifically distinct from independent starts.

## POPLIN

[Wang and Ba, Exploring Model-based Planning with Policy Networks, §4.1–4.2, Eqs.(2)–(7), pp.4–5 in retrieved arXiv PDF](https://arxiv.org/pdf/1906.08649): POPLIN-A-Init constructs a reference policy rollout and optimizes action-space perturbations; POPLIN-A-Replan evaluates policy actions on noise-altered predicted states. POPLIN-P perturbs policy parameters instead. §5/Fig.7 and appendixA.7 discuss dynamics-error/divergence limitations. These mechanisms do not guarantee control improvements from proposal guidance. PRISM mean initialization is related to the action-initialization principle, but its goal-conditioned sequence head, training and frozen model differ. No POPLIN parameter-space method or policy training is implemented. The original paper equations were read; the OpenReview endpoint required browser verification, so the arXiv primary PDF was used instead. [Official repository](https://github.com/WilsonWangTHU/POPLIN) was identified; no claim of a full source reproduction.

## Multistart and mixture proposals

[Martí and Moreno-Vega, MultiStart Methods,2003, §1/Fig.1](https://sci2s.ugr.es/sites/default/files/files/Teaching/GraduatesCourses/Metaheuristicas/Bibliography/metodos-multiarranque.pdf) explicitly combines repeated initialization/improvement and retention of the best result. LGP4 is a bounded instance of this established pattern. A second start spends budget that would otherwise deepen the first search; adding starts at a fixed budget has no automatic dominance guarantee.

[de Boer, Kroese, Mannor and Rubinstein,2005, §2.2 and Algorithm2.3](https://people.smp.uq.edu.au/DirkKroese/ps/aortut.pdf) provides the CE optimization framework. We preserve the repository's source empirical-standard-deviation recurrence (Torch correction1), rather than silently replacing it with the Gaussian MLE covariance convention.

[Moss, Cross-Entropy Method Variants for Optimization, arXiv:2009.09043, §III-B/C, Algorithms1–2](https://arxiv.org/pdf/2009.09043) describes Gaussian-mixture proposals and fitting mixtures to elite sets. Such joint fitting differs from LGP4's frozen allocation and separate elite updates. Combining proposal distributions or using multiple starts is established; this experiment makes no novelty claim.

## Mathematical assessment

The finite-union minimum identity and its limitations are recorded in MATHEMATICAL_PROVENANCE.md. Existing elementary optimization and multistart principles imply our selection rule. No unverified theorem is used to justify a physical-performance guarantee. Per-start objective standardization would invalidate direct score comparison; LGP4 uses one frozen NGC function on the same history and goal. Model-query budget equality is an accounting statement, not equality of wall time or full-episode scores after early success. Physical regret is relative to a finite inspected pool, not global optimal control regret.

## Adaptive-allocation amendment: targeted references

The uniform split is one reference, not an efficacy gate for adaptive allocation. The existing [CE tutorial §4.2/Algorithm4.1](https://people.smp.uq.edu.au/DirkKroese/ps/aortut.pdf) already adapts sample counts using best/elite objective progress. That progress concerns its evaluated objective; lower learned-model NGC is not automatically lower native physical margin. This is a deployable signal worth diagnosing, not an established physical certificate.

[Jamieson and Talwalkar, arXiv:1502.07943v1, §2–3, Theorem1 and AppendixA](https://arxiv.org/pdf/1502.07943) analyzes successive halving for convergent, allocation-independent loss sequences. Its sufficient budget depends on convergence envelopes and limiting gaps. The proof prevents elimination of the best arm once errors are small relative to gaps. [Conference metadata](https://proceedings.mlr.press/v51/jamieson16.html) identifies the2016 publication; theorem numbering here is from the inspected2015 preprint, not an uninspected final PDF. It motivates testing nonuniform effort without requiring uniform success, but supplies no physical-control guarantee for an uncalibrated NGC proxy. With only two starts, the usual halving schedule also need not provide the multi-round advantage of a larger portfolio. No halving algorithm is implemented here.

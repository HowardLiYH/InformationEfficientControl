# Revised questions after the contemporary audit

Updated 2026-12-01. **Zero promoted original questions; one retained study question.** The problem below is precise enough to examine, but the evidence does not establish that it is open, consequential in a selected application, or tractable in its full form.

## S1. What is the minimum safe information needed to certify a satisfactory controller?

### Mathematical contract to investigate, not an approved experiment

Let a fixed plant $\theta_\star=(A_\star,B_\star)$ belong to a specified compact physical prior $\Theta_0$. Observe the full state in

$$x_{t+1}=A_\star x_t+B_\star u_t+w_t.$$

For this study formulation, disturbances are iid with a **known bounded-support density** on $W$; this permits robust constraints and a likelihood model. One cannot combine unbounded Gaussian noise with an almost-sure bounded-state guarantee without changing the contract. Parameters lie in a common robustly stabilizable class; a known safe baseline and a robustly invariant initial set are supplied. Inputs are adapted to observed history. No resets are assumed.

Let $X,U$ be physically justified state/input constraints, $\mathcal K$ a fixed compact class of state-feedback gains with nonempty robustly feasible subset, $H$ a deployment horizon, $Q\succeq0,R\succ0$, and $\nu_0$ a fixed deployment initial-state distribution. Define

$$J_\theta(K)=\mathbb E_{\nu_0,\theta}\!\left[\sum_{s=0}^{H-1}(x_s^TQx_s+u_s^TRu_s)+x_H^TQ_fx_H\right],$$
$$J_\theta^*=\inf_{K\in\mathcal K:\ K\text{ feasible for }\theta}J_\theta(K),$$
$$\mathcal A_\varepsilon(\theta)=\{K\in\mathcal K:K\text{ feasible for }\theta,\ J_\theta(K)-J_\theta^*\le\varepsilon\}.$$

Feasibility here means all deployment states/inputs satisfy the constraints for the chosen initial support and every disturbance in $W$, through horizon $H$. A future application must justify this controller class and horizon; they cannot be selected to make a method win.

An acquisition policy $\pi$, stopping time $\tau$, and returned gain $\widehat K$ would satisfy, uniformly over $\Theta_0$, robust learning-trajectory constraints and

$$\Pr_\theta(\tau<\infty,\widehat K\notin\mathcal A_\varepsilon(\theta))\le\delta.$$

Correctness on stopping alone allows never stopping. A useful formulation must also specify when $\Pr_\theta(\tau<\infty)=1$, or a controlled probability of declaring the task unlearnable. The cost to study is
$\mathbb E_\theta\sum_{t<\tau}[1+\lambda c(x_t,u_t)]$, for a nonnegative physically meaningful disruption cost $c$. This is not asserted to possess a universally finite or computationally attainable optimum.

### Closest results and exact changes

| Closest theorem | Already supplies | Additional conclusion that would need justification |
|---|---|---|
| I20 Thm. 16; IB25 Thms. 6.25/7.14 | Uniform controller certificate from a data-consistent set | A justified acquisition-cost/termination guarantee under this trajectory and statistical contract |
| AI26 Thm. 2 | Conditional one-step improvement of a normalized control certificate | Safe reachability of an acceptable certificate and nontrivial finite acquisition cost; full-rank startup and fallback conditions cannot be ignored |
| W21 B.1/B.6 | Task-dependent local lower/upper bounds under Gaussian energy-budget exploration | Hard bounded-support safety, stopping and possibly nonsmooth constrained-task geometry; changing the noise model alone is not a contribution |
| HE26 Thm. 3.5 and lower bound | Finite-hypothesis selection and information necessity | Correct-answer **sets** that can overlap, plus safe reachable designs; existing best-answer identification literature must also be audited |
| SL26 Thm. 8 | Exact safe-query learnability/impossibility | Reset-free evolving trajectories and approximate control rather than full exact identification |
| L23/GP26 | Feasible robust learning MPC constructions | A nontrivial optimality or impossibility characterization beyond composing these controllers with a stopping test |

### Why it could matter, and why it is not yet a research recommendation

An operational system may tolerate only small diagnostic deviations, and knowing all physical parameters may be unnecessary for a certified controller. That motivation is credible. What remains missing is a selected application showing that strong structured identification, filtering, existing OED and robust MPC fail to meet an independently chosen specification at acceptable cost.

The earlier safe-control-gym review supplies a possible physical-control context, not this exact contract: real sensors are noisy, state access and reset assumptions must be matched, and default disturbances do not automatically implement the bounded-support model above. PDEControlGym raises expensive-dynamics questions but is not needed to justify this study question. Do not alter either benchmark to instantiate the equations merely for convenience.

### Proof routes and counterexamples to study

Use consistent-set geometry for the controller certificate; self-normalized or likelihood-based simultaneous uncertainty for correctness; robust invariance/viability for admissible acquisition; and change-of-measure bounds against plants with disjoint acceptable-controller sets for necessity. These are established tools, not a proposed novel combined algorithm.

Important counterexamples include a safe invariant set that prevents visiting distinguishing directions, a passive policy with permanently rank-deficient data, a true plant arbitrarily close to a task-decision boundary, a nonempty consistent set with no common acceptable gain, and active-set changes that invalidate smooth Hessian approximations. Bounded-support shifts may also have infinite KL when supports differ; a lower-bound proof must explicitly check absolute continuity or use another divergence.

### Falsification and next gate

The contribution would be falsified as novel if an existing theorem already gives the same guarantee under equivalent assumptions, or if the proposed guarantee reduces to the standard confidence-set/certificate composition. Its practical need would be falsified if established structured estimation and robust MPC meet the application specification with negligible acquisition cost. Tractability would be falsified if the proposed certificate needs an intractable uniform nonconvex optimization without a defensible relaxation.

The minimal next **study** is a proof-by-proof comparison with the table, including matrix S-lemma and overlapping-answer sequential identification literature. A future application feasibility experiment would compare passive safe operation, classical safe excitation/OED, and robust adaptive MPC under one independently justified contract, recording certificate time, operational cost, violations and solver CPU. **That experiment is not authorized or launched.** Tiny LTI certificate calculations are CPU plausible; no measured runtime or sample complexity is available for the full question.

**Classification: partially addressed under different assumptions; unsupported as a proposed original contribution.** Application evidence, remaining proof study and supervisor input are necessary. This is a study agenda, not a conjectured theorem ready for publication.

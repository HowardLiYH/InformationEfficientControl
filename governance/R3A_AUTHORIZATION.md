# R3A — Focused Mathematical Problem Formulation and Exploratory Research

## Starting point

Repository:
https://github.com/HowardLiYH/InformationEfficientControl

Accepted R2B commit:
`ada7719325f573ee08e92eaab18d9aa08065e1dd`

R1, R2A and R2B are accepted as completed foundational studies.

Preserve all historical research evidence, mathematical derivations, implementations and scientific stopping decisions.

Do not initiate R2C or another general foundational literature-review program.

## 1. Scientific objective

Transition from reproducing established mathematics to investigating one focused mathematical research question.

The selected study direction is:

**Data Informativity for Near-Optimal Control**

Investigate when incomplete system identification is sufficient for near-optimal control, and how the remaining model uncertainty limits achievable control performance.

This is a proposed investigation, not an established novelty claim.

## 2. Review the existing mathematical foundations

Use our completed R1, R2A and R2B materials.

Pay particular attention to:

- Data-consistent system sets.
- Common stabilizing and satisfactory controllers.
- Exact LQR optimality.
- Robust performance certification.
- Plant-specific excess control cost.
- Minimax absolute cost versus minimax regret.
- Matched-plant upper-cost and lower-optimum bounds.
- Existing robust SLS and regret-control results.

Do not repeat material already adequately reconstructed.

## 3. Formulate the principal mathematical object

For a nonempty data-consistent system set Σ(D), define the smallest achievable worst-case additive control regret:

r(D) = inf over robustly feasible controllers K of sup over plants θ in Σ(D) of [Jθ(K) − Jθ*].

Specify:

- System class.
- Historical information contract.
- Parameter uncertainty.
- Deployment objective.
- Controller class.
- Feasibility requirements.
- Known-plant comparator.
- Existence and attainment assumptions.

Distinguish this quantity from online cumulative regret, absolute robust performance and full parameter identification.

Begin with the simplest mathematically meaningful setting. Additional restrictions must have an independent scientific justification.

## 4. Conduct exploratory mathematical research

Investigate the following possible questions:

- Under what conditions does incomplete identification permit a small or zero worst-case control-regret radius?
- Can the control-relevant portion of model ambiguity be characterized mathematically?
- Can the conservatism of existing relative-performance certificates be quantified?
- Under which conditions can two observationally indistinguishable plants admit incompatible near-optimal controllers?

These are investigation directions, not assertions that the problems are open.

Select at most one precise question after initial analysis.

Attempt analytical derivations, proof strategies and counterexamples. Small scalar or matrix-valued examples are permitted for understanding the mathematics.

For any conjecture, actively attempt to disprove it.

Distinguish elementary consequences of existing theory from potentially substantive mathematical results.

## 5. Targeted novelty verification

For any promising mathematical statement, conduct a narrowly targeted primary-literature investigation.

Identify the closest existing theorem and compare its exact assumptions, conclusions and proof techniques.

Determine whether the proposed statement is:

- Already established.
- A straightforward consequence of known results.
- An equivalent reformulation.
- A potentially meaningful extension.
- False.
- Unresolved after the bounded investigation.

Do not infer novelty merely because no paper with identical notation was found.

If a mathematical result has already been established, retain the derivation as a study result and do not claim originality.

## 6. Establish a research decision

At the end of the investigation, recommend at most one specific mathematical research problem.

If recommending continuation, provide:

- Exact conjecture or theorem target.
- Closest prior mathematical result.
- Precise distinction from existing results.
- Scientific significance.
- Preliminary proof strategy.
- Counterexamples and unresolved difficulties.
- Necessary assumptions.
- Conditions under which the investigation should stop.
- Potential relevance to a physical control application.

A well-motivated theoretical problem need not have an immediate industrial deployment, but its significance must be established independently of a proposed algorithm.

If no defensible candidate emerges, recommend stopping this specific investigation and taking the results to a supervisor. Do not automatically generate more research branches.

## 7. Deliverables

- research/R3A_PROBLEM_FORMULATION.md
- mathematics/R3A/DERIVATIONS.md
- mathematics/R3A/COUNTEREXAMPLES.md
- mathematics/R3A/CONJECTURE_REGISTER.md
- literature/R3A_NOVELTY_AUDIT.md
- research/R3A_REVIEW.md

Update the README, progress checklist and scientific decision log.

Include a short researcher discussion guide that enables me to understand, challenge and independently evaluate the proposed mathematical problem.

## 8. Authorization boundary

Authorize one bounded exploratory mathematical investigation, targeted literature verification and small analytical or numerical fixtures.

Maximum additional scientific CPU: 600 seconds, one numerical thread and one worker.

No GPU, paid resources, neural training, large benchmark campaigns or historical-project modifications.

Do not launch a new algorithm-development stage automatically.

Keep the repository private. Commit the deliverables and stop for scientific review.

The objective is to identify and investigate a mathematically consequential research question, not to guarantee that an original contribution is discovered.
# Permanent Research Requirement — Continuous Mathematical Prior-Art Verification

Source: user message during R3B, 2026-12-01. Verbatim request follows.

Throughout InformationEfficientControl, mathematical development and literature verification must proceed iteratively.

Do not assume that an independently derived mathematical result is original.

## Continuous verification

For every substantive lemma, proposition, conjecture, theorem or counterexample:

1. Check relevant mathematical textbooks, classical papers and contemporary publications.
2. Search for equivalent formulations under different notation and terminology.
3. Investigate adjacent disciplines, including matrix analysis, optimization, robust control, statistical decision theory, system identification, applied mathematics, econometrics and machine learning.
4. Determine whether a stronger existing theorem already implies our proposed result.
5. Inspect the relevant assumptions, theorem statements and proof arguments rather than relying solely on titles or abstracts.

When encountering a substantial proof obstacle, investigate whether established mathematical techniques can resolve it before developing a new technique from scratch.

## Mathematical provenance register

Maintain `literature/MATHEMATICAL_PROVENANCE.md`.

For each substantive result, record:

- Exact mathematical statement.
- Assumptions.
- Established mathematical ingredients.
- Closest textbook and research references.
- Relevant theorem, lemma, section or page numbers.
- Whether existing results imply our conclusion.
- Independent proof status.
- Remaining novelty uncertainty.
- Scientific significance.

Classify every result as established, standard consequence, independently derived specialization, potentially original extension, disproved conjecture or unresolved.

## Immediate additions for R3B

Investigate the relevance of:

- Optimal Policy With Noisy Sufficient Statistics (October 2026): https://arxiv.org/abs/2610.40582
- Cautious Optimization via Data Informativity (2025): https://doi.org/10.1109/OJCSYS.2025.3612784
- Controller Identifiability (September 2026): https://arxiv.org/abs/2609.37063

In particular, compare the first paper's minimax-regret status-quo results with D9 and C*. Establish whether the problems are mathematically equivalent, partially overlapping or fundamentally different.

Consult established matrix-analysis literature for the D9 alignment lemma and established Riccati perturbation theory for D10–D11.

## Research discipline

If an existing theorem already answers our question, reuse that theorem with proper attribution and continue investigating the remaining mathematical problem.

Do not terminate the broader research program merely because one result is established.

Do not repeatedly conduct broad literature surveys without a specific mathematical purpose. Literature should accelerate mathematical discovery, not replace it.

Preserve the current R3B objectives, resource limits and scientific authorization boundary.

Before promoting any result as a potential paper contribution, complete an explicit theorem-level originality and correctness assessment.

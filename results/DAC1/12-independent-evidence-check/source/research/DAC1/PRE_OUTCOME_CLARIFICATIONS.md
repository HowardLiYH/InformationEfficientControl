# Pre-outcome implementation clarifications

These clarifications are recorded before any local planner or candidate replay outcome. Source input retrieval alone has begun.

The alternate headroom clause in the original contract says “without reducing that mean proxy.” The proxy is a cost, so the intended non-worsening condition is **without increasing** its mean. The primary gate (at least three improved contexts and a lower mean) is unchanged. Both conditions and all underlying numbers will be reported.

For standardized deployable features x, use V = I + sum(x x^T) from development only; for the relative model use context-centered features in this sum. Pointwise leverage scale is sqrt(1+x^T V^-1 x); ordered pair scale is sqrt(1+(x_i-x_j)^T V^-1(x_i-x_j)) for distinct candidates, and zero for self comparisons. These are deterministic normalization choices, not posterior standard deviations. Pointwise calibration uses max_i |c_i-s_i|/scale_i; relative calibration uses max_{i!=j} |(c_i-c_j)-(s_i-s_j)|/scale_ij. Both use the maximum of nine context scores for the nominal 90% construction. Report unsigned intervals and the corresponding upper-score/upper-regret selection separately. No Gaussian or Bayesian uncertainty claim is made.

Physical replays continue the whole 25-step candidate even after a native first hit, retaining both first-hit and terminal metrics. Actual controllers stop at the first native hit. Exact source history restoration precedes every replay. Ties in selection follow stable shortlist order; raw best retention includes the final mean, which wins exact ties with sampled plans. Shortlist distinctness is tested on clipped physical commands, so action-equivalent duplicates cannot consume its slots.

The graph is reconstructed from source observations using the author recipe; it is not claimed to be the authors' exact stored graph. Mapped-source column-integrity attestations and independently checked metadata/action hashes are distinguished from a full independent redownload of the original compressed archive.

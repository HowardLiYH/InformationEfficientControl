# Measured-input budget proposal

**No larger campaign is authorized or executed by this calculation.** All timings are from the three frozen development sources on the recorded CPU. Whole-campaign costs are extrapolations.

| Block | Proposed trajectories | CPU hours before reserve | Role |
|---|---:|---:|---|
|U/G main|720|29.97|core|
|U continuation estimates|2,560|67.71|core|
|G continuation sensitivity|512|14.45|core|
|fresh-seed single-decision assessment|640|16.93|core|
|cadence controls|32|3.91|discriminating controls|
|horizon controls|48|3.12|discriminating controls|
|UU/UG controls|64|3.07|discriminating controls|
|repeated E/J selectors|32|1.27|discriminating controls|
|true-physics controllers|4|1.43|discriminating controls|
|128-seed precision subset|768|19.04|optional precision|

Input preparation, eligibility, matched-pool generation and analysis allowance: **2.10 hours**.
Core plus discriminating controls, including a 25% resource reserve: **179.96 CPU hours**.
Including the optional precision block and the same reserve: **203.76 CPU hours**.
An explicitly smaller, published-pairs-only main U/G cohort (all 33 original evaluation pairs, retaining the 16 continuation contexts and every specified control) would cost **152.80 CPU hours** with reserve. The other 87 locked identities would remain unopened; this changes the target cohort and power, not its membership. It is a separate resource option requiring review, not an outcome-based fallback.

The continuation block is scheduled first after its necessary reference trajectories. No positive-result gate is used between its fixed comparisons. Calibration reservations remain unopened.

Observed wall/CPU ratios for compute-heavy runs range from 1.03 to 2.00 (median 1.08). Calendar time can be longer still if the machine is unavailable. This is a one-worker CPU-hour budget, not a promise of equal elapsed hours.

| Streams at one configuration | Zero-hit one-sided 95% upper bound | Four-candidate upper bound (Bonferroni) | Approximate paired 80% detectable effect at discordance .3 |
|---:|---:|---:|---:|
|8|0.312|0.422|0.542|
|16|0.171|0.240|0.383|
|32|0.089|0.128|0.271|
|64|0.046|0.066|0.192|
|128|0.023|0.034|0.136|

These approximations expose limitations; they are not prospective power guarantees. Thirty-two streams target large local differences. Fresh 16-stream assessments are unbiased conditional on the estimation-based selection but imprecise at an individual state. Report paired counts/intervals, source-level heterogeneity and all failed assessments. The optional two-context 128-stream extension is fixed by metadata, not selected after seeing favorable estimates.

Type-weighted working-record forecast: **2.84 GiB**, or **3.55 GiB** with record reserve. Including Git/temporary packing and 300 MiB transport allowance gives a conservative **10.96 GiB incremental envelope**, separate from the existing 5 GiB raw-free reserve. No full dataset or rendered-candidate archive is included.

Native-margin physical-search timing subtracts measured image rendering/encoding/NGC work; that optimized implementation is not yet measured. Realized-NGC physical search retains it. Both require full-controller implementation audits before evaluation. Full-horizon cost projections intentionally omit savings from remaining-budget clipping. All detailed formulas, rates, assumptions and fixed source IDs are in forecast.json and proposed_design.json.

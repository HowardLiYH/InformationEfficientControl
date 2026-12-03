# Development-only profiling results

Continuation estimates are conditional on the frozen D0 prefixes and continuation controller; these 32 rollouts are not 32 source episodes.

|Prefix|Continuation|Successes|Estimate|95% exact marginal interval|Mean CPU s|
|---|---|---:|---:|---|---:|
|U|U|0/8|0.000|[0.000,0.369]|116.98|
|U|G|0/8|0.000|[0.000,0.369]|118.11|
|G|U|0/8|0.000|[0.000,0.369]|121.28|
|G|G|0/8|0.000|[0.000,0.369]|116.39|

Intervals are exact under the declared independent Bernoulli-stream model and marginal across configurations. The fixed PRNG seed bank is a Monte Carlo approximation, not a proof of independence or certified physical unreachability. Empirical-max regret is descriptive and not a simultaneous certificate.

|Context|Controller|H/r|Budget|Selector|Success / first hit|Queries|Terminal / min margin|Sequence scores|CPU s|
|---|---|---|---|---|---|---:|---|---:|---:|
|D2|U|25/25|query|E|False / None|8|3.3711 / 3.2861|72008|140.73|
|D0|G|25/25|query|P|False / None|8|7.4154 / 6.6782|72008|149.24|
|D0|U|25/5|episode|P|False / None|40|6.1023 / 5.4329|72008|153.83|
|D2|U|25/25|query|P|False / None|8|3.3347 / 3.2861|72008|150.04|
|D0|U|25/5|query|P|False / None|40|9.9278 / 8.0449|360040|726.94|
|D2|U|25/25|query|J|False / None|8|9.0902 / 8.8514|72008|145.01|
|D0|U|25/25|query|P|False / None|8|8.5158 / 7.5688|72008|150.45|

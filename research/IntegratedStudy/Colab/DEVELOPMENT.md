# Free Colab development and cold recovery

Production remains fenced on Mac and AWS. The notebook runs one D0 development worker, one numerical thread, and the existing effective actions, goal, observation history, CEM populations, retained mean/best rule and native episode termination. Its only prospective execution path is disabled by construction. The 99 Mac jobs, 3,691 published hashes and 35,959.558318 charged CPU seconds retain their original provenance. A GPU-only primary analysis would need 1,704 same-platform jobs, including 99 historical-group dependencies. Existing outcomes retain their inspected status.

**December 3 execution update.** Cold recovery passed on two T4 VMs. All nine development jobs completed. On discovering Pro-unit metering, execution paused. The user authorized at most 0.5 additional existing units for FN and FE. The final runtime released automatically. Check allocation and billing mode before any new connection. [Measured results and recovery evidence](T4_RECOVERY.md)

## Development comparison

| Work | Fixed input and purpose |
|---|---|
| Archived candidate replay | D0, original eight U candidates. Verify native actions, flags, contact reconstruction, historical images, fixed costs and terminal embeddings before interpreting timing. |
| U, G and cold restart | D0/442, 200 actions maximum, 9,001 scores per query. End the dedicated VM after the first verified U query. Resume in a new VM, then compare all trajectory, candidate and RNG arrays with fresh U in that environment. |
| Longer queries | D0/442, initial H50 and H75, 9,001 scores each. |
| Continuation | Archived D0 U prefix, U/7442. Repeat replanning through the native stop. |
| Physical controllers | Same archived D0 50-action history, FN and FE, 225,025 candidate simulator steps each. FE renders and encodes actual outcomes. |

PyTorch performs FP32 vision, batched latent transitions and NGC scoring on the GPU. CEM proposal draws and elite updates use the frozen CPU generator. Physics, contact replay, and the prior's small head use CPU. Rendering and action mapping preserve the source implementations. CUDA deterministic kernels and disabled TF32 are part of this pilot. Record hardware, driver, package versions and memory before comparing timings. Multi-worker physics might help FN throughput, but would change the single-worker contract. Each candidate requires its own exact contact reconstruction, stable index and deterministic reduction. No parallel speedup is credited.

## Durable execution

The approved private GitHub repository is the persistent destination. The notebook fetches only the development files and the stored graph. It downloads the public LeWM checkpoint at its immutable revision and validates all staged hashes. The 44 MiB source/graph bundle is shared by all runtimes. There is no dataset archive or Google Drive synchronization dependency.

At every executed planning query, the frozen engine saves its planner streams, action prefix, states, native flags and next observation-history digest. The adapter also saves the simulator's replay recipe including contact history, last frame, prior goal cache and Python, NumPy, Torch CPU and CUDA RNG. On restoration it rebuilds contact state and checks observations and pixels before continuing. A completed episode carries hashed search, pool and trajectory files. For expensive physics searches the active CEM journal also goes to durable storage every five iterations. Ordinary neural search can lose the current query. Every checkpoint and job completion uses a single non-forced commit on private main. A readback of the remote ref acknowledges the commit. A clean checkout verifies SHA-256 payloads and native completion markers before it advances. Native Git reuses identical blobs. A stale write, push failure or ambiguous receipt stops the worker. Reopen from private main to reconcile it.

Only one development owner may reserve work at a time. The two production hosts stay fenced. After an unexpected VM loss, verify the old VM ended in Colab **Runtime → Manage sessions** before confirming its exact outstanding owner. The abandoned reservation is charged conservatively. A different GPU, CPU model, driver or numerical package signature blocks continuation of the matched group. Retain its partial record and either obtain a compatible assignment or review an explicitly labelled whole-group rebuild. The first cold restart requires a different VM identity. No unattended reconnect or idle workaround is used. Free allocations can change or stop. [Colab FAQ](https://research.google.com/colaboratory/faq.html)

## Resource accounting and decision

Bound development to 5,400 additional billed CPU seconds including unresolved reservations. Maintain the cumulative 180 CPU-hour cap, the 10-hour audit allowance and at least 5 GiB raw free scratch. The conservative reservation per in-flight segment is 450 CPU seconds. Time every completed segment with process/child CPU, elapsed wall, CUDA stream intervals, peak CUDA allocation and process RSS. Stream intervals cover the timed accelerator work and host submission gaps. They do not measure hardware utilization. Count scientific evaluations, latent transitions and physical steps from the immutable per-query records. Calendar time also includes notebook setup, queueing, account limits, downtime and publishing. The measured pilot cannot establish free capacity for an entire campaign.

The original CPU-only forecast is 110.06 cumulative hours on the Mac, including the inherited charge and 10-hour audit allowance. Full EC2 migration projects 186.11 hours using the previous workload model. Mac D0 U measured 150.45 episode CPU seconds, or 205.64 seconds end-to-end including worker setup. EC2 measured 242.89 episode CPU seconds and 252.65 service CPU seconds. Its archived service record supplies no matching elapsed wall time. Mac D0 G measured 202.19 seconds end-to-end. Matched T4 measurements are available for all nine development jobs. After the final verified development job the notebook computes a workload-weighted forecast from observed controller timings. Preserve CPU, allocated-GPU wall hours, CUDA stream time and scientific query counts separately. Any GPU production or parallelism requires a reviewed contract.

A verified free allocation would have zero service cost. The observed T4 allocation consumed existing Pro units. A persistent A5000 would remove free-tier scheduling gaps, with cost equal to the live hourly offer times running wall hours plus storage. Confirm the exact GPU offer, volume and CPU allocation before considering rental. A Colab T4 measurement cannot establish A5000 throughput. Runpod lists cloud prices starting around $0.16/hour community and $0.27/hour secure on its A5000 page. No rental has been made. [Runpod A5000](https://www.runpod.io/gpu-models/rtx-a5000)

## AWS preservation check on December 3

Ohio console showed the named m7i-flex.large stopped, no allocated Elastic IPs, running instances, owned snapshots, load balancers, dedicated hosts or capacity reservations. The single encrypted 50 GiB gp3 system volume remained attached, at included performance of 3,000 IOPS and 125 MiB/s. At $0.08/GB-month, retention costs about $4/month before credits. The disabled systemd unit and root-owned release gate were last checked on-host before shutdown. The stopped guest cannot provide a new systemctl reading. Browser approval rejected the billing dashboard's broader settings origin. Current invoice, credit balance and unrelated account-wide charges remain unverified. [AWS stop semantics](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Stop_Start.html) · [EBS pricing](https://aws.amazon.com/ebs/pricing/)

## Review boundary

A bare-remote test exercises a killed writer, conflicting claims, stale pushes, corrupt artifacts, GPU-signature changes, abandoned reservations and skip-on-completion. That test provides no evidence of CUDA runtime correctness. The deliberate Colab VM deletion, second-VM restoration and fresh trajectory comparison passed. The completed forecast is 75.46 active T4 wall hours on the central workload estimate. Keep production paused.

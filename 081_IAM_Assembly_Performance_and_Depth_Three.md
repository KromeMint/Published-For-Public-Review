# IAM assembly checkpoint 081 — Matched-load optimization, dense processing and depth-three integration

Robert Aaron Lee Stewart · Prime Framework / IAM · 16 December 2026

**Status:** executed software benchmark of the assembled 080 reference; AI-assisted, not peer reviewed. No new foundational claim, physical timing, or silicon resource measurement.

## Engineering changes

Reuse the exact 080 geometry, signed contact predicate, recursive chart, moment process, and substitute systematic 10+7 mod-30 protection matrix. Specialize the fixed parity row expressions into straight-line arithmetic at initialization, preserving the existing syndrome map, correction/rejection conditions and all scheduled scrub operations. Serialize and deserialize the same journal format using sized Uint8Array buffers and views instead of repeatedly building dynamic arrays. The original encoder and journal remain selectable for matched comparisons. The generated codec was compared against its original implementation at 34,816 scalar/syndrome checks per execution; the original exhaustive 493 single and 114,376 double syndrome checks also remain. No protection checks or modeled recovery stages are removed in the matched stress workload.

Four independent paired experiments were executed. Each pair begins with the same deterministic opening state. Final protected arrays were compared directly byte-for-byte, not by hash, including parity, process-age metadata and payload; final relative clock and moving root labels were compared exactly. A fault-free control disables deliberate injections and interruptions but retains scheduled scrubs, encoding, journal and postimage checks. The dense mode additionally commands a local instance of the existing coupled event at every noncrossing host on each tick. These local commands are explicit stress operations, NOT additional native seam eligibilities. The actual AB crossings and signed scalar contact predicate remain unchanged. Operations are serialized; no claim of physical concurrency or port saturation. The deeper case expands two existing depth-two hosts to depth three and adds actual depth-three target writes, preserving the original chart and shared process.

## Results

| Run | Model ticks | Recursive nodes | Independent payload coefficients | Transactions | Resident loop ms | Transactions/s |
|---|---:|---:|---:|---:|---:|---:|
|Original, stress|180|17496|2189376|15948|15986|997.6|
|Optimized, same stress|180|17496|2189376|15948|6195|2574.3|
|Optimized, clean|180|17496|2189376|15948|5661|2817.2|
|Optimized, dense stress|180|17496|2189376|39060|11445|3412.8|
|Optimized, dense depth-three stress|60|71496|3053376|13020|4156|3132.8|

Matched stressed loop 2.580x faster in this paired execution (15986 to 6195 ms), with identical 2456745 syndrome scans, 13282 simulated interruptions, 2673828 postimage comparisons, and 3840912 exact final byte comparisons. Scrub time 5187 to 1580 ms; event/root/relative contact loop 10797 to 4613 ms. Clean versus stressed optimized states also match exactly across 3840912 bytes. The repeated optimized stress run measured 6424 ms, indicating timing variation. These are wall-clock software observations in the available JS runtime, not controlled silicon benchmarking, no CPU pinning or broad confidence intervals. Setup excluded, scrub and all normal runtime checks included. Checked-mode timings also include the independent oracle and periodic full audits. No claimed physical throughput.

Dense 180-tick workload: 15768 actual modeled AB crossings plus 23112 commanded local events, 180 signed relative exchanges. 39060 total protected transactions; 32538 modeled interruptions; 3004 corrected journal singles; 2121 rejected journal doubles; 15325632 full decoded scalar comparisons against materialized reference (every 30 ticks and opening). The resident run has 3840912 exact final byte matches with checked mode.

Depth-three 60-tick workload: two depth-three roots (27,931 nodes each), ten depth-two roots and 204 depth-one roots, 71496 total moment vectors. 58 actual selected deepest-level writes, 38069 chart updates and 13020 transactions. 9160128 full decoded scalar comparisons with materialized reference. 5676912 final byte matches between checked and resident modes. The moment population grows 4.086x relative to the baseline, not every carrier expanded. The dense depth-three rate is measured over a shorter run than dense depth-two; it is indicative, not a controlled scaling coefficient.

| Resident resource | Baseline/dense | Expanded |
|---|---:|---:|
| Independent mod-30 coefficients | 2189376 | 3053376 |
| Protected typed-array bytes | 3840912 | 5676912 |
| Peak encoded journal bytes | 680 | 680 |

Total 17199648 byte comparisons across the four distinct paired comparisons (repeated state counted per comparison), plus 960 exact final pose/root label comparisons. All final assertions passed. Double-symbol faults require trusted replay. Geometry, metadata, journal overlay, transient initialization, scratch, runtime and reference buffers excluded from resident byte counts. No actual power-loss, concurrency or physical port qualification. The prior atlas/cadence and original native parity source gaps remain. Existing substitute ECC adapter and conditional interface choices unchanged. Math and IAM Compute unchanged.

## Reproduction

[Executable](Dynamic_Memory_Verification/verify_081_performance.js) contains the two executed source variants and the four-pair exact comparison driver. Run with argument matched, clean, dense, deep, or all. [Results](Dynamic_Memory_Verification/verify_081_performance_results.json) retain all run counts and measured times. Next engineering work: optimize repeat chart materializations and journal decode on matched runs, and qualify all-host depth-three resources; do not equate dense commands with physical seam eligibility.

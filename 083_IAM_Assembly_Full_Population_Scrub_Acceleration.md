# IAM assembly checkpoint 083 — Full-population scrub acceleration

Robert Aaron Lee Stewart · Prime Framework / IAM · 16 December 2026

**Status:** executed software optimization of 082. AI-assisted; not peer reviewed. No changes to underlying geometry, payload arithmetic, ECC matrix, scrub cadence or modeled recovery contract. Not a silicon or actual power-loss qualification.

## Engineering objective

Checkpoint 082 identified the full-population protection scan as the dominant cost at 216 depth-three hosts. Retain the same 6,033,096 independently populated moment vectors, 98,438,976 independent mod-30 coefficients across five classes, and 208,371,312 protected resident bytes. All 216 hosts execute on every model tick. Run 30 ticks with the same seed, local commands, exact relative contacts, fault injections, recovery and full scrub. No new foundational research or extra seam eligibility is claimed.

The existing substitute systematic 10+7 code remains unchanged. The original scrub constructed a subarray and a string-keyed fault-harness lookup for every 17-symbol word. The optimized scanner evaluates the same seven parity equations directly at offsets in the bank array. If all check symbols match, the syndrome is zero and the scan is complete. If any check fails, use the original full syndrome decoder, single-error correction and double-error rejection path. A clean codeword is not skipped or inferred from a dirty bit. Nonzero syndrome still receives the complete original decoder. This is a software layout/loop optimization, not an additional native mathematical code.

For valid mod-30 words, parity equality row by row is exactly equivalent to a zero syndrome: each check residual is zero modulo 30 iff its check symbol equals the canonical reduced sum. Short-circuit evaluation on nonzero residuals does not change the complete subsequent diagnosis. The checker compares the offset predicate with the original syndrome test on 18,432 generated clean/modified words at nonzero offsets. Existing exhaustive 493 single and 114,376 double syndrome checks and 34,816 codec comparisons remain enabled. The fault-harness lookup moves to the nonzero path; after scanning each bank, the checker independently verifies every injected fault's restored word and checks the number of encountered injected faults.

## Matched comparison

For each bank at the actual full-population scrub boundary, save the same faulted bytes and counters, run the original scan and retain its repaired bytes and resulting counters. Restore the faulted bank and counters, run the optimized scan, then directly compare every byte and the counters. No hash is used for this paired scan comparison. Original and optimized scan timings exclude snapshot, restore, exact comparison and separate postscan injection verification; the paired full loop includes those costs. The bank order is fixed (original then optimized); no randomized timing order or repeated trial distribution is claimed.

A second execution runs only the optimized scrub without the paired verification snapshots. Both executions match the preceding 082 resident run in both rolling fingerprints per bank across all 220 banks, and exactly match all 240 final clock/root registration labels. These cross-run fingerprint comparisons are not bytewise equality. The paired scrub comparison itself is exact across the entire resident population.

## Results

| Measure | Count |
|---|---:|
| Full scrub words per run | 12257136 |
| Exact paired post-scrub byte comparisons | 208371312 |
| Independently checked injected fault outcomes per run | 600 |
| Field singles corrected | 300 |
| Field doubles detected and restored by trusted replay | 300 |
| Journal singles corrected | 500 |
| Journal doubles rejected | 353 |
| Protected transactions | 6510 |
| Modeled interrupted transactions | 5419 |
| Actual deepest-level writes | 2961 |
| Hosts with deepest writes | 216 |
| Selective forward advancements | 45851 |
| Recursive chart updates | 21889 |
| Journal postimage comparisons | 1188232 |

All final assertions passed. Original and optimized scrub counters are identical in every bank. Every comparison passed. The optimized-only run preserves the same fault and processing counts as 082.

| Timing | Original | Optimized |
|---|---:|---:|
| Paired scan only (ms) | 15059 | 7630 |
| Full scrub including fault harness (separate runs, ms) | 17703 | 7622 |
| Resident tick loop (separate runs, ms) | 20167 | 9661 |
| Event/root/contact portion (separate runs, ms) | 2463 | 2039 |

Matched scan acceleration 1.974x. The optimized scan checks 1615757 codewords/s; equivalent resident-byte coverage 27.47 MB/s, not memory-bus bandwidth. The standalone optimized loop measures 673.84 protected transactions/s including scheduled scrub. The separate 082 resident loop measured 322.80 transactions/s; ratio 2.09x. The scan still takes 78.9% of the optimized loop. Wall-clock JS measurements, no CPU pinning, warmup control or repeated trials; separate-run loop ratio is indicative rather than a rigorously isolated performance coefficient. Initialization (61013 ms) and final fingerprints excluded from loop timing. The paired run's extra snapshot/compare cost must not be confused with operational performance. All protection scans remain scheduled at the same boundary, with no change in detection interval.

## Limits and next engineering gate

The same 208,371,312 resident typed-array bytes and 731-byte peak encoded journal remain allocated. Temporary scratch, geometry, runtime, oracle and fault-harness data are excluded. The original native parity source gap and conditional scalar/AB interface remain as in 082. Field and journal double errors still require trusted replay. No physical concurrency, actual fault independence, hardware clock rate or durable recovery is asserted. This workload is 30 ticks, not a full 180-tick route recurrence. A future engineering test may use bounded distributed scanning, but must preserve per-word maximum detection latency and collision/recovery semantics, not just total scan count. Depth five across all hosts would require over 184 billion bytes of recursive protection arrays in the current representation and is not tested. Math and IAM Compute remain unchanged.

[Executable](Dynamic_Memory_Verification/verify_083_scrub_throughput.js) · [Results](Dynamic_Memory_Verification/verify_083_scrub_throughput_results.json) · [082](082_IAM_Assembly_All_Hosts_Depth_Three.md).

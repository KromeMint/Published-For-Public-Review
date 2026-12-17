# IAM assembly checkpoint 084 — Phase-distributed protection and bounded detection latency

Robert Aaron Lee Stewart · Prime Framework / IAM · 16 December 2026

**Status:** executed software engineering extension of 083; AI-assisted, not peer reviewed. No new geometric capacity claim or physical clock/port qualification.

## Design and detection bound

Keep all 216 depth-three hosts, five memory classes, 98,438,976 independent mod-30 coefficients and 208,371,312 resident protected bytes. The existing substitute systematic 10+7 code, chart, route, scalar contacts and modeled event journal are unchanged. Partition each bank of n codewords into 30 contiguous stripes: stripe p contains indices floor(np/30) through floor(n(p+1)/30)-1. Scan stripe (t-1) mod 30 after processing at tick t. The endpoints telescope, so each word occurs in precisely one stripe per 30 ticks. A persistent detectable fault injected after a scan is inspected again within 30 ticks, provided every scheduled stripe finishes, bank layout and phase remain valid and no later corruption cancels or changes the error into an undetectable pattern. This is a standard rolling scrub, synchronized with the model clock, not a new native geometric theorem or evidence of physical parallelism. No per-word age table is added. The existing saved process ages remain.

Ordinary access checks the actual resident codeword before its use; a nonzero syndrome triggers the existing diagnosis, correction or rejection. Transaction-overlay reads refer to already staged postimages. Fault injection is restricted to serialized tick boundaries, never mid-commit. Double-error rejection requires trusted replay; an unknown unrecoverable word stops execution. No claim of detection of arbitrary multi-symbol faults, autonomous restoration or an independent durable recovery source. Existing journal fault campaign continues. No guarantee in wall-clock time if execution stalls.

## Executed test

Run 60 ticks, dense processing on every host, no resets. Inject 20 field codeword faults after each tick from 0 to 29 (300 singles and 300 doubles in total), using a separate deterministic injection stream and all five classes. Fault locations can be in future stripes and may remain corrupted across ticks. No further field faults in ticks 30–60, allowing the test campaign to drain. The harness avoids overlapping pending faults in the same codeword. Two deliberate access fixtures at opening and two just-scanned stripe fixtures exercise read-time recovery and long latency. The fault map carries preimages solely for validation/trusted replay, not ordinary access or deciding which codeword to check. This stress schedule differs from 083, which injects and immediately scrubs at a common boundary. The 60-tick run is not a full 180-tick AB recurrence.

Run checked and resident-only separately. Checked mode retains independent logical points and direct-step matrix powers as in 082, compares every recursive chart coefficient and parity block at the final clean boundary, and checks the four other full fields. Resident mode has no live oracle payload. The final two noncryptographic rolling fingerprints per bank and exact root/clock labels match across both modes; this cross-run comparison is not exact bytewise equality. The checked chart audit is exact, using the shared bulk encoding routine as in 082.

| Measure | Count |
|---|---:|
| Full-population scheduled inspections | 24514272 |
| Stripe partition endpoint checks | 6600 |
| Minimum words per tick | 408556 |
| Maximum words per tick | 408774 |
| Injected field faults | 600 |
| Corrected singles | 300 |
| Rejected doubles, trusted restoration | 300 |
| Detected by normal access | 93 |
| Detected by scheduled scan | 507 |
| Mean observed detection latency (ticks) | 13.535 |
| Maximum observed latency (ticks) | 30 |
| Faults reaching 30 ticks | 21 |
| Pending faults at completion | 0 |
| Protected transactions | 13020 |
| Modeled interruptions | 10870 |
| Journal singles | 1001 |
| Journal doubles | 707 |
| Deepest-level writes | 5895 |
| Hosts receiving deepest-level writes | 216 |
| Exact recursive chart component comparisons | 96529536 |
| Full recursive parity checks | 12066192 |
| Full other-field comparisons | 1909440 |

All assertions passed. Field fault counts for this checkpoint are under roll, rather than the legacy assembly class-specific counters, which are unused. No fault missed the 30-tick deadline.

## Timing and scope

Resident-only loop 15865 ms, including 12273 ms scheduled scan work and 3590 ms event/root/contact work. Maximum scheduled scan portion per tick 219 ms, maximum measured tick loop portion 281 ms. Checkpoint 083 reported a 7,622 ms full scrub at a single tick; 084's maximum scan portion is about 34.8 times shorter, an indicative comparison across separate runs with different fault schedules and timing scopes. Rolling distribution does not reduce the required number of periodic checks, and does not establish physical overlap. Resident throughput 820.7 protected transactions/s including scheduled scanning, versus 083's 674 in a shorter, differently faulted workload. No controlled speedup claimed. Initialization 49223 ms, final fingerprinting outside loop. No timing repeat distribution, CPU pinning, silicon timing or real-time deadline guarantee. The journal and trusted replay assumptions remain unchanged; no actual power-loss qualification. Peak encoded journal 731 bytes. Geometry, metadata, temporary fault fixtures and scratch not included in resident byte count.

Math and IAM Compute unchanged. The original native parity source and physical atlas/cadence remain outstanding. Next gate: full 180-tick recurrence with rolling faults, and measure actual hardware protection bandwidth instead of extrapolating software results.

[Executable](Dynamic_Memory_Verification/verify_084_rolling_scrub.js) · [Results](Dynamic_Memory_Verification/verify_084_rolling_scrub_results.json) · [083](083_IAM_Assembly_Full_Population_Scrub_Acceleration.md).

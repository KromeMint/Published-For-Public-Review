# IAM assembly checkpoint 080 — Integrated endurance and resident-only execution

Robert Aaron Lee Stewart · Prime Framework / IAM · 16 December 2026

**Status:** executed software endurance benchmark extending 079. AI-assisted, not peer reviewed. No hardware timing, physical density, or new native seam qualification.

## Workload and comparison

Preserve the complete 079 reference: five protected fields, 216 hosts, six relative clocks, 2,189,376 independent mod-30 coefficients. Run 540 ticks (three AB recurrences), with no resets, scrub every 30 ticks, full oracle audits at opening and every 180 ticks in checked mode. This audit schedule intentionally samples complete route recurrences, so the stationary-transit sensitivity counter is zero; 079's nonreturn audit evidence is not replaced. An initial attempt at 1080 ticks in both modes in one execution exceeded the execution time limit; no result is credited. The final benchmark uses separate executions and three cycles per run.

Checked mode retains independent materialized point/moment arrays and advances them on every tick. Resident mode initializes identically, releases those arrays and skips their propagation, full oracle audits and reference-only checks, including the odd-field full permutation arrays. Operational geometric selection, chart access, protection, fault campaign, sparse journal, and recovery are unchanged. Both modes complete the same event and fault counts. The final 220 bank states are compared by two noncryptographic 32-bit rolling fingerprints per bank, covering 3,840,912 bytes. All fingerprints and all 24 clock registration labels and 216 root labels agree. This is NOT an exact bytewise comparison; the executable also supplies an optional local `compare` mode to execute both and compare all bytes directly, not executed here. Resident mode needs no live point-payload reference after initialization; transient initialization, geometry lookup arrays, fault harness preimages and recovery workspace still exist. Garbage collection and total host RAM were not measured.

## Executed results

| Measure | Count |
|---|---:|
| Model ticks per run | 540 |
| AB coupled events per run | 47304 |
| Signed relative exchanges per run | 540 |
| Protected transactions per run | 47844 |
| Simulated interruptions per run | 39932 |
| Full decoded scalar comparisons in checked mode | 8757504 |
| Cross-field moment comparisons in checked mode | 756864 |
| Explicit odd oracle symbol transports | 583200000 |
| Explicit transit/oriented oracle symbol transports | 433900800 |
| Eager moment-node reference steps | 9447840 |
| Resident-only forward advancements | 233272 |
| Resident-only chart reads | 281522 |
| Resident-only chart updates | 140680 |
| All-field scrub scans per run | 4066848 |
| Field singles corrected per run | 5400 |
| Field doubles detected per run | 5400 |
| Journal singles corrected per run | 3680 |
| Journal doubles rejected per run | 2598 |
| Journal postimage comparisons per run | 8024629 |
| Incorrect expected journal epochs rejected per run | 1649 |

All final assertions passed. Geometry recurrence is not a payload return claim; writes continue across wraps. Journal and field double errors require trusted replay, as in 079. Fault/recovery counts refer to modeled serialized interruptions, not real power loss.

## Measured software timing

| Wall time (ms) | Checked | Resident-only |
|---|---:|---:|
| Setup | 2450 | 2085 |
| Tick loop | 121973 | 45773 |
| Reference propagation in loop | 60090 | 0 |
| Full audits, including opening | 20544 | 0 |
| Scheduled scrub and injected field faults | 15492 | 15618 |
| Event/root loop and relative contacts | 30865 | 30154 |

Date.now measurements from one run per mode in separate JavaScript tool executions, millisecond resolution, no controlled warmup, CPU pinning, repeated trials, or physical throughput comparison. Checked full audit time includes an opening audit outside the tick-loop time. Event time includes validation, fault-injected journaling and recovery. Resident loop rate 11.80 model ticks/s and 1045.2 modeled protected transactions/s. Checked/resident tick-loop time ratio 2.66:1 is a reduction in verification overhead, not a general algorithmic or hardware speedup. Resident event/root loop and contact work takes 65.9% of loop time; the scrub/fault campaign takes 34.1%. These are the measured bottlenecks. Resident-only advances selected chart vectors, not full payload populations at each tick; global periodic scrub remains.

Protected resident arrays 3840912 bytes; peak encoded journal 680 bytes. Excludes geometry tables, metadata, ECC syndrome lookup, source, overlay, scratch, fault harness, temporary initialization arrays and runtime overhead. Not a physical memory-density measure.

## Engineering continuation

Benchmark the existing arithmetic and journal path with a fault-free control and a matched stress workload, isolate actual encoding/decoding costs, and reduce redundant checks only where correctness is preserved. Do not restart foundational derivations. The original atlas mapping/cadence, native parity adapter, hardware ports and durable control recovery remain unqualified. No edits to Math or IAM Compute.

[Executed source and optional exact comparison harness](Dynamic_Memory_Verification/verify_080_endurance.js) · [Full results](Dynamic_Memory_Verification/verify_080_endurance_results.json) · [079](079_IAM_Assembly_Signed_Scalar_Relative_Contacts.md).

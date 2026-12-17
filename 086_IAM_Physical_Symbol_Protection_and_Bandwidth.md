# IAM assembly checkpoint 086 — Physical-symbol protection and bandwidth envelope

Robert Aaron Lee Stewart · Prime Framework / IAM · 16 December 2026

**Status:** executed bit-level software codec/packing qualification and analytical hardware bandwidth bound derived from the 085 assembled reference. AI-assisted; not peer reviewed. No physical implementation or synthesis result.

## Why this is the next gate

Checkpoint 085 completed the full modeled 180-tick AB recurrence at all 216 depth-three hosts, with 98,438,976 independent mod-30 coefficients. Its 12,257,136 protected words each occupy 17 bytes, for 208,371,312 resident array bytes. Scrubbing consumed 79.2% of the resident tick loop. A hardware implementation must distinguish physical storage, carrier computation, and physical protection bandwidth. Do not extrapolate a software benchmark into FPGA throughput or count geometric states as independent storage.

This checkpoint leaves the assembled 085 workload unchanged and qualifies a candidate physical encoding independently. It reuses the exact substitute 10+7 check matrix from 076–085, not the unavailable original native parity-row implementation.

## 1. Five-bit physical symbols

The alphabet Z/30 requires five physical bits, with raw patterns 30 and 31 outside its domain. The original mod-30 error model only injects admissible symbols. Its modular syndrome alone can alias an inadmissible raw value 30 with zero; ten explicit all-zero codeword witnesses reproduce this for the ten data coordinates. Thus physical decoding must perform an alphabet-validity test, not merely modular parity.

Use the same code, but reject/diagnose invalid patterns before ordinary decoding. When exactly one symbol is invalid, replace it provisionally by zero. If the syndrome is zero, zero is its unique candidate. Otherwise accept a correction only when the ordinary single-symbol syndrome points at that exact erased position. Revalidate the reconstructed canonical word. Reject two invalid symbols or an erasure plus a syndrome not explained by that erasure. Valid-symbol errors retain the existing original single-error correction and double-error rejection. The unchanged code has symbol distance at least four by the exhaustive nonzero and nonaliasing syndrome conditions, so one raw-symbol error is correctable and two errors in distinct symbols are rejected under this decoder. Two physical bit changes in one symbol can still be corrected. No guarantee for three or more changed symbols, concurrent faults in control, or arbitrary burst corruption.

Parity row sums can be reduced without general division: for these fixed nonnegative check rows, the maximum raw five-bit sum is 310. Apply conditional subtractions 240,120,60,30, verified exhaustively over that bounded range. This is a combinational arithmetic specification and software test, not synthesized gates or a timing claim.

## 2. Executed codec and packing battery

| Test | Result |
|---|---:|
| singleSyndromes | 493 |
| doubleSyndromes | 114376 |
| boundedReductionChecks | 311 |
| packedRoundtripSymbols | 69632 |
| packedIsolationChecks | 8190 |
| oneBitCorrected | 5440 |
| twoBitsSameSymbolCorrected | 10880 |
| twoBitsDifferentSymbolsRejected | 217600 |
| invalidReceivedCases | 25121 |
| rawSingleSymbolCases | 1054 |
| rawDoubleSymbolCases | 261392 |
| legacyInvalidZeroWitnesses | 10 |

Packed format is a continuous stream of 85-bit words (17 five-bit symbols), least-significant bit first within each symbol. Tested 4,096 codewords with all eight byte-alignment phases, checking neighboring-word isolation on replacement. For two distinct seeded valid base words, exhaust every raw single- and double-symbol replacement with 0..31, including invalid values. For 64 seeded valid words, enumerate every one- and two-bit flip at its actual packed position. Undo injected bit flips and check the complete packed sample at the end. All assertions passed. Raw-symbol and physical-bit trials overlap in what they establish; do not treat the summed counts as independent random trials. No full 085 packed-population integration, RTL simulation, hardware fault injection or measured physical memory bandwidth occurred.

## 3. Allocation and bandwidth envelope

For N protected words and w bits per word, minimal contiguous allocation is ceil(Nw/8). Independent byte-aligned banks incur up to one byte of padding per bank; the 220 existing banks have 54 bytes of total rounding overhead. A practical memory interface can instead choose 96- or 128-bit aligned words. Allocation excludes buffers, bus alignment above the specified word size, geometry, metadata, controller, runtime, journals and scratch.

AMD's [K26 SOM data sheet, functional overview](https://docs.amd.com/r/en-US/ds987-k26-som/Functional-Overview-and-Block-Diagram) specifies 4 GB, 64-bit wide memory at 2400 Mb/s per data pin. The resulting ideal peak is 19.2 GB/s, before refresh, arbitration, bus/controller inefficiency, ordinary compute traffic and repair writes. See also [K26 commercial module specifications](https://www.amd.com/en/products/system-on-modules/kria/k26/k26c-commercial.html) for the non-ECC DDR4 configuration. This is an external DDR-only read-traffic envelope, assuming every protected word is off-chip and must be read for each sweep. It is not a universal bound for locally resident/distributed physical storage.

For carrier tick rate f and full scrub deadline L carrier ticks, mandatory read bandwidth is at least B = S f/L for S bytes of protected memory, under the above assumption. A 250,000 tick/s engineering target is evaluated illustratively, not claimed to have been achieved. Maintaining the 30-tick model deadline requires a complete sweep every 120 microseconds.

| Layout | Bytes | Required GB/s at 250k ticks/s, L=30 | Ideal maximum ticks/s at L=30 | Minimum ideal L at 250k ticks/s |
|---|---:|---:|---:|---:|
| byte symbols | 208371312 | 1736.428 | 2764.3 | 2714 |
| 85-bit continuous | 130232070 | 1085.267 | 4422.9 | 1696 |
| 85-bit per-bank | 130232124 | 1085.268 | 4422.9 | 1696 |
| 96-bit aligned | 147085632 | 1225.714 | 3916.1 | 1916 |
| 128-bit aligned | 196114176 | 1634.285 | 2937.1 | 2554 |

Even optimal 85-bit packing requires approximately 1.085 TB/s of reads, or 56.5 times the ideal DDR peak, if all 98.4 million coefficients must retain a 30-carrier-tick scan bound. At ideal peak, one sweep needs 6.783 ms; at 250k carrier ticks/s that is at least 1,696 ticks (without compute or repair bandwidth). At 200 MHz with one word per cycle, an ideal pipeline would need 511 parallel checker lanes to sustain the target while ideal DDR could feed only about 9.04 such lanes. These are arithmetic ceilings and minimums, not resource estimates or a synthesized design.

## 4. Architecture decision

Decouple protection time from carrier tick rate: retain per-access validation and choose an independent patrol clock/deadline justified by physical fault rates and safety requirements, or use physically co-resident/distributed protection with sufficient independent bandwidth. The original 30-model-tick detection contract must not silently be relaxed and claimed equivalent. Packing cuts representation size by 37.5% for contiguous words but does not solve the bandwidth gap by itself. Actual achievable rate must be established by a controller-level test with burst reads, writeback, arbitration and measured bandwidth, then timing closure. Original native parity implementation, physical atlas enable, real persistence and actual FPGA implementation remain open. No modifications to Math or IAM Compute.

[Executed verifier](Dynamic_Memory_Verification/verify_086_packed_protection.js) · [Complete results](Dynamic_Memory_Verification/verify_086_packed_protection_results.json) · [Baseline 085](085_IAM_Assembly_Full_Expanded_Recurrence.md).

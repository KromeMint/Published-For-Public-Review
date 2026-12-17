# IAM-AI-001 — Continuous causal computation on the 600-cell carrier

Robert Aaron Lee Stewart · Prime Framework / IAM · 17 December 2026

**Version 1.0 | Preprint for public review.** AI-assisted. Exact algebraic theorems and previously executed event-simulation evidence; not peer reviewed. This paper establishes the transport foundation of the IAM AI research series, not a trained language model.

## Abstract

A continuously operating AI substrate needs to distinguish the evolution of a carrier from the logical ordering of information. We construct an exact two-sided stream over the binary icosahedral group, using the IAM golden quaternion carrier. The left and right cumulative products may advance independently. Ordered joins reconstruct every serial logical state without an indexed history of contexts, provided transport is reliable, causal order is preserved and bounded backpressure is enforced. We prove the signed 15-tick fold, 30-tick return, causal equivalence, bounded outstanding work and the limits of state-only historical reconstruction. A previously executed 120,000-output test supports the event model; no silicon or AI performance is inferred.

## 1. Definitions and exact arithmetic

Let φ=(1+√5)/2, φ²=φ+1, and let ψ=1−φ. A golden integer a+bφ is represented by the ordered integer pair (a,b). Addition is componentwise, and multiplication is

$$(a,b)(c,d)=(ac+bd,ad+bc+bd).$$

A unit quaternion q is represented by four such numerator pairs divided by 2. Use the Hamilton rules i²=j²=k²=ijk=−1, ij=k, jk=i, ki=j, with reversed products negated. The numerator of a product is the Hamilton product of the two numerator quaternions divided by 2, so the represented value is unchanged. No floating-point normalization is required for this closed carrier.

Define G=2I, the 120 unit quaternions of the regular 600-cell in this orientation: the eight signed coordinate units; the sixteen points (±1,±1,±1,±1)/2; and the 96 even coordinate permutations of (0,±1,±φ,±(φ−1))/2 with independent signs. This is the binary icosahedral group under Hamilton multiplication. Its group structure is the mathematical premise of the carrier, not a new classification theorem. The accompanying executable generates this set exactly rather than storing a multiplication table. The 24 order-five and 20 order-six elements are enumerated there; the following proof applies to any chosen a,b of respective orders five and six.

Let C(q)=aqb. Its inverse is C⁻¹(q)=a⁻¹qb⁻¹. A token is an ordered pair (a_n,b_n) of elements of G; it is a supplied geometric operation, not a learned text encoding. Time n indexes admitted tokens, whereas a physical or virtual event time indexes execution.

## 2. Theorem 1 — signed fold and exact recurrence

For every integer k, C^k(q)=a^k q b^k. In particular C^15(q)=−q and C^30(q)=q.

**Proof.** Induction gives the first identity for nonnegative k and inversion extends it to all integers. Since a has order five, a^15=1. Since b has order six, b³ has order two. In the real quaternions x²=1 implies (x−1)(x+1)=0 and hence x=±1; therefore b³=−1. Thus b^15=−1, proving the fold. Both powers at k=30 are the identity. If C^k(q)=q for any q in G, then q⁻¹a^kq=b⁻ᵏ. The order of this shared element divides both five and six, hence is one. Consequently 5|k and 6|k, so 30|k. Each carrier orbit has exactly 30 states. There are four such orbits for this fixed tick on 120 vertices. ∎

This fixed-generator orbit count is not the count of all IAM clock orientations. Varying input generators do not in general give a 30-token return.

## 3. Theorem 2 — two-sided causal factorization

For any seed q₀ in G, let the serial state obey

$$q_n=a_nq_{n-1}b_n.$$

Define L₀=R₀=1 and

$$L_n=a_nL_{n-1},\qquad R_n=R_{n-1}b_n.$$

Then q_n=L_nq₀R_n for all n.

**Proof.** The identity is immediate at n=0. Substitution of the induction hypothesis gives a_n(L_{n−1}q₀R_{n−1})b_n=(a_nL_{n−1})q₀(R_{n−1}b_n), by associativity alone. No reordering of noncommuting factors is used. The left and right chains therefore need only preserve their own sequence order. ∎

**Corollary — event-schedule confluence.** If each chain executes reliably in its own admitted order and the join consumes matching prefix versions, changing interleaving or tie order cannot alter the emitted quaternion sequence. It may change emission times.

**Proof.** Each prefix is uniquely determined by its ordered local input prefix; Theorem 2 uniquely determines the matching output. ∎

A join of latest available but unequal versions is not valid in general. With q₀=1, b₁=1 and a₁≠1, a left prefix at version zero paired with a right prefix at version one emits 1 rather than a₁. Thus causal matching is substantive, not an optional synchronization label.

## 4. Theorem 3 — ordered transport and bounded credits

Use one FIFO per side for incoming jobs and one FIFO per side for completed prefixes. Each side has at most one active job, and admission inserts one job on each side simultaneously. An output consumes the head of each ready FIFO. Let A be the count admitted, E the count emitted, and W≥1 the credit bound. Admit only if A−E<W.

**Proof of correctness and conservation.** By induction, each ready queue lists the completed, unconsumed versions in increasing order. Both queues have consumed exactly E versions, so whenever both are nonempty their heads are version E+1. Theorem 2 proves the joined result. For each side s let I_s count queued jobs, U_s count active jobs, and F_s count ready prefixes. Initially all are zero. Admission increases I_s and A by one; launch exchanges a queued job for an active job; completion exchanges active for ready; join decreases both ready counts and increases E. Consequently

$$I_s+U_s+F_s=A-E\le W.$$

Thus at most W unretired versions occupy each chain, with at most 2W job/prefix records across both sides, excluding seed, current accumulators, counters, scheduling and transport metadata. Under finite service times, fair service, a consuming output sink and reliable delivery, each finite admitted prefix eventually completes and can be joined. A permanent stall or failed delivery invalidates this liveness statement. ∎

No content-indexed context-history table is required for this particular join. FIFOs are still real storage; a finite W is not unbounded input acceptance. The reference event simulator uses host queues, a priority queue and counters, not autonomous physical clock circuitry.

## 5. State information and limitations

For fixed q₀, the final output q_n takes at most 120 distinct values. Hence it can distinguish at most log₂(120)≈6.907 bits of alternatives. For example, even if only the 24 order-five choices and 20 order-six choices are available per token, there are 480^n possible input histories; for any n≥1 they cannot all have unique final outputs. Keeping both cumulative group elements instead allows at most 120² possibilities, not arbitrary history. This counting argument concerns a final isolated state, not additional retained outputs or memory. Consequently this substrate alone is not a lossless long-context model. Subsequent papers supply matched rolling context and separately retained model state.

## 6. Previously executed verification

Source research dated 15 December 2026. The v0.2 FIFO executable uses exact quaternion operations, deterministic varying generators and three virtual service profiles. Each of 12 profile/window runs emitted 10,000 outputs compared with serial recurrence: 120,000 comparisons, reported all passing. Two seeds and two event tie policies additionally checked fixed-generator fold and return. The public verification files are copied from the source revision below; results here are transcribed from the recorded execution, not a new run on the publication date.

| Service profile (left/right) | W=1 | W=2 | W=8 | W=32 | W=1 / W=8 |
|---|---:|---:|---:|---:|---:|
| Varying 1–5 | 36001 | 30001 | 30001 | 30001 | 1.200 |
| Alternating 1 and 6 | 60001 | 35001 | 35001 | 35001 | 1.714 |
| Fixed 1 and 5 | 50001 | 50001 | 50001 | 50001 | 1.000 |

Elapsed times are virtual service units. W=8 reached peak outstanding 8 in every profile; 9,992 outputs in each profile were emitted before all inputs had been admitted, counting event ordering at equal timestamps. The 1:5 imbalance is an adverse throughput control: more buffering did not help. Joining and output are assigned zero virtual service time. The model's time origin is 1, with first input enabled at 2; these are scheduling choices, not a physical propagation derivation.

The improvement is ordinary pipeline overlap versus a deliberately serialized version of the same model. It is not a comparison to an optimized processor, GPU, transformer, or conventional pipeline. No learned representation, attention, language quality, full IAM RTL integration, measured power or real-time throughput is established.

## 7. Reproduction and provenance

From the AI directory, execute with Python 3 (standard library only):

```sh
python3 verification/iam_stream_fifo_v02.py
```

The script imports [iam_stream_v01.py](verification/iam_stream_v01.py); the tested FIFO implementation is [iam_stream_fifo_v02.py](verification/iam_stream_fifo_v02.py). The v0.1 indexed-join predecessor can also be run directly. Source history: [streaming proof and recorded results, 587b146](https://github.com/KromeMint/icosian-lattice-computer/blob/587b14666b0b71a515e38c20d4c7904b81cff387/research/streaming_substrate/README.md); [FIFO implementation, 957dd0b](https://github.com/KromeMint/icosian-lattice-computer/commit/957dd0bd7cb4a96dfca7468c391d6d7b8c6138d5). Public sources are pinned copies from revision 0dbcbe91e1ad6e5cb17b2266123a45ea6a426960; original source blobs ec5f5fe115cb91e2ae556b3ca41df529d434b053 (v0.1), d6eb3c5a0f1f8012ee5e0169809a8deaa34aecb0 (v0.2). The public copies permit reproduction without access to the development repository.

## 8. Conclusion

Independent left/right causal chains, exact signed carrier closure and ordered bounded transport provide a mathematically defined substrate for subsequent rolling context and continuous learning. The factorization holds in any group; the 30-state signed orbit and exact golden representation are specific to this IAM construction. No historical novelty claim is made for group associativity, FIFO pipelining or binary icosahedral geometry. The public-review contribution is their specific combination and verified prototype in this research lineage.

All rights reserved. Public review does not grant a license for reuse, training, or redistribution.
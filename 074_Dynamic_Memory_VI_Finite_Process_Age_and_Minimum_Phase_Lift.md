# Dynamic Memory VI — Finite process-age recovery and the minimum signed phase lift

**Robert Aaron Lee Stewart**  
Prime Framework / String Mathematics / Icosian Arithmetic Machine  
Public-review preprint 074 · 16 December 2026

**Status:** Exact algebraic theorem and executed modular reference. AI-assisted; not peer reviewed. No new physical clock, unqualified seam trigger or hardware memory-density claim.

## 1. Prior work audit: do not rediscover the clock

The December 12 [quotient long-return lift](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-12/IAM_QUOTIENT_LONG_RETURN_LIFT.md) already establishes exact prime-power returns of the 36-coordinate coupled quotient and a forward lift decoder for a known initial full-order fixture. The [underclock return scope](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-12/IAM_UNDERCLOCK_RETURN_SCOPE.md) already establishes conditional slow registered-edge schedules and combined periods 1800,21600,64800. The [December 15 interstation lineage read](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-15/IAM_INTERSTATION_LINEAGE_PHASE_READ.md) already recovers signed local phase modulo 330 and conditional B/C phase modulo 990 from current pose, launch reference and retained station lineage. Its bare-pose/center alias is retained as a negative control. The [atomic epoch qualification](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-13/IAM_ATOMIC_EPOCH_QUALIFICATION.md) distinguishes signed phase-family error detection from a trusted full transaction serial; complete recurrence cannot distinguish elapsed multiples of the phase period.

The new question is the interface between these existing results and deferred memory in 072–073: after arbitrary independent writes to the 16-component moment submodule, which age information actually needs to be retained to advance a payload exactly? A known full-order fixture is not a known arbitrary payload. The exact period of this 16-component operator must be distinguished from the period of the earlier 36-coordinate quotient. The proof below assumes that the observed phase and local process count are in the same matched-block units, or have a separately established conversion. The archived modulo-990 lineage observation is in its own specified stride model; the checker does not prove that one such stride equals one moment-process block.

## 2. Exact process periods

Reuse the unchanged operator F=B tensor L of 069 and 072, with

B=[[1,0,0,0],[1,1,0,0],[1,1,1,0],[0,0,1,1]],

L=[[0,0,-1,-1],[0,0,-1,-2],[1,1,0,1],[1,2,1,1]].

Let ord_m(A) be the least positive n with A^n=I over Z/mZ. For every k>=1:

| Modulus | ord(L) | ord(B) | ord(F) |
|---|---|---|---|
|2^k|15*2^max(0,k-2)|2^(k+1)|15*2^(k+1)|
|3^k|20*3^(k-1)|3^(k+1)|20*3^(k+1)|
|5^k|10*5^(k-1)|5^k|10*5^(k-1)|

Proof for B: the explicit Pascal formula in 069 has entries n, binom(n,2), binom(n+1,2), binom(n+1,3). They all must vanish modulo p^k. The n entry requires p^k dividing n. For p=2 this makes n-1 and n+1 odd, so the quadratic binomial requires one additional factor two; that suffices for all terms, including the cubic denominator six. For p=3 the cubic n(n-1)(n+1)/6 requires one additional factor three; that suffices for the remaining terms. For p=5 all denominators are units and n divisible by 5^k suffices.

Proof for L: the executable certifies the base orders 15 modulo 2 and 4, 20 modulo 3, and 10 modulo 5, by identity powers and nonidentity proper prime-divisor powers. It also certifies that L^15-I has exact 2-adic entrywise minimum valuation two, L^20-I exact 3-adic minimum valuation one, and L^10-I exact 5-adic minimum valuation one. For A=I+p^e M with at least one entry of M a unit modulo p, the binomial expansion gives A^p=I+p^(e+1)M modulo p^(e+2) for odd p and e>=1, or p=2 and e>=2. The valuation therefore rises exactly one each lift. Reduction forces the lower-level order to divide the upper-level order, and the new order divides p times the old order. Induction proves the displayed formulas for all k, not merely the sampled levels.

Proof for F: B is unit lower triangular, so each diagonal block of F^n is L^n. If F^n=I, then L^n=I, and the remaining blocks force B^n=I. Conversely simultaneous identities imply F^n=I. Its order is their least common multiple. For composite moduli, the Chinese remainder isomorphism gives the least common multiple of component orders. In particular ord_30(F)=180. QED.

## 3. Minimal phase lift for arbitrary payload evolution

Let an available cyclic observation be theta(t)=t mod P, and let the exact operator period be O. The current process action is determined by elapsed age modulo O, not by the absolute elapsed integer. Suppose a stored vector was last materialized at a and is requested at b>=a.

**Theorem.** For universal exact recovery of F^(b-a) from cyclic age, phase modulo P alone is sufficient iff O divides P. In general the number of additional distinguishable classes per fixed P-phase is

R=O/gcd(O,P).

Proof. The nonnegative ages with the same observed phase differ by multiples of P. Their operators form a coset of the cyclic subgroup generated by F^P, whose order is R. If R>1 there exist distinct operators at identical observed phase. Some coordinate basis vector distinguishes any two distinct operators. A metadata code that determines the operator for arbitrary independently written payloads, rather than one known trajectory, must distinguish all R classes. Conversely retain the quotient residue c(t)=floor(t/P) mod R together with theta(t). This reconstructs t modulo H=P R=lcm(P,O). Since O divides H, the difference of the two finite stamps yields the correct elapsed residue modulo O. This attains the class bound. QED.

The lower bound is for a universally valid, payload-independent phase-lift code, conditional on retaining the P-phase. It is not a lower bound for every possible memory algorithm: special payload stabilizers, known elapsed bounds, a direct process-residue code modulo O, or an eager representation can require different metadata. The combined stamp is finite, not a unique absolute epoch. It cannot establish transaction freshness after full recurrence or recover unknown input events.

For fixed P=990 in matched-block units, the table illustrates the actual consequence.

| Coefficient modulus | Exact process period O | Additional classes R | Additional fixed binary bits beyond saved P-phase |
|---:|---:|---:|---:|
|2|60|2|1|
|3|180|2|1|
|5|10|1|0|
|30|180|2|1|
|256|7680|256|8|
|59049|3542940|39366|16|
|4096|122880|4096|12|
|18446744073709551616|553402322211286548480|18446744073709551616|64|

The thirty-state case requires only one extra binary class beyond the saved 990-phase, if the phase-to-block conversion is qualified. The fivefold case requires no extra class. The 64-bit binary coefficient case requires 64 additional bits under this particular phase-lift convention; a narrow phase clock does not automatically give a narrow universal age code. These are encoding widths, not additional payload capacity or an actual allocated hardware clock. The saved base phase itself requires storage or an equivalent retained geometric relation; an observed current phase alone does not identify the saved phase after arbitrary writes.

## 4. Deferred writes without absolute saved time

At materialization retain (z,theta(a),c(a)). On access at b, compute the modular elapsed residue d as above and read F^d z. At a known additive write, materialize, add delta, and replace the saved finite stamp with the current one. Semigroup equality and F^O=I give exact equivalence to eager evolution for every ordered write sequence, even after arbitrarily many wraps. This still requires an available current finite stamp and a correctly retained old stamp per independently aged chart vector, or an equivalent encoding. It does not demonstrate an autonomous native wrap gate, a geometry-only register with no retained age relation, or a method of skipping an unknown contact. The clock state may be shared globally, but differing last-write ages cannot all be inferred from it without additional information.

## 5. Executed verification

The standalone checker uses exact BigInt matrices, regenerates F from its two factors, and independently exponentiates the full 16-dimensional operator. It tests all three operator orders for prime-power levels 1 through 12, the strict lift certificates, and eight selected coefficient domains including 2^64. All prime factors of the certified candidate orders are among 2,3,5, so the prime-divisor tests establish minimality for those orders. An initial exploratory order estimate for the ternary B factor omitted the cubic binomial denominator; its identity test failed. The corrected formula above includes that extra factor of three, and all final assertions pass.

- 248 proper-prime-divisor nonreturn checks.
- 7 same-phase nonidentity witnesses, selected as individual coordinate basis vectors; modulo five is the no-lift control.
- 512 wide elapsed-residue and full-state checks using generated up-to-128-bit opening times and gaps.
- 32768 scalar checks of eight independently written slots per domain against direct single-step eager propagation, 32 write events per domain.

The current finite stamps are generated from known reference time for the experiment; the code does not physically generate them from station geometry. There is no absolute saved timestamp per operational slot, but the finite stamps are explicit metadata. The full reference operator and oracle are ordinary indexed software. No timing, memory allocation or silicon throughput measurement is claimed. [Executable](Dynamic_Memory_Verification/verify_074.js), [complete results](Dynamic_Memory_Verification/verify_074_results.json).

## 6. Boundary and research direction

The existing geometric long-return proofs are not replaced. This is their resource-accounted interface with the specific 16-moment process used by the new dynamic-memory series. A finite phase plus a sufficient signed lift can replace absolute elapsed timestamps for this modular process, but arbitrary integer dynamics need not have finite order and arbitrary seam operations cannot be skipped using the autonomous period. A subsequent implementation must qualify the exact relationship between native station stride and process block, actual availability of the carry observation, per-node saved lineage representation, and fault-protected transaction epochs. IAM Compute remains unchanged.

Provenance: [069](069_Dynamic_Memory_I_Where_Equals_What_and_Forward_Acceleration.md), [072](072_Dynamic_Memory_IV_Commuting_Memory_and_Process_Acceleration.md), [073](073_Dynamic_Memory_V_Independent_Clocks_and_Signed_Contacts.md); archived quotient long return (blob 23aeca2317e2663fa610b56df249b35c91e068a0), underclock scope (blob 39806c11dab0b4c955e90eb4b46c402cb0b46279), station lineage (blob f1d3272a12174b0564787361781a22a6c06acb61), atomic epoch (blob c43f5d57f5fd2fbca8aca7d6e59193732bdd6bcb).

# Multiple-fault aliases and the shared-phase integrity boundary

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 039 · Version 1.0 · 16 December 2026

**Status:** Exact negative controls and recovery limits in the specified native coefficient encoding. AI-assisted preparation. Not peer reviewed.

## Abstract

A perfect single-qubit correction code can mistake a two-qubit error for a different single-qubit error. In the native realization of preprint 037 we enumerate all ninety weight-two Pauli faults: all produce nonzero syndromes, exactly six per syndrome, and single-fault correction maps all ninety to nontrivial logical errors, thirty of each logical Pauli class. Separately the common real/imaginary phase register has a qualitatively different fault model: a polarity reflection is complex conjugation and its exchange is conjugation followed by multiplication by i. Both preserve the real stabilizer syndrome of the code while altering arbitrary logical relative phase. No universal decoder can identify an unknown such fault from the code state alone. These are precise boundaries on repeated scrubbing and phase recovery, not assertions about physical error rates.

## 1. Exact double-error census

Retain the four standard five-qubit stabilizers and logical X_L=XXXXX, Z_L=ZZZZZ of 037. For a Pauli word W, let s(W) be its four commutation bits with the generators. Ignore overall Pauli phases when classifying logical errors. The syndrome is additive under multiplication modulo two.

There are binomial(5,2)×3²=90 weight-two words. For every such W, choose the correction E_s from the single-error syndrome table of 037. Then E_s W commutes with all stabilizers. Its action on the code is a logical Pauli, identified by its commutation bits with Z_L and X_L. A residual that commutes with both logical generators acts as a scalar on the two-dimensional code (the commutant of the two irreducible logical Pauli matrices is scalar).

**Theorem 1 (finite certificate).** Every nonzero syndrome receives exactly six weight-two words; none has zero syndrome. After applying the single-error lookup correction, the residual logical classes are

| Logical residual | Number of weight-two words |
|---|---:|
| Identity up to phase | 0 |
| X_L | 30 |
| Y_L | 30 |
| Z_L | 30 |

Proof: enumerate the ten distinct position pairs and the nine Pauli choices at each; compute syndrome by local anticommutation parity; multiply by the unique single-error word from the table; compute the two logical commutation bits. The exact companion script verifies the full counts. QED.

Consequently a nonzero syndrome detects every weight-two fault in this model, but does not identify one as weight two. Blind single-error correction converts it into a logical error with zero subsequent syndrome. A second perfect scrub cannot expose that residual logical operator. This is not a claim that all weight-two faults destroy every particular state; a logical Pauli can preserve some rays.

If two locations are known to have suffered a fault (an erasure-location flag), the code can correct arbitrary operators on those two known factors. Indeed products of operators supported on that known pair have Pauli expansions of weight at most two. Every nonidentity Pauli of weight one or two has nonzero syndrome by 037 and the census above, so its code compression is zero. The usual error correction criterion follows for that known support. Known location is extra information; it cannot be inferred from the ambiguous syndrome.

## 2. A separate shared-phase fault

The active block of 036 uses the binary e label for real and imaginary parts of every logical complex coefficient. In each pair write z=x+iy. The native signed operators on the shared phase channel are

$$
Z_e(x,y)=(x,-y),\quad X_e(x,y)=(y,x),\quad J=X_e Z_e.
$$

Thus Z_e z=conjugate(z), X_e z=i conjugate(z), and Jz=iz. Unlike the five data-factor Pauli errors, the first two operations are anti-linear with respect to the chosen logical complex structure. They are real orthogonal maps in the coefficient representation, not ordinary complex-linear logical quantum channels. Their fault relevance is as potential sign/register corruption of that representation, not as allowable antiunitary physical quantum gates.

All four stabilizers in 037 are real, and both integer codewords C0,C1 are real. Hence complex conjugation preserves the code and commutes with the stabilizer measurement. In particular it transforms alpha C0+beta C1 to conjugate(alpha) C0+conjugate(beta) C1, leaving every syndrome bit zero.

For an input C0+iC1, the reflection yields C0-iC1, an orthogonal logical ray. The exchange gives the same reflected ray up to global phase. The quarter-turn J by itself is only a global phase within a closed sector, although it may be a relative phase in a larger coherently coupled state.

**Theorem 2.** If either identity or an unknown common conjugation may have occurred, no state-only deterministic recovery, even an arbitrary function on rays, restores every logical input in this code.

Proof. Let v=C0+iC1 and w=C0-iC1. The observed state w could be an uncorrupted input w or a conjugated input v. The two inputs are distinct rays, so a function of the observed ray alone would have to give two different outputs for the same input. QED.

If an independent fault flag identifies conjugation, the real coefficient operation Z_e exactly reverses it. If a flag identifies exchange X_e, that exchange is its own inverse. Obtaining a reliable independent flag or phase reference is a separate engineering obligation. A reference consisting only of a global phase of an isolated state is not an observable calibration. No additional native reference is claimed to have been implemented here.

## 3. Signed clock faults versus complex-linear displacements

The physical label permutation T advances f,t,e together. Even powers preserve e and are complex-linear in this encoding; odd powers exchange e in addition to shifting the other residues. Thus the complex-linear sixty-shift model of 038 is not automatically a correction theorem for every signed T displacement.

For example T^15 fixes p,d,f,t and exchanges e. In the signed vertex geometry this is antipodality, but in the chosen real/imaginary coefficient convention it is X_e, not a common multiplication by -1. Conflating the antipodal label permutation with scalar multiplication on the coefficient representation would miss the phase fault. Its action on a quaternion fiber is yet another representation. The syndrome in 037 cannot distinguish this shared phase exchange from identity on arbitrary input.

The 038 displacement recovery and the 037 single-Pauli recovery both explicitly require a sound phase convention. Protecting the e register may require independently verified signed reference relations or a revised coefficient encoding. Such a mechanism must distinguish an unknown complex conjugation without reading or assuming the unknown logical phase.

## 4. Verification and scope

The [exact checker](Quantum_Verification/verify_038_039.js) enumerates all 90 weight-two errors, verifies six words at each nonzero syndrome and the 30/30/30 logical residual census. It also verifies the real codeword orthogonality that underlies the explicit conjugation counterexample. Fresh exact execution on 16 December 2026 confirmed the fault census; the phase boundary follows by the analytical calculation above.

No repeated physical scrub, phase reference, noise-rate estimate, or fault-tolerance threshold is asserted. The negative controls specify which faults require an additional recovery interface rather than merely another repetition of the same syndrome.

Related: [036 — address and phase representation](036_Native_Five_Logical_Bit_Address_Block.md), [037 — single-error recovery](037_Native_Five_Qubit_Error_Correction_and_Syndrome_Recovery.md), [038 — clock displacement recovery](038_Native_Clock_Displacement_Faults_and_Leakage_Recovery.md).

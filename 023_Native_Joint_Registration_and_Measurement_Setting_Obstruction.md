# Native joint registration and the obstruction to independent quantum measurement settings

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 023 · Version 1.0 · 16 December 2026

**Status:** Exact finite readout classification and conditional measurement theorem for a specified encoding and readout. AI-assisted preparation; not peer reviewed.

## Abstract

We investigate whether the IAM's full two-sided carrier operations can overcome the independent-local-gate restriction of preprint 022 by transporting a common joint measurement. Each of the two computational-bit observables has 450 distinct signed native conjugates. Its individually accessible strictly local observables are precisely the four signed choices ±X and ±Z. Nevertheless, of the 7,200 common native pre-rotations only 32 yield both observables strictly local to their designated subsystems, and all such cases give ±Z on both subsystems. No common pre-rotation realizes the other three local X/Z setting pairs. This is an operational obstruction specific to the present one-carrier tensor encoding, not a general no-go theorem for IAM quantum structure.

## 1. Joint registration model

Retain the specified coefficient encoding of preprint 021 and the signed 7200-element group G of preprint 022. Define the standard diagonal observables

$$
D_1=Z\otimes I,\qquad D_2=I\otimes Z.
$$

They are commuting symmetric involutions. For a common native pre-rotation U in G, the transported readout pair is

$$
A_U=U^T D_1 U,\qquad B_U=U^T D_2 U.
$$

They remain commuting involutions. If a normalized state s and the usual squared-coordinate registration rule are specified, the four joint outcome weights are

$$
p_{\alpha\beta}=\|P_{\alpha\beta}(U)s\|^2,\qquad
P_{\alpha\beta}(U)=\frac14(I+\alpha A_U)(I+\beta B_U),
\quad \alpha,\beta\in\{+1,-1\}.
$$

Because A_U and B_U commute, these are four mutually orthogonal rank-one projectors summing to I. The weights are nonnegative and normalized. Their marginals are the squared responses of (I+α A_U)/2 and (I+β B_U)/2. This is a valid joint geometric projection construction with an explicit quadratic readout, not a derivation of its physical probability interpretation.

A_U is designated-local when it is of the form A⊗I; B_U is designated-local when it is of the form I⊗B. A and B are required to be actual factors of the transported operators, rather than newly assigned axes.

## 2. Individual observable orbits

Each D_i is a two-sided multiplication by pure imaginary unit quaternions. In the notation R_b q=qb, D_1=L_-i R_i and D_2=L_-j R_j. For U=L_a R_b,

$$
U^{-1} L_p R_q U=L_{a^{-1}pa}R_{bqb^{-1}}.
$$

The 30 pure imaginary unit icosians form a single conjugacy class: the fifteen unoriented twofold axes of the rotational icosahedral group, with two signs each. Equivalently each order-four carrier element is conjugate to i (the centralizer of i is {±1,±i}; hence the conjugacy orbit has 120/4=30). The two conjugations are independently variable. There are therefore 30²/2=450 distinct signed conjugated observables for each D_i, since pairs (p,q) and (-p,-q) give the same operator and no other pair equality is possible. This argument uses the classical 2I group structure; the companion program checks the orbit sizes directly.

**Theorem 1 (individual local readout).** The strictly first-local members of the A_U orbit are exactly ±X⊗I and ±Z⊗I. The strictly second-local members of the B_U orbit are exactly ±I⊗X and ±I⊗Z.

**Proof.** An individually local symmetric traceless real involution on a two-dimensional factor is cZ+sX with c²+s²=1. The explicit identities of preprint 022 give the first-factor form L_-i R_(ci+sk) and second-factor form L_(-cj-sk) R_j. Equality of nonzero two-sided unit-quaternion actions fixes the two factors up to a simultaneous sign. In the explicit 600-cell coordinates, a pure imaginary unit with one of its three imaginary coordinates zero is necessarily a signed coordinate axis: the half-unit family has no zeros and the remaining pure-imaginary family has all three imaginary entries nonzero. Hence ci+sk, or cj+sk, must be a signed axis, giving c,s=(±1,0) or (0,±1). These four possibilities are attained because i,j,k belong to the same conjugacy class. QED.

Each of the four signed observables in each designated-local orbit has exactly 7200/450=16 pre-rotations. Thus 64 pre-rotations are individually local for the first readout and 64 for the second.

## 3. Joint locality obstruction

**Theorem 2.** Only the (Z,Z) pair, up to independent signs, is available under simultaneous designated-local readout from a single U in G.

**Proof (exact finite certificate).** Enumerate every distinct signed U, using the doubled golden-coordinate matrices described in preprint 022. For each, compute U^T D_i U exactly. With matrices stored at four times their physical value, the resulting conjugation is stored at sixteen times the physical value; the common nonzero scale is removed only for interpretation. The single-factor block identities classify locality without a numerical threshold. The full enumeration gives

| First setting | Second setting | Common native pre-rotations, signs included |
|---|---|---:|
| Z | Z | 32 |
| Z | X | 0 |
| X | Z | 0 |
| X | X | 0 |

The independent local subgroup already supplies 32 common pre-rotations yielding the first case. Hence it exhausts all jointly designated-local pre-rotations. The companion program verifies the full 450-observable orbits, their four individually local members and the simultaneous counts. QED.

There is also a group-geometric explanation. For A_U to be first-local its left pure axis must be ±i. For B_U to be second-local its right pure axis must be ±j. Conjugation by a must therefore stabilize the unoriented i axis, and conjugation by b must stabilize the unoriented j axis. In the rotational icosahedral group the stabilizer of an unoriented twofold axis has order 60/15=4 and contains the three coordinate half-turns and identity. Its action only changes coordinate-axis signs. Consequently neither of the other coordinate axes can be exchanged with the third under the required stabilizers. This forces Z rather than X in both registrations, in agreement with the exhaustive calculation.

## 4. Operational meaning

The distinction is between an individually reachable observable and an independently composable pair of observables. Global transport permits an individual X read, but the same transport fails to preserve the other designated-local register. A common rotation that provides one observer a desired setting need not be a local operation for the other.

A CHSH test requires operationally defined independent setting pairs and a joint registration for each. Merely obtaining each marginal setting in a separate global experiment is not sufficient. Here the only jointly designated-local common-rotation pairs differ by sign relabelings of the same commuting ZZ measurement. For that restricted family the conditional CHSH bound is two by preprint 022.

The obstruction does not invalidate the exact native-axis singlet calculation in preprint 021. Rather, it establishes why the singlet calculation remains a correspondence instead of an operational native Bell construction. Nor does it rule out other detector definitions, more than one carrier, alternate tensor factorizations, ancillary channels, adaptive registrations or broader operations outside G. Those change the stated problem and need their own derivation.

## 5. A concrete next research gate

A candidate extended registration must specify: (i) which geometric variables belong to each independently addressable subsystem; (ii) how setting choices act on those variables; (iii) how a joint observation is assembled with no dependence of each local marginal on the other choice; (iv) which chronological transitions are native; and (v) whether the readout yields normalized weights without assuming the intended singlet result. At minimum it must reproduce four independently composable setting pairs, not just four directions present somewhere in the carrier.

## 6. Reproduction

The [companion exact checker](Quantum_Verification/verify_022_023.py) supplies full matrix enumeration and conjugation checks. A fresh local run of the enumeration on 16 December 2026 returned 450 distinct signed observables per bit, four designated-local observables per bit, 64 pre-rotations per marginal and 32 jointly local pre-rotations, all of type ZZ. No physical Bell test, quantum hardware execution or external probability data were used.

Related public preprints: [020 — contextuality](020_Native_Contextuality_and_Exact_Parity_Certificate.md), [021 — composite-state geometry](021_Composite_State_Geometry_and_Native_Axis_CHSH.md), [022 — local gates](022_Independent_Subsystem_Actions_and_Local_Gate_Boundary.md).

## Conclusion

The native quantum problem has a sharper formulation: independent local operations, individually reachable measurements and jointly composable local measurements are three distinct properties. The present carrier has the first two in a restricted form but lacks independent X/Z joint settings under the specified common-rotation readout. A genuine extension must address this precise obstruction.

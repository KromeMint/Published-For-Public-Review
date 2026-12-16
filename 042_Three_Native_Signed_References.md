# Three native signed references and correction of simultaneous phase and reference faults

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 042 · Version 1.0 · 16 December 2026

**Status:** Exact real-coefficient recovery construction in the declared native address model. AI-assisted preparation; not peer reviewed.

## Abstract

The single orthogonal phase reference of preprint 040 cannot distinguish common complex conjugation from a fault of the reference itself. We remove that ambiguity for a specified fault family using three independently addressed signed reference factors. A common phase reflection reverses all three reference syndromes; one local reference fault can reverse at most one. The resulting eight syndrome sectors distinguish the common phase orientation and a possible single reference polarity fault. We construct the encoding in 32 selected real labels of the original 120-label carrier, prove recovery for arbitrary unknown logical coefficients, and verify all eight common signed phase-register permutations combined with any one reference Pauli fault. This is a protected real encoding, not a physical antiunitary quantum channel or a demonstrated fault-tolerant device.

## 1. Native allocation and preparation

Use the address (p,d,f,t,e) of preprint 024. Select f,t in {0,1}; retain both p,d,e values. This gives 2^5=32 real coefficients: p is the data bit, d,f,t are three reference bits, and e is the common complex coefficient coordinate. The two selected station exchanges are the positive-residue words of 027 and 036; their branch-specific durations have not been qualified as synchronous physical gates. The remaining 88 labels are outside this selected code chart.

Let J=X_e Z_e represent multiplication by i. On each reference bit r define A_r=J X_r Z_r. These three real symmetric involutions commute and are complex-linear in the declared encoding. Start with an arbitrary complex logical pair v=(alpha,beta), all reference bits zero. Apply the three numerator operators I+JX_r. Each has scaled Gram matrix 2I and they commute. The resulting encoding is

$$
C(v)=v\otimes (|0\rangle+i|1\rangle)^{\otimes3},
\qquad \|C(v)\|^2=8\|v\|^2.
$$

The tensor notation describes a coefficient arrangement on the selected address block, not a product of independently demonstrated physical quantum devices. In particular this is not three copies of an unknown state. The three factors carry fixed reference relations, and the unknown data appears only in v.

Each A_r has eigenvalue +1 on the code. For a syndrome s in {0,1}^3 define

$$
M_s=\prod_{r=1}^3(I+(-1)^{s_r}A_r).
$$

The matrices M_s/8 are mutually orthogonal projectors summing to identity on the selected block. Each has real rank four. All eight signed reference sectors therefore exhaust the 32 real labels.

## 2. Fault model and exact decoder

A common signed permutation of the real/imaginary coordinates is F=J^m K^b, where K=Z_e acts as conjugation, m mod 4 and b in {0,1}. The relation KJ=-JK shows that K reverses each A_r syndrome. A single reference Pauli X_r or Z_r reverses only its own syndrome, whereas Y_r=A_r acts on a signed reference eigenstate as a scalar ±1.

For either order of a common signed phase fault and a single reference Pauli fault, let u be the three-bit reference-flip mask, with Hamming weight at most one. Then

$$
\boxed{s=b(111)\oplus u.}
$$

The eight possible masks are all distinct for the eight pairs (b,u). Decode b as the majority of the three syndrome bits and u=s XOR b(111). If b=1 apply K to the entire coefficient vector; if u is nonzero apply X to the indicated reference bit. Every such correction restores the encoded logical ray. The difference between an X correction and a Z correction on a reference eigenstate is at most a common quarter-phase. A Y reference fault does not change the logical ray. Common J powers are likewise scalar phases on the encoded data.

The ambiguity between common conjugation and a faulty orthogonal tag, demonstrated in 039–040, is therefore resolved for this specified fault family. One need not measure or assume the unknown logical relative phase. The three reference syndromes only read known relational constraints.

The projective recovery statement also covers a real-linear superposition of the specified fault operators: select a nonzero syndrome branch, and the corresponding decoder restores the input ray. Terms in one syndrome share the same b and u, and after correction act as complex scalars on the encoded data, which may interfere or cancel. A zero branch is excluded from conditional normalization. More generally, an arbitrary complex-linear operation on a single reference factor has a Pauli expansion, so the same conditional recovery holds with complex coefficients (conjugated where required by the real-linear K correction). This does not assert that anti-linear maps are physical quantum channels.

## 3. Minimality for this reference model

For m independently addressed binary reference syndromes and at most r local reference flips, the possible syndrome sets for b=0 and b=1 are the Hamming balls of radius r around 0^m and 1^m. They are disjoint exactly when m>2r: triangle inequality proves disjointness, and splitting the m differing positions into two subsets of size at most r proves overlap otherwise. Thus three references are necessary and sufficient to correct one local reference flip in addition to an unknown common reflection in this binary syndrome model. For m=2, an observed single flipped bit is already ambiguous.

This is a minimality theorem for the specified syndrome encoding, not for every possible quantum or geometric reference design. Two local flips of the three-reference code can imitate a common reflection plus one local flip, and no repetition of the same syndrome resolves this alias. Simultaneous data faults, leakage, independent real/imaginary reflections on subsets of coefficients, and faulty syndrome readout are outside the proven model.

## 4. Fresh exact verification

The companion [verification program](Quantum_Verification/verify_042_043.js) constructs the code by its three signed numerator operations rather than a preloaded coefficient table. Fresh JavaScript execution on 16 December 2026 passed:

- 480 phase-plus-reference fault recovery cases: six logical vectors, eight common signed phase permutations, and ten reference Pauli choices including identity;
- 3,840 syndrome projection checks;
- 1,024 real Gram entries for the complete 32-column signed-sector basis;
- 48 coherent mixed-fault branch checks.

The universal identities are proved analytically; the finite tests are independent exact integer checks. The reference bits are independently selected address factors in this construction. We have not established that conjugate and inverse physical carriers provide these independent operations at eligible simultaneous contacts. Earlier control-anchor and rational phase-anchor research motivates retaining independent signed relations, but does not supply the new coherent read/write mechanism.

Related: [036](036_Native_Five_Logical_Bit_Address_Block.md), [039](039_Multiple_Faults_and_Shared_Phase_Integrity.md), [040](040_Native_Orthogonal_Phase_Reference.md), [041](041_Full_H30_Signed_Clock_Recovery.md), [043](043_Joint_Clock_Orthogonal_Recovery_Bound.md).

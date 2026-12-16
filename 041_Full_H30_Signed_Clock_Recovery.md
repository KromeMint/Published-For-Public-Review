# Full H30 signed clock recovery with a native orthogonal phase reference

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 041 · Version 1.0 · 16 December 2026

**Status:** Exact perfect packing of real error subspaces for one fixed native clock and a specified coherent coefficient encoding. AI-assisted preparation; not peer reviewed.

## Abstract

The full signed H30 clock, unlike its projective fifteen-step quotient, exchanges the shared phase coordinate at odd displacements. We use the orthogonal phase reference of preprint 040 to distinguish that signed action without measuring the logical data. With the two-component index as the logical bit and one fixed fivefold/threefold station as the launch section, the thirty signed clock displacements send an encoded logical complex qubit into thirty mutually orthogonal four-real-dimensional error subspaces. They exhaust the 120 real coefficient labels. A station read and one signed comparative identify every displacement; its inverse is a forward native clock word. This saturates the dimension bound for nondegenerate recovery of thirty errors in this real encoding. It is not the five-qubit Pauli code, nor a demonstration of physical quantum memory or fault tolerance.

## 1. Native clock and code placement

Use the 120 signed labels q=T^n O^d r_p of preprint 024 with n=6f+10t+15e modulo thirty. Thus the actual completed T action on labels advances (f,t,e) together:

$$
T:(p,d,f,t,e)\mapsto(p,d,f+1,t+1,e+1),
$$

with residues modulo 5,3,2 respectively. The p and d digits are unchanged. This is the independent-label permutation representation, not the quaternion-fiber equation T^15=-I interpreted as scalar multiplication on coefficients.

Choose p as the logical bit and d as its orthogonal reference bit. Reserve f=t=0 for the initial code. Let the arbitrary logical input be v=(alpha,beta), complex coefficients encoded by their four real entries. Define C(v) supported on f=t=0 by

$$
C(v)_{p,0} = v_p,\qquad
C(v)_{p,1}=i v_p.
$$

This is the V_+ reference encoding from 040. The code has real dimension four and squared norm 2||v||². In unnormalized coordinate form a real logical basis consists of four vectors, each with two nonzero entries ±1.

This is a different code and allocation of channels from preprint 037. It protects a common clock displacement rather than an arbitrary single logical-factor Pauli error. Its chosen launch section is part of the encoding reference; an unknown initial station would not itself identify an elapsed displacement.

## 2. Exact orthogonal error-space theorem

Let E_n=T^n on the 120 real coefficient labels for 0≤n<30. Define the error space C_n=E_n C.

**Theorem 1.** The thirty C_n are pairwise orthogonal, each has real dimension four, and their direct sum is the full 120-dimensional real label space.

Proof. A displacement n moves the code to station (n mod 5,n mod 3). Distinct station pairs have disjoint coefficient support. If two displacements have the same station pair, they differ by fifteen modulo thirty. This odd difference swaps the real/imaginary coordinate e, acting as X_e=JK. By 040 the swap reverses the signed reference eigenvalue, so the two error spaces occupy the orthogonal positive and negative reference eigenspaces in the same station. There are fifteen station pairs and two reference signs per station, giving thirty spaces. Each has real dimension four because E_n is orthogonal and invertible. Their dimensions sum to 120. QED.

Writing C as the 120×4 real numerator encoding matrix, the exact Gram identity is

$$
C^T E_n^T E_m C=2\delta_{nm} I_4.
$$

Hence this saturates the real dimension bound M·4≤120 for mutually orthogonal four-dimensional error images. It is a perfect nondegenerate packing for the specified thirty signed clock displacements, not a conventional complex-linear quantum Hamming code. Odd E_n are anti-linear relative to the shared complex structure.

## 3. Local syndrome and forward recovery

Let P_{f,t} be the diagonal selector of the eight real labels at a station pair. Let A=J X_d Z_d on the reference as in 040, commuting with these selectors. The syndrome instrument numerator for displacement n is

$$
M_n=(I+(-1)^n A)P_{n\bmod5,n\bmod3}.
$$

M_n/2 is the orthogonal projector onto C_n. It satisfies M_n E_m C=2 delta_nm E_m C. The entire syndrome consists of the station residues f,t and one bit b which is zero for the positive reference eigenvalue and one for the negative. The displaced tick is recovered by the existing native CRT identity

$$
\boxed{n=(6f+10t+15b)\bmod30.}
$$

The bit b is a signed comparative outcome, not an observation of an individual real or imaginary coefficient. No logical coefficient is measured by this syndrome.

**Theorem 2.** For an arbitrary logical vector v and a real linear combination of displacement faults E=sum_m lambda_m E_m, the selected recovery numerator is

$$
T^{(-n\bmod30)} M_n E C(v)=2\lambda_n C(v).
$$

Proof. Apply the projector identity, then the inverse permutation represented by the nonnegative complementary tick count. QED.

Thus every nonzero conditional branch recovers the logical ray and its real coefficient representative up to the indicated common scalar. For one actual deterministic displacement, the correction is exact, with the sole extra factor two from the unnormalized comparative. A normalized instrument would remove that factor. The real-linear combination theorem does not establish a physical noise channel with antiunitary Kraus operators; the model is explicitly real coefficient arithmetic. Complex coefficients multiplying individual branches require accounting for the conjugation by odd inverse words and are not needed for the stated theorem.

The entire read can be implemented algebraically through one station selector and one signed reference comparison; it does not require an exhaustive search across thirty candidate vectors. The station selector, coherent write and outcome mechanism are still explicit assumed interfaces.

## 4. Full signed return, not merely projective closure

At n=15 the station pair has returned to (0,0), but the reference sign has reversed. Hence the decoder distinguishes n=0 from n=15 even though the projective station is identical. At n=30 the complete signed clock returns. For an arbitrary displaced code, the correction word has length (30-n) modulo 30; this is at most 29 forward ticks. This counts the algebraic recovery word only, not read latency, synchronization time, or eligibility of a physical gate at a given seam.

If an additional common phase reflection occurs, the reference sign reports the net parity of the two reflections. In the real encoding the same recovery prescription can restore the logical ray up to a common quarter-phase, but it does not separately identify the original elapsed clock displacement and the additional fault. This is a syndrome alias, not additional independently diagnosed information.

## 5. Negative controls and scope

An independent orthogonal exchange O also flips the reference sign, although it does not act like common complex conjugation on the data. It can therefore be misidentified as T^15 and lead to erroneous conjugation of a general logical vector. Cross-component exchange X_p acts as a logical bit flip and preserves the station/reference syndrome. The code does not correct either unknown extra fault. Nor is it the 037 five-qubit code combined with the 038 displacement family. A combined error set requires another compatibility proof.

All 120 dimensions are already exhausted by the thirty nondegenerate error spaces. Additional mutually orthogonal four-real-dimensional error spaces cannot be added to this specific packing. Degenerate recovery models, alternate encodings, external flags or additional carriers are not excluded.

## 6. Fresh exact verification

The companion [exact checker](Quantum_Verification/verify_040_041.js) reconstructs the 120 address labels, forms the four code basis vectors and all thirty displaced copies, and verifies:

- all 14,400 real Gram entries of the complete 120-column error basis;
- 5,400 syndrome-projector checks (six logical test vectors, thirty actual displacements, thirty candidate syndromes);
- 180 exact recovery checks, including nontrivial relative complex phases;
- thirty simultaneous linear-mixture branch recoveries with different logical test coefficients;
- 48 phase-reference fault cases from 040.

All passed in fresh integer JavaScript execution on 16 December 2026. The geometric correspondence of the CRT address to actual unit-icosian labels was independently established and verified in 024 and 036; the new checker uses that correspondence rather than rebuilding the quaternion census.

These tests establish the stated real-linear algebra, not actual native hardware writes or a physical clock-error distribution. Coherent reference preparation, station access, phase-sensitive readout and chronological recovery remain implementation obligations.

Related: [024 — native independent phase address](024_Native_Quantum_Subsystems_and_Orthogonal_Phase.md), [038 — displacement faults](038_Native_Clock_Displacement_Faults_and_Leakage_Recovery.md), [039 — shared-phase faults](039_Multiple_Faults_and_Shared_Phase_Integrity.md), [040 — phase reference](040_Native_Orthogonal_Phase_Reference.md).

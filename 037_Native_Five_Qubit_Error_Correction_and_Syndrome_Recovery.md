# Exact five-qubit error correction using native signed comparative syndromes

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 037 · Version 1.0 · 16 December 2026

**Status:** Exact realization of the standard five-qubit perfect stabilizer code in the IAM coefficient-space model. AI-assisted preparation; not peer reviewed.

## Abstract

Using the selected five-bit address block of preprint 036, we realize the standard [[5,1,3]] quantum error-correcting code with native signed exchanges, polarity comparisons and a shared complex phase channel. The sixteen syndrome classes (no error and all fifteen single-bit Pauli errors) partition the 32-complex-dimensional active block into sixteen orthogonal two-dimensional spaces. We give an integer-only projective encoding from an arbitrary logical input via a cat-state comparative, four commuting signed measurements and even-parity correction. The syndrome recovery is exact on the entire linear span of the single-location error operators. This is not a new general quantum code, a demonstrated physical noise model, a fault-tolerance threshold, or a claim of hardware error correction. It is a specific native-coordinate realization with exact arithmetic certificates.

## 1. Native operator realization

Use the active logical factors (p,d,b,a,c) of 036 and their common phase structure J. Each X_i,Z_i is the respective selected native exchange or signed comparison; Y_i=J X_i Z_i. The logical tensor notation in this paper specifies their product action on independent coefficients, not five physically separate carriers.

Take the standard five-qubit perfect-code stabilizers

$$
G_1=XZZXI,\quad G_2=IXZZX,\quad
G_3=XIXZZ,\quad G_4=ZXIXZ.
$$

Each is Hermitian, squares to identity, and commutes with the others because every pair has an even number of anticommuting Pauli positions. A syndrome s in {0,1}^4 specifies the eigenvalue (-1)^s_i of G_i. Define the division-free branch operator

$$
M_s=\prod_{i=1}^{4}(I+(-1)^{s_i}G_i).
$$

Then M_s/16 is the orthogonal projector onto syndrome s, and the operators for distinct syndromes annihilate one another. The code is the all-positive subspace. The logical X and Z are XXXXX and ZZZZZ respectively; both commute with all four generators and anticommute with each other.

## 2. Exact encoding and normalization

Let c_0=M_0|00000> and c_1=M_0|11111>. The sixteen stabilizer products have distinct bit-flip patterns (verified from the rank-four binary X support); hence each c_i has sixteen nonzero real coefficients ±1. The two supports are disjoint since the all-ones flip is not in that four-dimensional even-parity X-support space. Consequently c_i^T c_j=16 delta_ij. Their normalized versions divide by four, or retain the integer projective representation and its norm.

For an arbitrary unknown logical coefficient pair (alpha,beta), start with a seed on the first bit and four zero bits. Four controlled exchanges from that bit produce the cat state v=alpha|00000>+beta|11111>. The following is an exact measurement-conditioned encoding in the declared signed-comparative model:

* Measure the four commuting stabilizers using the projective instrument of 033.
* For the observed syndrome s, apply the unique even-weight Z-only word Z_s with syndrome s.

To prove existence and uniqueness of this correction, note that the syndrome map on Z-only words has rank four: its matrix is the X-support matrix of the four stabilizers. Its kernel is the span of the all-ones word. This word has odd weight, so restriction to the even-parity subspace is a bijection onto all sixteen syndromes. Every even Z word fixes both cat basis vectors. Conjugating M_s by Z_s flips precisely the signed factors needed to obtain M_0. Therefore

$$
Z_s M_s v=M_0 v=\alpha c_0+\beta c_1
$$

for every syndrome, with no dependence on the unknown logical coefficients. The probability of each outcome is 1/16 under quadratic registration, since every M_s v has norm squared 16||v||² and the projector denominator is 16. Thus no rare postselection is necessary in this declared encoding protocol. The correction outcome must still actually be obtained and coherently implemented; the physical instrument is not supplied by the proof.

## 3. Complete native syndrome table

The syndrome of a Pauli error E is determined by G_i E=(-1)^s_i E G_i. The following table uses bit order G_1,G_2,G_3,G_4 and physical-coordinate numbers 1 through 5 in the selected logical block.

| Position | X error | Y error | Z error |
|---|---|---|---|
| 1 | 0001 | 1011 | 1010 |
| 2 | 1000 | 1101 | 0101 |
| 3 | 1100 | 1110 | 0010 |
| 4 | 0110 | 1111 | 1001 |
| 5 | 0011 | 0111 | 0100 |

The no-error word has 0000. All fifteen nonzero four-bit values occur exactly once, so the syndrome uniquely identifies any single Pauli error under this error model.

For normalized code vectors, each of the sixteen errors E_a in {I,X_i,Y_i,Z_i} maps the two-dimensional code isometrically into its corresponding syndrome subspace. Distinct syndromes are orthogonal, so

$$
P E_a^\dagger E_b P=\delta_{ab}P
$$

for the code projector P. This is the exact quantum error-correction condition. The sixteen two-dimensional spaces exhaust all 32 complex dimensions of the active block.

## 4. Recovery of arbitrary single-location errors

Measure the four syndrome comparatives, retaining the outcome s, and apply the corresponding Pauli E_s (its own inverse). For a coherent error E=sum_a lambda_a E_a, acting on any code state psi,

$$
M_s E\psi=16\lambda_s E_s\psi,\qquad
E_s M_s E\psi=16\lambda_s\psi.
$$

Thus every nonzero conditional recovery branch is exactly the original logical ray. The same statement holds for arbitrary noise channels whose error operators lie in the linear span of this error set, including entanglement with an environment and arbitrary single-qubit errors in the specified factorization. For an input entangled with a reference, the same operator identity acts as identity on the code factor, preserving its correlations. The proof does not rely on knowing alpha,beta or choosing a classical logical value.

This does not correct arbitrary simultaneous two-location errors, errors in the shared real/imaginary phase representation, leakage into spectator labels, faulty syndrome extraction, or errors in the control primitives themselves. In particular a nonzero syndrome is not a certificate that a physical fault was of weight one. The distance-three statement is that the code corrects any one data-factor error and detects any two data-factor Pauli error up to the usual code-space test; it is not a universal multi-error recovery claim.

## 5. Relation to the native classical correction research

The author's earlier classical SECDED and native joint-correction research motivates checking error syndromes in carried geometry. Classical bit-error checks alone do not correct quantum phase errors. The present construction includes X, Y and Z errors and protects arbitrary coherent logical coefficients, within the specified gate model. It uses the established standard five-qubit stabilizer code; no priority claim is made for that code or the general error-correction criterion.

The 64 real active coefficients store one encoded logical complex qubit in this construction, not five protected independent logical qubits. The 56 remaining carrier labels are not counted as free physical ancillas. Quantum fault tolerance, chronological contact eligibility, overhead of coherent selectors, and a demonstrated physical noise model remain open.

## 6. Fresh verification

The [exact checker](Quantum_Verification/verify_036_037.js) constructs the code vectors by signed Pauli products, not by importing a coefficient table. It verifies sixteen distinct syndrome values, sixteen nonzero coefficients per codeword, code norms and logical X exchange. The 32 error-shifted logical basis vectors have Gram matrix 16 I in the unnormalized representation; all 1,024 complex Gram entries (real and imaginary parts) were checked. All 64 recovery checks on four logical test vectors across sixteen errors passed, including a complex relative phase. The universal recovery follows from the operator identity, not from the finite sample alone. All 48 cat-input encoding branch checks passed (three input vectors times sixteen syndromes). The geometric transport checks of 036 run in the same source.

Fresh JavaScript execution on 16 December 2026; no physical quantum hardware test.

Related: [026 — Hadamard](026_Native_Hadamard_from_Signed_Fold_Comparatives.md), [033 — projective measurement](033_Native_Projective_Measurement_and_Signed_Joint_Branches.md), [035 — record recovery](035_Native_Record_Reuse_Revival_and_Information_Recovery.md), [036 — five-factor block](036_Native_Five_Logical_Bit_Address_Block.md).

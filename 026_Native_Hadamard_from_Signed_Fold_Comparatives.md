# Native Hadamard from signed fold comparatives and orthogonal phase registration

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 026 · Version 1.0 · 16 December 2026

**Status:** Exact algebraic construction, with a norm-preserving phase-encoded realization. AI-assisted mathematical synthesis of the author's native comparative and clock research. Not peer reviewed.

## Abstract

The absence of a single-subsystem Hadamard among the finite two-sided unit-icosian permutations does not imply its absence from the IAM comparative algebra. The signed fold already supplies the sum and difference of an antipodal pair, while the orthogonal clock exchange supplies the corresponding independent binary channel. Their comparative is exactly the unnormalized Hadamard butterfly. We prove the obstruction to a literal normalized real Hadamard over the native golden field and construct an exact norm-preserving Hadamard up to a global complex phase using only native signed actions, addition, subtraction and a single division by two. The phase is represented by a second native binary channel, with no square root of two introduced into the arithmetic. The construction is an algebraic operation on carried coefficients; a chronologically executable coherent gather/scatter remains to be verified.

## 1. Recover the existing native comparative

The author's 13 December 2026 signed diamond-read checkpoint explicitly reconstructs two antipodal data values from their even and odd comparisons:

$$
a=f(q)+f(-q),\qquad b=f(q)-f(-q),\qquad
f(q)=(a+b)/2,\quad f(-q)=(a-b)/2.
$$

The native signed fold is the antipodal permutation S=T¹⁵ of the 120 independent labels. On a two-label pair S interchanges its values. The operators I+S and I-S therefore produce the even and odd comparatives. Selecting the same representative output location in the two results produces a pair of independent signed comparisons. No finite-group permutation alone would perform this two-input arithmetic.

The 10 December 2026 independent-phase checkpoint and public preprint 024 give a second commuting exchange O between orthogonal clock families, and the independent binary address digits d and e. The same sum/difference operation can be performed in either digit, with the other digits held fixed. This paper identifies the quantum operation in those existing comparatives rather than inserting a new table of gate coefficients.

## 2. Exact binary butterfly

Let X interchange the two entries of a binary register and Z change the sign of the second. In its two-label basis X²=Z²=I and XZ=-ZX. Thus the native comparative

$$
B=X+Z=\begin{pmatrix}1&1\\1&-1\end{pmatrix}
$$

acts as B(x,y)=(x+y,x-y).

**Theorem 1.** B²=2I and BᵀB=2I. Therefore B is reversible over Z[phi,1/2], with inverse B/2. Its quadratic norm doubles, and its normalized real action is H=B/sqrt(2). It satisfies BZB=2X and BXB=2Z.

Proof: expand (X+Z)² and use anticommutation; expand the two conjugation identities similarly. In coordinates the norm identity is (x+y)²+(x-y)²=2(x²+y²). QED.

If the state is specified projectively, B gives the Hadamard action exactly, and two applications restore the original ray. A common positive factor cancels from all normalized quadratic responses. In a scale-tracked representation, the squared norm ledger changes by a factor of two with each B. This is an explicit scale update, not a claim that the historical physical scalar seam automatically implements that update. B is not itself a unitary matrix in the original unweighted norm.

## 3. Why the earlier no-Hadamard result was correct within its scope

Preprint 022 classifies single-subsystem factors of the finite two-sided carrier group in the four-quaternion-coordinate tensor encoding. The present construction instead uses signed comparatives acting on coefficient registers of preprint 024. Closure under composition of permutations does not imply closure under their sums.

There is also an independent field obstruction. A real normalized Hadamard contains 1/sqrt(2), which is not in Q(phi)=Q(sqrt(5)). Indeed if (a+b sqrt(5))²=2 for rational a,b, then ab=0; either a²=2 or b²=2/5, neither a rational square. Thus a literal real normalized 2×2 H cannot be an exact matrix over this field in the specified orthonormal binary basis. This is not a prohibition on its projective action, another encoding, or a norm-preserving joint operation.

## 4. Native phase channel removes the radical

Use the independent orthogonal and parity bits (d,e) of preprint 024, holding the other address digits fixed. Let the d channel be the data channel and the e channel the phase channel. Write X_d,Z_d and X_e,Z_e for their native signed exchange and address comparisons.

Define J_e=X_e Z_e. Then J_e²=-I, J_eᵀ=-J_e, and J_e commutes with all d-channel actions. Regard the e bit as the real and imaginary coefficient of a single complex amplitude, so J_e is multiplication by the imaginary unit. This is an explicit alternative use of the e channel: it is not simultaneously a second independent logical complex qubit in this encoding.

**Theorem 2.** The operation

$$
\boxed{K=\tfrac12(I+J_e)(X_d+Z_d)}
$$

is exactly orthogonal on the four real coefficient labels, commutes with J_e, and implements the logical complex Hadamard up to a common unit phase. In particular,

$$
K^T K=I,\qquad K^2=J_e,\qquad K Z_d K^T=X_d,\qquad K X_d K^T=Z_d.
$$

Proof: since J_e is skew and J_e²=-I, (I+J_e)^T(I+J_e)=2I. The independent channels commute, and B_dᵀB_d=2I. Their product divided by two is therefore orthogonal. The square follows from (I+J_e)²=2J_e and B_d²=2I. The conjugation formulas follow from the same norm identity and Theorem 1.

In the complex encoding induced by J_e, K is the matrix (1+i)B/2, equal to exp(iπ/4)H. Its global phase has modulus one and cancels in every ordinary projective quantum observation. A literal phase-fixed H is not asserted; K²=iI and K⁸=I. In a controlled-gate context a formerly global phase may become relative, so this phase must be tracked rather than indiscriminately discarded. QED.

The entire real implementation consists of the native sum/difference on d, the signed quarter-turn comparative I+J_e on e, and division by two. All matrix entries are ±1/2. No coefficient sqrt(2) or its inverse is used.

In ordered real labels (d,e)=(0,0),(0,1),(1,0),(1,1), the numerator is

$$
2K=
\begin{pmatrix}
1&-1&1&-1\\
1&1&1&1\\
1&-1&-1&1\\
1&1&-1&-1
\end{pmatrix}.
$$

It is a signed four-position Walsh comparative, related to the author's earlier native four-position Klein-frame and Walsh research. The matrix identity holds for arbitrary inputs, not just basis seeds.

## 5. Explicit operation on a carried state

For a logical seed (1,0) with real phase reference (1,0), the four-label state is (1,0,0,0). K maps it to (1,1,1,1)/2. In the complex encoding these are the two equal amplitudes (1+i)/2. The total real squared norm is one and each d outcome has weight one-half under quadratic registration. Applying K again gives the same logical seed with phase i, namely (0,1,0,0).

No external oscillator, continuous fitted angle or externally supplied square-root normalization is required in this algebraic construction. The coherent pair sums must nevertheless be actual available state operations for it to function as a physical or hardware gate. A reversible calculation of the coefficients on a classical machine is not a physical demonstration of coherent quantum state preparation.

The 120-label address admits thirty disjoint four-position sectors with fixed (p,f,t). The same formulas act in every sector. This is a blockwise coefficient-space operation, not a claim that the output of a superposition remains a single unit-icosian vertex or that a geometry-dependent O is a fixed two-sided multiplication on the original quaternion fiber.

## 6. Fresh verification

The companion [exact checker](Quantum_Verification/verify_026.js) verifies the matrix identities with integer numerators and checks the pair inverse and norm law on 49 integer input pairs and the four-label norm law on 625 integer input vectors. Fresh JavaScript execution on 16 December 2026 passed the matrix identities and all these finite checks. The universal algebraic proofs above are stronger than this finite input battery. The 30-sector count follows from preprint 024's verified address factorization.

Earlier native sources: 13 December signed diamond read (even/odd antipodal comparisons and exact inverse), 13 December binary/ternary vertex-edge-face comparatives and inverse-free comparative read (four-position Walsh transform), and 10 December native independent phase actions (orthogonal exchange and CRT digits).

Public cross-references: [022 — finite local gate boundary](022_Independent_Subsystem_Actions_and_Local_Gate_Boundary.md), [024 — orthogonal-phase subsystems](024_Native_Quantum_Subsystems_and_Orthogonal_Phase.md), [025 — golden joint registration](025_Golden_Joint_Registration_and_Exact_CHSH_Witness.md).

## Conclusion

The local Hadamard is present projectively in the native signed comparative. A strictly norm-preserving realization up to global phase is available using a second native phase channel and exact dyadic arithmetic. The earlier finite-permutation obstruction survives as a useful distinction, but it is not an obstruction to the full comparative operation algebra. The next implementation problem is to prove that coherent comparative writes and their phase tracking can occur through eligible native diamond contacts, rather than assuming simultaneous access to the four coefficients.

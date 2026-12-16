# Composite-state geometry, exact concurrence and native-axis CHSH correspondence in the IAM

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 021 · Version 1.0 · 16 December 2026

**Status:** Exact mathematical results for an explicitly declared tensor encoding; conditional Bell correspondence. AI-assisted preparation. Not peer reviewed.

## Abstract

A unit quaternion admits a real two-by-two coefficient encoding in the usual two-qubit state space. We give the complete exact concurrence census of all 120 carrier vertices under this encoding and exhibit a native left multiplication that maps a separable input to a maximally entangled encoded state. A separate calculation obtains an exact CHSH witness using four directions from the thirty-one native imaginary axes, reaching approximately 2.78187853 under the standard singlet correlation law. The tensor encoding and singlet law are explicit correspondence assumptions rather than consequences of the finite carrier. The results identify the precise mathematical resources and the remaining physical obligations for IAM composite-state research.

## 1. Explicit composite encoding

Let Q=2I be the 120 unit quaternions of the 600-cell, with standard Hamilton basis (1,i,j,k). Put q=w+xi+yj+zk. Define a real-linear isometry into C²⊗C² by

$$
\mathcal E(q)=w|00\rangle+x|01\rangle+y|10\rangle+z|11\rangle,
\qquad M(q)=\begin{pmatrix}w&x\\y&z\end{pmatrix}.
$$

This is a specific choice of factorization, not a uniquely forced tensor product of the quaternion algebra. A unit vector is separable iff M has rank one, equivalently det M=0. Its reduced density matrix in the conventional pure-state encoding is M Mᵀ, with trace one and determinant (det M)². Define the standard pure-state concurrence C(q)=2|det M|. The eigenvalues of the reduced matrix are (1±sqrt(1-C²))/2. Thus C=1 is maximal entanglement in this encoding and C=0 is separability.

The two adjoint reads of preprint 019 do not by themselves define this tensor product or two independent subsystems. The explicit map E above is an extra mathematical specification.

## 2. The complete golden concurrence alphabet

**Theorem 1.** In the declared encoding, the 120 signed vertices realize exactly five concurrence values:

| C(q) | Signed vertices | Projective rays |
|---|---:|---:|
| 0 | 16 | 8 |
| (phi-1)/2 | 32 | 16 |
| 1/2 | 32 | 16 |
| phi/2 | 32 | 16 |
| 1 | 8 | 4 |

**Proof.** The eight signed coordinate axes have rank-one coefficient matrices, so C=0. For the sixteen half-unit vectors, det M=(s_w s_z-s_x s_y)/4 with independent signs s. Exactly eight sign choices make the products equal and eight make them opposite. Thus eight have C=0 and eight C=1.

The remaining ninety-six vertices are signed even permutations of (0,1,phi,phi-1)/2. In the determinant, exactly one of the two products is zero, because exactly one coordinate is zero. The surviving product has magnitude equal to one of (phi-1), phi, phi(phi-1)=1, divided by four. For each possible position of zero the even permutation condition permits exactly three permutations of the remaining three entries. These assign each of the three possible magnitudes once to the surviving product. Four zero positions and eight independent sign choices therefore give 32 vertices for each magnitude. Multiplication by two yields the table. Antipodal pairing halves all counts. QED.

This is a closed-form census, not a numerical fit. Exact golden-pair enumeration in the companion script agrees with the count. The census depends on the declared factorization; arbitrary orthogonal changes of the four real coefficient coordinates can change which individual vertices are entangled.

## 3. Native operation as an encoded entangling gate

**Theorem 2.** There exists an orthogonal native carrier operation which is entangling under the declared tensor encoding.

**Proof.** Take the carrier element a=(1+i+j-k)/2. Left multiplication L_a is norm preserving and has a real orthogonal matrix; its complex-linear extension is unitary on C⁴. Applied to the unit quaternion 1, it gives a itself, hence in the encoding

$$
\mathcal E(a)=(|00\rangle+|01\rangle+|10\rangle-|11\rangle)/2.
$$

The determinant of its coefficient matrix is -1/2, so its concurrence is one. The input |00> is separable. A product of independent local unitaries cannot produce an entangled pure state from a separable pure input, hence L_a is not a product of local unitaries in this encoding. QED.

This establishes an entangling operation in the explicitly constructed mathematical state space. It does not establish a quantum hardware gate, a universal quantum gate set, arbitrary complex native state preparation, or physical entanglement in the classical FPGA implementation. The standard construction of a tensor product is not claimed as new.

## 4. Native axes and a closed-form CHSH witness

Take the imaginary part of each nonreal carrier vertex and identify nonzero collinear vectors as one axis (ignoring orientation). The exact enumeration uses vanishing cross products, without normalized floating-point comparisons. There are 31 distinct axes. Axis lengths and signs are retained when choosing oriented directions for a correspondence experiment.

In the conventional two-spin singlet model the correlation for unit directions a,b is E(a,b)=-a·b. This physical correlation law is supplied here as a conditional interface; it is not derived from the IAM.

Write t=phi-1=1/phi and choose the following four normalized directions in the xy plane:

$$
a_0=(t,-\phi,0)/\sqrt3,\qquad
a_1=(\phi,1,0)/\sqrt{\phi+2},
$$

$$
b_0=(\phi,-1,0)/\sqrt{\phi+2},\qquad
b_1=(-t,-\phi,0)/\sqrt3.
$$

Each unnormalized vector is, up to a common factor of two or sign, the imaginary part of at least one native carrier vertex. The exact norm identities are t²+phi²=3 and phi²+1=phi+2. Direct substitution into the singlet CHSH expression

$$
S=|E(a_0,b_0)+E(a_1,b_0)+E(a_0,b_1)-E(a_1,b_1)|
$$

gives

$$
\boxed{S=\frac{2\phi^2}{\sqrt{3(\phi+2)}}+
\frac{\phi}{\phi+2}+\frac{\sqrt5}{3}}
\approx 2.7818785328.
$$

Indeed the two cross-norm dot terms each contribute phi²/sqrt(3(phi+2)); a_1·b_0=phi/(phi+2), while a_0·b_1=(phi²-t²)/3=sqrt5/3. The overall minus sign from the singlet law disappears in the absolute value. This exceeds 2 (for example phi>1.6 and phi<1.7 give a lower bound above 2.7) and reaches about 98.35% of the standard Tsirelson ceiling 2 sqrt(2).

The author's September 2026 offboard search reported 2.7819 from normalized native axes. A fresh numerical discovery sweep over the 31 axes reproduces that value, and the four-axis witness above makes it exact. We make no claim here of an independently certified global maximum over all settings.

## 5. What is and is not established

The composite coefficient geometry gives a rigorous nonseparability census and an encoded entangling operation. The Bell correspondence gives a closed-form, near-Tsirelson witness for a conventional singlet evaluated at native settings. They are separate results: the maximally entangled vector in Section 3 has not been identified with the singlet under the same native measurement channel. The singlet itself, arbitrary local measurements, the tensor-product operational structure and the joint probability law require further construction. A deterministic FPGA computing a singlet formula does not perform a physical Bell experiment and cannot establish physical nonlocality.

A next native target is to find independent commuting local actions preserving the chosen tensor decomposition, identify their accessible settings, and derive a joint registration law with normalized marginals without importing the singlet correlation. Until that is done, neither the existence of independent physical subsystems nor the Bell-locality assumptions have been operationally tested.

## 6. Reproduction and background

The [companion verification program](Quantum_Verification/verify_020_021.py) generates the exact carrier, tests all 120 concurrence values, counts the 31 axes by exact collinearity and verifies the four witness directions. The concurrence count and axis membership are exact; the displayed decimal CHSH value is an evaluation of the proved radical expression. No quantum device was used.

For the standard Bell/CHSH assumptions, locality bound and quantum ceiling, see *Bell's Theorem*, Stanford Encyclopedia of Philosophy, https://plato.stanford.edu/entries/bell-theorem/. The standard concurrence formula, tensor-product representation and singlet correlation are established quantum mathematics, not claims of IAM priority.

Related public preprints: [019 — dual adjoint registration](019_Dual_Adjoint_Registration_and_Spinor_Reconstruction.md), [020 — contextuality](020_Native_Contextuality_and_Exact_Parity_Certificate.md).

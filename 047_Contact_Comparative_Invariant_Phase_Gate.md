# Contact-comparative invariant phase gates and exact conditional universality

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 047 · Version 1.0 · 16 December 2026

**Status:** Exact operator identity, conditional projected gate and abstract coherent-sum gate construction. AI-assisted preparation; not peer reviewed.

## Abstract

The five-window contact sweep of preprint 046 implements a logical signed phase but temporarily releases invariant protection. We derive a different non-Clifford resource from the same five contact masks: summing their five signed permutation operators gives the exact scaled isometry 4I+R, where R is the uniform signed quarter-turn. This operator commutes with the complete independent displacement group on the invariant code's logical restriction; its logical matrix has eigenvalue ratio (15+8i)/17, of infinite multiplicative order. A single sparse contact operation followed by coherent invariant projection also implements precisely the same logical ray transformation with input-independent probability 17/25 under the stated quadratic instrument. Together with the within-bank Hadamard comparative it yields approximate universal one-logical-qubit control. The coherent sum is not the sequential sweep and must be qualified as an independent native comparative operation; the projected alternative temporarily leaves the protected subspace.

## 1. Five-mask comparative

Use the independently writable bank-pair complex structure and orbit encoding C of 046. The uniform signed quarter-turn R has logical matrix diag(i,-i), or real matrix diag(J,-J), and acts at every corresponding pair. Write the ambient uniform pair operation as Rbar. The five disjoint diagonal masks Q_j cover every pair, commute with Rbar, and are defined by (n+j) mod 5=c(p,d). The sparse contact operations are

$$S_j=I+(\bar R-I)Q_j.$$

Therefore, since sum_j Q_j=I,

$$
\boxed{B=\sum_{j=0}^4 S_j=4I+\bar R.}
$$

Each S_j is a signed permutation, and its conjugation by the forward clock was established in 046. The sum, however, denotes coherent addition of five operation outputs on the same input, not five successive operations on one changing input. Such addition is a mathematical comparative primitive used elsewhere in the framework; physical access to the five coherent contributions remains unproved.

Because Rbar^T=-Rbar and Rbar²=-I,

$$B^TB=17I.$$

B acts on the invariant subspace as C(v)→C((4I+R)v). All output coefficients remain uniform, and the exact squared-norm lineage is multiplied by seventeen. The normalized operator B/sqrt(17) is orthogonal and complex-linear; the projective numerator avoids materializing that normalization. In fact B commutes with common bank displacements, but not generally with independent bank displacements on the full ambient space (mixing corresponding bank positions couples different shifts). On the invariant subspace both independent displacements act trivially and B preserves that subspace exactly.

This is a protected gate as an algebraic single operation. If B were implemented by sequential partial writes or an auxiliary coherent accumulator, the intermediate protection of that implementation would require its own proof. No such implementation is inferred from the sum identity.

## 2. A single-contact projected alternative

Let P=CC^T/60 be the orthogonal invariant projector. Acting on a uniform orbit, S_0 rotates exactly one fifth of its coefficients and leaves four fifths unchanged. Consequently

$$
P S_0 C(v)=\frac15 C((4I+R)v).
$$

The two-outcome instrument {P,I-P}, if coherently available, has success probability

$$
p=\frac{\|P S_0 C(v)\|^2}{\|C(v)\|^2}
=\frac{17}{25}
$$

independent of the nonzero logical input. The successful branch is the exact ray of B C(v). Its division-free branch numerator may be formed by orbit sums and uniform redistribution: CC^T S_0 C(v)=12 C((4I+R)v). The failure branch has weight 8/25 and lies outside the invariant space; no recovery of that branch is asserted here. This is a postselected gate, not a deterministic physical gate or a guarantee of protected intermediate execution.

The projector requires coherent registration of every orbit's amplitudes without measuring their unknown logical values. Merely summing classical readouts of independently measured coefficients is not the required quantum instrument.

## 3. Infinite projective order

In the logical complex representation the scaled gate is

$$B_L=\begin{pmatrix}4+i&0\\0&4-i\end{pmatrix}.$$

Its eigenvalue ratio is z=(4+i)/(4-i)=(15+8i)/17, of unit modulus. If z were a root of unity, z+z^-1=30/17 would be an algebraic integer. It is a rational noninteger, a contradiction. Hence this exact integer comparative has infinite projective order. No new irrational phase angle, denominator, or fitted constant was needed to define the numerator. The numerical 4:1 weighting arises solely from the actual one-fifth contact coverage in 044.

For example the relative phase angle is 2 arctan(1/4) (approximately 28.072 degrees). Its multiples are dense in the circle. This is an arithmetic result, not a numerical nonreturn test.

## 4. Protected logical mixing and universality

Within either bank, the full cross-component exchange X_p of 036 sends each address (p,d,n) to (1-p,d,n) and the signed polarity Z_p multiplies by (-1)^p. Both preserve uniform orbit coefficients. Apply the same operations in both independently writable banks. The numerator H_p=X_p+Z_p acts as the usual logical Hadamard up to scale, satisfies H_p^T H_p=2I and preserves the invariant code. The geometric cross-component rotation is selected by the native anchor formula of 036, transported to the conjugate chart; physical availability of that selected operation remains an assumption.

The closure of powers of B_L contains every projective Z-axis rotation by irrationality. Conjugating by the Hadamard gives every projective X-axis rotation. The ordinary Z-X-Z Euler decomposition proves dense projective single-logical-qubit control using the two operators. Positive powers of B suffice for the density statement; its transpose is also a projective inverse. This is approximate universality for the single complex logical qubit encoded in four invariant orbit values, not universal physical quantum computing.

Both B and H_p preserve the maximal invariant code as complete algebraic operations. The projected implementation of B in section 2 has success probability 17/25 and is not protected during its partial contact stage. The coherent-sum construction in section 1 does not specify an intermediate implementation. Neither statement establishes actual simultaneous contact-mediated logical computation under unflagged independent slips.

## 5. Fresh verification

The [exact checker](Quantum_Verification/verify_046_047.js) checks the five-mask sum against the matrix 4I+Rbar on all 240 coordinate basis vectors, its scaled Gram identity via the explicit pair formula on the same basis, and the projected numerator and exact success norm on four logical basis seeds plus a mixed test vector. The 240 sum and 240 inverse-product comparisons are direct integer checks (the latter use the known transpose 4I-Rbar). It also verifies the within-bank Hadamard numerator preserves the code and has norm multiplier two on those five test inputs. All passed in fresh JavaScript execution on 16 December 2026. Infinite order and density are proved analytically.

The next engineering question is to realize a coherent gather/accumulate primitive with independent-slip protection throughout its execution, or prove the resource cost of such an implementation. Actual scalar seam availability, phase-stable coherent bank mixing and quantum measurement remain unverified.

Related: [026](026_Native_Hadamard_from_Signed_Fold_Comparatives.md), [036](036_Native_Five_Logical_Bit_Address_Block.md), [044](044_Conjugate_Inverse_Carrier_Contact_Resources.md), [045](045_Independent_Bank_Displacements_and_Invariant_Encoding.md), [046](046_Five_Window_Contact_Gates_and_Protection_Obstruction.md).

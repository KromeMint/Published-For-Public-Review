# The five-pattern failure space: exact common-clock-slip recovery and independent-slip obstruction

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 049 · Version 1.0 · 16 December 2026

**Status:** Exact finite coefficient-space error analysis and conditional recovery instrument. AI-assisted preparation; not peer reviewed.

## Abstract

The complementary contact branch of 047–048 leaves the maximal invariant code but retains its logical coefficients in a nonuniform station pattern. We show that the five common forward clock shifts of this pattern form a regular simplex, with a four-dimensional pattern span and a sixteen-real-dimensional logical-error span. A coherent five-outcome frame instrument recovers the logical data without identifying the actual common displacement, including coherent mixtures of those displacements. An independent one-bank slip instead gives a nonscalar code compression and violates the real scalar-compression error-correction criterion. This is an exact restricted protection result during the failed branch, not continuous protection of the entire contact protocol.

## 1. Signed mask geometry

Retain the 240 real coefficient labels of 044–048, the invariant map C with C^T C=60I, and the five contact masks H_j of 046. They partition all positions and each selects twelve positions in each sixty-position invariant orbit. Define the integer failure pattern maps

$$F_j=(5H_j-I)C,\quad 0\le j<5.$$

A pattern is +4 on its active fifth and -1 elsewhere; the sum over the five maps vanishes. Their exact Gram matrices are

$$
F_j^T F_k=\begin{cases}
240I_4& j=k,\\
-60I_4&j\ne k.
\end{cases}
$$

Proof: on each orbit the diagonal sum is 12*16+48=240. For different masks the sum is 24*(-4)+36=-60. Different orbit supports are disjoint. QED.

The five pattern vectors have scalar Gram matrix 300I_5-60 11^T, of rank four, with nonzero eigenvalue 300. Hence their combined image W has real dimension sixteen, is orthogonal to the invariant space, and has projector

$$
P_W=\frac1{300}\sum_{j=0}^4 F_jF_j^T.
$$

This follows directly by acting on each F_k and using the vanishing sum. The same identity acts as zero on the orthogonal complement. No claim is made that the full 236-dimensional complement of the invariant code is recoverable.

## 2. Native common clock slips

Let T advance the two corresponding banks together, acting as n→n+1. Their fixed contact section is c(p,d) modulo five. Therefore

$$T^a F_j=F_{j-a\bmod5}.$$

All thirty common signed clock displacements produce only five pattern images; the remaining phase information is degenerate for this specific nonuniform branch and does not need to be measured to recover its logical vector. Here the complex logical coordinate convention pairs independent banks, not the earlier e bit.

The failure state from a contact gate on C(v) is F_0(w)/5 where w=(R-I)v. Any real linear combination of common shifts therefore has the form sum_j lambda_j F_j(w), up to a common scale. By the Gram calculation, every scalar compression of two such common-clock errors is a scalar multiple of I on the four-real-dimensional logical space. This meets the correction criterion of 043 for the restricted common-clock fault family. It does not imply identification of the actual shift. In particular the five patterns are nonorthogonal.

## 3. Exact frame recovery

Consider the five rectangular Kraus operators from the ambient coefficient space to the same space,

$$K_j=\frac{C F_j^T}{\sqrt{18000}}.$$

Since C^T C=60I, their completeness sum is exactly P_W. Add the reject operator I-P_W, whose effect is I-P_W, to obtain a complete ideal instrument. The normalization may be tracked as an exact squared scale; the numerator C F_j^T consists only of signed sums and uniform redistribution.

For any input in W of the particular error form y=sum_k lambda_k F_k(w),

$$K_j y=\frac{300\lambda_j-60\sum_k\lambda_k}{\sqrt{18000}} C(w).$$

Every nonzero outcome thus recovers the same logical ray C(w). The reject branch has zero weight on W. If y=F_k(w) with w nonzero, the outcome j=k has probability 4/5, and each other outcome has probability 1/20. These probabilities sum to one; the instrument does not perfectly diagnose which pattern was present.

Since R^2=-I, the logical numerator -I-R obeys (-I-R)(R-I)=2I. Applied after the frame recovery it restores the original C(v) projectively. Alternatively the numerator (4I+R)(-I-R)=-3I-5R completes the intended contact-comparative gate. These two full invariant-space operators require their own coherent implementation, including cross-bank mixing. Thus this instrument is not a replacement for the primitive-economical repeat-until-success protocol in 048; it identifies an exact restricted fault-recovery interface when additional coherent frame operations are accessible.

## 4. Independent slip obstruction

Advance only the conjugate bank by one tick, leaving the native bank fixed, and denote this ambient permutation by V. In logical real coordinate order (p0 native,p0 conjugate,p1 native,p1 conjugate), direct pattern comparison gives

$$F_0^T V F_0=\operatorname{diag}(240,-60,240,-60).$$

This matrix is not scalar. The compression for the actual failure map F_0(R-I)/5 is likewise nonscalar: R-I is invertible and a scaled orthogonal matrix. Consequently the code and this independent slip cannot both satisfy the real scalar-compression criterion for correcting unknown coherent combinations of these faults.

The result agrees with the maximal-invariant uniqueness theorem of 045: a four-real-dimensional noninvariant code cannot satisfy the full independent bank group criterion. The present calculation gives a concrete one-tick counterexample inside the failure space, not just a dimension bound. If a displacement is independently flagged, a different recovery contract may be possible. Independent orthogonal exchange, local coordinate corruption and faulty measurements are not included in the common-clock theorem.

## 5. Fresh verification

The companion [integer checker](Quantum_Verification/verify_048_049.js) checks the simplex Gram action on five logical test vectors (125 comparisons), every one of the thirty common clock slips on each vector (150 comparisons), and all five frame readouts per slipped vector (750 comparisons). It also checks the exact nonscalar independent-slip diagonal. All passed in fresh execution on 16 December 2026. The projector rank, complete frame instrument and universal recovery are proved above.

These are exact real-coefficient and conditional measurement results. Actual native conjugate contacts, coherent frame access, independent bank storage, and protection throughout physical gate execution remain unverified. The frame is a mathematical comparison of the five actual geometric contact masks, not a claim of five independently available physical detectors.

Related: [044](044_Conjugate_Inverse_Carrier_Contact_Resources.md), [045](045_Independent_Bank_Displacements_and_Invariant_Encoding.md), [046](046_Five_Window_Contact_Gates_and_Protection_Obstruction.md), [048](048_Repeat_Until_Success_Contact_Phase_Gate.md).

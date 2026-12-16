# Independently displacement-equivariant logical gates from a complete native contact cover

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 050 · Version 1.0 · 16 December 2026

**Status:** Exact operator-algebra theorem and finite contact-cover certificate. AI-assisted preparation; not peer reviewed. No physical collective write or seam qualification is claimed.

## Abstract

Preprints 045–049 established a maximal invariant two-bank encoding and the obstruction to sparse contact gates preserving it during execution. We now construct a complete native translated contact cover and an exact displacement-equivariant unitary lift of the desired logical phase gate. Three hundred translated coincidence masks cover every cross-bank station pair of each logical component exactly once; this is minimal among complete covers by these 24-contact masks. Their signed antisymmetric comparative is a rank-four collective generator, commuting with independent displacement of either bank. The entire ambient commutant has real dimension 488. A rational orthogonal lift implements the phase gate of 047 on the invariant code and acts as identity on its orthogonal complement. A continuous family of such lifts preserves the invariant code for every parameter value. The results identify the precise collective algebraic operation needed for continuously protected computation, without claiming that sparse sequential contacts implement it.

## 1. Model and inherited contact geometry

Use two independently writable 120-real-coordinate banks, with labels (b,p,g), b,p binary and g=(n,d) in L=C30×C2. This is the direct-sum coefficient model of 044–045, not a tensor product or a deterministic golden-conjugate copy of one field. The group G=L×L independently translates the two banks. Let C:R^4→R^240 repeat each logical coefficient uniformly over its corresponding sixty-position orbit. Logical order is (p0 native, p0 conjugate,p1 native,p1 conjugate); C^T C=60I. The invariant projector is P=CC^T/60.

The actual rational coordinate coincidence mask of 044 is n mod 5=c(p,d), with c(0,0)=c(1,0)=0, c(0,1)=2, c(1,1)=1. Thus twelve stations per component are selected, twenty-four corresponding pairs in total. This mask is an exact geometric coincidence census, not a certificate of physically eligible scalar seam gates. We retain the assumed signed exchange S of 046, with quarter-turn R_p=(-1)^p J on corresponding bank pairs and identity outside the contact mask, J(x,y)=(-y,x).

## 2. The complete commutant

**Theorem 1.** A real matrix M on the 240-dimensional coefficient space commutes with every independent displacement if and only if each within-bank block between two sixty-position component orbits is a translation convolution, and each cross-bank block between two such orbits is a constant-entry matrix.

Proof. A matrix commutes with the group action if its entries are invariant under simultaneous transformation of their row and column indices. Within one bank, that action translates both stations by the same element of L. The orbits of ordered station pairs are exactly the sixty possible differences. Across banks, independent translation of row and column is transitive on all 60² ordered pairs, forcing a constant entry. The converse follows from the same entry identities. QED.

There are four ordered component blocks per bank, each with sixty free coefficients, and eight directed cross-bank component blocks, each with one free coefficient. Hence the dimension of this real commutant is 2*4*60+8=488.

Its restriction to the four-dimensional invariant code is onto M_4(R), since C M_L C^T/60 is an equivariant lift of any logical matrix M_L. The kernel of the restriction therefore has dimension 472. In particular any nonzero equivariant cross-bank logical mixing coefficient requires the corresponding sixty-by-sixty ambient block to have 3,600 nonzero entries. This is a support theorem for the independently equivariant matrix representation, not a lower bound of 3,600 arithmetic operations for a factorized implementation.

## 3. Exact 300-mask cover

For r in L and j in {0,1,2,3,4}, take the signed contact mask whose paired stations are

$$
(g,g+r),\quad (n(g)+j)\bmod5=c(p,d(g)).
$$

This is the conjugate of a moving-chart contact operation of 046 by a relative bank translation. These are formal conjugated operators; they do not imply that arbitrary relative shifts can be chronologically selected or that the resulting pairs are simultaneous physical contacts without the chart translations.

Call the corresponding signed pair operation S_(r,j). Each has twelve active pairs per component. For every ordered pair (g,h) there is exactly one r=h-g and exactly one j satisfying the mask. Thus the 60×5=300 masks partition all 3,600 cross-bank pairs for each p. They contain 7,200 undirected pairs in total. Since each mask contains only twelve pairs per p, any complete cover of this same pair population by masks of this size needs at least 3,600/12=300 masks. The construction attains the bound.

Write R=diag(J,-J) on logical coordinates. Define the signed antisymmetric comparative

$$
D=\frac12\sum_{r,j}(S_{r,j}-S_{r,j}^T).
$$

The half cancels exactly in each signed pair: it is the original signed skew exchange on that pair and zero elsewhere. Thus D can be constructed directly from integer signed masks without dividing a payload by two. By the unique-pair cover,

$$\boxed{D=C R C^T.}$$

Each coefficient coordinate is contacted in sixty masks. The ordinary operator sum also satisfies

$$
\sum_{r,j}S_{r,j}=240I+D.
$$

On the invariant code this sum acts as 60(4I+R); on its orthogonal complement it acts as 240I. It is not a global scaled isometry with a common norm multiplier; the logical restriction is the scaled gate of 047.

The antisymmetric comparative D is skew-symmetric, of rank four, and commutes with all independent displacements. It annihilates the orthogonal complement of the invariant code. A factorized evaluation uses four orbit sums followed by signed mixing and uniform redistribution: C^T, R, C. This describes the exact collective operation, rather than equating the coherent sum with a sequential product of sparse gates.

## 4. Exact globally equivariant phase lift

The logical phase gate of 047 has representative diag(4+i,4-i)/sqrt(17). Multiplication by a common phase gives the rational unitary representative

$$U_L=\operatorname{diag}(1,(15-8i)/17).$$

In the bank-pair real convention, let E=diag(0_2,-J), and let P1 project onto logical component p=1. For any real parameter t, define the rational Cayley rotation on the second component by

$$U_L(t)=I+\frac{2t E-2t^2P_1}{1+t^2}.$$

It fixes the first component and rotates the second by angle -2 atan(t). At t=1/4 it is the desired rational representative. The full lift is

$$
\mathcal U(t)=I-P+\frac1{60} C U_L(t) C^T.
$$

**Theorem 2.** For all real t this lift is orthogonal, preserves the invariant code, is identity on the complementary subspace, and commutes with every independent displacement.

Proof. On the orthogonal decomposition im C plus its complement, the lift acts as the orthogonal U_L(t) and identity, respectively. The group acts trivially on im C and preserves its complement. The conclusions follow. QED.

In the declared complex structure the logical restriction is complex-linear. The ambient independent-shift action need not itself be complex-linear in that convention; the theorem concerns the real coefficient model. The entire continuous path of exact logical states remains protected under the specified error group. Implementing that path by an actual global operation is a different requirement from showing the algebraic family exists.

At t=1/4 an integer numerator for the complete ambient lift is

$$
\boxed{M=510I+C D_1 C^T,\qquad D_1=\operatorname{diag}(0_2,-I_2-4J).}
$$

Indeed on the logical subspace M gives 510 times U_L, and on the complement it gives 510I. Thus M^T M=510² I on all 240 coordinates. The common denominator 510 can be deferred with the projective norm lineage. No irrational coefficient is needed. The identity, generator and symmetric logical projector terms are expressed as collective sums and redistribution; an implementation still needs a coherent access mechanism for them.

## 5. Verification

The companion [exact verifier](Quantum_Verification/verify_050_051.js) constructs every translated mask from the established geometric residue census. It verifies the 300 masks, all 7,200 pair incidences with multiplicity one, sixty contact incidences per coordinate, and all 57,600 matrix entries of D=C R C^T. It also checks the full numerator transpose-product identity on 240 ambient basis vectors, equivariance with the four generators of the independent displacement group on those basis vectors (960 checks), and the exact logical gate on five test inputs. All checks passed on 16 December 2026. The dimension and minimum cover proofs are analytical.

This paper does not establish a physical all-to-all interaction, an eligible contact schedule with intermediate coherent reads, independent physical quantum hardware, or an implementation of the continuous lift. In particular assembling 300 contact masks by sequential multiplication is not the sum above. The companion paper 051 instead quantifies what can be achieved with refined sequential masks when exact collective access is not assumed.

Related: [044](044_Conjugate_Inverse_Carrier_Contact_Resources.md), [045](045_Independent_Bank_Displacements_and_Invariant_Encoding.md), [046](046_Five_Window_Contact_Gates_and_Protection_Obstruction.md), [047](047_Contact_Comparative_Invariant_Phase_Gate.md), [051](051_Exact_Refined_Contact_Gates_and_Leakage_Bounds.md).

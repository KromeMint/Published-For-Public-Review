# Native H30 comparative-module decomposition: forty-three complete strings and the two residual sectors

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 063 · Version 1.0 · 16 December 2026

**Status:** Exact integral geometric-module decomposition and finite certificate. AI-assisted preparation; not peer reviewed. This publication is a mathematical specification, not an implementation change in the IAM Compute repository.

## 1. Question

Preprint 061 identifies the 1320 independent comparative coordinates of the 1440 directed-edge field of the native 600-cell. Preprint 062 shows that the quotient transports exactly under H30 and proves an order-30 obstruction to a fixed equivariant integral edge section. A rank alone, however, does not specify how those coordinates organize under the clock.

Here we derive a complete integral cyclic-module decomposition using the existing signed H30 action. Forty-three complete thirty-position strings remain, together with one thirty-position string modulo a common increment and one invariant scalar. No additional field or carrier is assumed.

## 2. The native cyclic chart

Let R=Z[S]/(S^30-1), where S acts on a thirty-position string by (Sx)(n)=x(n+1 mod 30). Write N=1+S+...+S^29 for the norm element. Multiples of N in R are precisely the constant strings. The four vertex orbits and 48 directed-edge orbits are those of 062. The edge field is R^48, and a potential is an element of R^4. Index each directed-edge orbit by its source phase, so an orbit e has source vertex orbit a, target orbit b, and phase offset s_e. Its potential difference is S^s_e h_b-h_a. The invisible submodule consists of all such gradients plus a single common constant across every edge.

The certificate regenerates the vertices and clock from doubled golden quaternions, with precisely the enumeration of 062. The relevant orbit incidences, using zero-based indices in this certificate, are:

| Edge orbit | Source orbit | Target orbit | Offset |
|---:|---:|---:|---:|
|2|0|3|28|
|4|0|2|12|
|12|1|2|7|
|1|0|0|7|
|25|2|3|16|

These are geometric orbit labels, not physical port numbers or an assertion of a canonical choice of anchors.

## 3. Integral elimination of the gradient directions

Choose the three orbit arcs 2,4,12 as a tree on the four vertex orbits. Set h_0=0 and solve for h_3, h_2, h_1 successively to make the three edge strings zero by subtracting the potential difference. The explicit formulas are h_3=S^-28 x_2, h_2=S^-12 x_4 and h_1=S^7 h_2-x_12. Negative shifts are complementary positive residues; no backward time evolution is asserted.

This leaves 45 edge strings. Residual potentials preserving the tree gauge have the form h_a=S^o_a f with offsets o=(0,-5,-12,-28) and one arbitrary thirty-position string f. Shift each remaining edge string by S^-o_a. Its residual gradient is now (S^d-1)f, with d=s_e+o_b-o_a modulo thirty.

On edge orbit 1 this is (S^7-1)f. Since 7*13=91=1 modulo thirty, every other residual gradient is an integral multiple of this one:

S^d-1=(1+S^7+...+S^{7(k-1)})(S^7-1), with k=13d mod 30.

For k=0 the parenthesized sum is zero. Subtract the indicated multiple of edge string 1 from each other remaining edge string. All remaining gradient dependence is concentrated in edge string 1. The image of S^7-1 consists exactly of the zero-sum strings: the seven-step cycle visits all thirty positions, and successive prefix sums solve the difference equation whenever the total vanishes. This uses no division.

These are invertible elementary operations on the retained strings after tree normalization. We have not changed the original edge incidences or presumed access to a new geometric gate.

## 4. Common increment elimination and module theorem

Apply the operations of section 3 to the all-one edge field. In the resulting 45 strings its coefficients are constant within each string. Write them c_e. The exact geometric certificate gives c_1=1 and c_25=1. For example orbit 25 has adjusted offset zero and tree-gauged constant multiplier one; it is a unit constant anchor.

Subtract c_e times string 25 from every other remaining string, including string 1. All common increment dependence is now concentrated in string 25, while residual gradients remain confined to string 1. The transformations are invertible before imposing the final quotient.

**Theorem.** The native comparative quotient as a cyclic Z-module is

$$
Q \cong R^{43}\oplus R/(N)\oplus R/(S-1).
$$

Proof. The three tree strings are eliminated by independent potentials. The remaining gradient image is confined to string 1, where it is the zero-sum subgroup (S-1)R=(S^7-1)R. The common increment is confined to string 25, where it is exactly the subgroup of constant strings NR. All other 43 strings are unconstrained. Every transformation is integral and commutes with S on the corresponding quotient. This proves the decomposition. Conversely, arbitrary values in those three factors lift by selecting representatives for the last two quotient strings and reversing the elementary operations. QED.

As an abelian group the dimension count is

$$1320=43\cdot30+29+1.$$

The scalar is the sum of transformed string 1, invariant under all clock shifts. The 29 independent coordinates of the other quotient string may be represented by subtracting its last entry from every entry and omitting the resulting zero. Upon shift, reapply the same subtraction; this is a signed comparative, not a loss of a physical tick. The 43 remaining strings shift directly.

The construction extends to every additive abelian coefficient group M: replace R by M^30 with cyclic action, replace NR by the constant strings, and replace the augmentation quotient by the sum map into M. No invertibility of 2, 3, 5 or 30 is needed.

## 5. Meaning of the residual sectors

Over integers, R/(N) has no nonzero invariant class: if a shift changes a representative by a common integer k, summing its thirty differences forces 30k=0, hence k=0 and the representative is constant. Consequently Q^T has rank 43+1=44, in agreement with 062.

For M=Z/mZ, invariant classes in the residual 29-coordinate string are instead represented by arithmetic progressions whose step k satisfies 30k=0 in M. The step determines the class modulo constants. Thus the invariant quotient is abstractly M^44 plus the annihilator of 30 in M. Its cardinality is m^44 gcd(m,30). This extra fixed-class factor is a characteristic-dependent property of the existing quotient, not additional independent memory capacity. The full additive quotient still has exactly m^1320 possible values in this finite coefficient model.

The scalar and residual string are not freely interchangeable with a forty-fourth regular string: their transport action differs integrally. This sharpens the order-30 obstruction of 062.

## 6. Reproducible verification

The accompanying [exact verification program](Quantum_Verification/verify_063.js) generates the native graph and H30 orbit chart, derives all offsets and constant multipliers, and implements both the compression and expansion using BigInt arithmetic. It reconstructs ten signed edge fields at 1,8,32,128,512 coefficient bits (two per setting), checks exact round-trip coordinate equality, compares all 4800 original two-step comparative rows on each original and reconstructed field (48000 comparisons), and tests arbitrary potential plus common-increment invariance (ten cases).

The entire 1320-coordinate representation is checked against native transport at every one of the thirty phases for each field (300 full-vector comparisons). Reduction modulo 2,3,5,7,30,256 is checked for all ten cases (60 full-vector comparisons). All executed assertions passed on 16 December 2026. The arbitrary-group claim follows from the signed-additive proof, not extrapolation from those finite tests.

The software uses indexed arrays as a verification representation. It does not establish an implemented chronological edge port, independent physical edge-payload persistence, additional holonomy memory, or a physical qubit architecture. The parallel quantum implementation branch is not modified by this publication.

Related: [061](061_Integral_Native_Diamond_Transit_Quotient.md), [062](062_Comoving_Transit_Coordinates_and_H30_Winding.md).

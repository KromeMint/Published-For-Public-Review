# Exact dyadic phase rigidity and the arithmetic boundary of golden state preparation

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 031 · Version 1.0 · 16 December 2026

**Status:** Exact number-theoretic obstruction in the specified phase encoding, paired with the approximate universality result of 030. AI-assisted preparation; not peer reviewed.

## Abstract

The dyadic golden gate set of preprint 030 is approximately universal even though its exactly representable scalar phases are severely restricted. We prove that the only scalar unit complex numbers with real and imaginary parts in Z[phi,1/2] are ±1 and ±i. Thus an infinite-order exact diagonal phase requires leaving the dyadic ring in the present orthonormal phase encoding; this explains why the non-diagonal order-five comparative is a valuable alternative. We also prove that the particular maximally entangled golden state of preprint 025 cannot be represented by an exactly normalized dyadic golden vector, even allowing arbitrary global complex phase. Preprint 029's division by three is therefore an actual arithmetic resource for its exact target rather than an unnecessary normalization choice. Approximation and projective representation are not prohibited.

## 1. Ring and conjugation

Let A=Z[phi] with phi²=phi+1, and D=A[1/2]. The real golden conjugation is sigma(phi)=1-phi. The complex structure J is that of preprint 026; in a fixed logical complex representation its scalar coefficient is i.

We distinguish an exact scalar phase a+ib (a,b in D), a projective gate whose representative may carry a common phase, and an arbitrary exactly norm-preserving matrix over D in the real encoding. A restriction on the first does not automatically restrict the other two.

## 2. Exact scalar rigidity

**Theorem 1.** If a,b belong to D and a²+b²=1, then (a,b) is one of (±1,0),(0,±1).

Proof. Clear a common denominator 2^n to write a=A₀/2^n and b=B₀/2^n with A₀,B₀ in A. Thus A₀²+B₀²=4^n. The ring A modulo 2 is the field F₄, since x²-x-1 reduces to x²+x+1, irreducible over F₂.

If n≥1, reducing the equation modulo 2 gives (A₀+B₀)²=0, so A₀≡B₀ modulo 2. Write B₀=A₀+2C. Then

$$
2A_0^2+4A_0C+4C^2=4^n.
$$

Dividing by two and reducing again modulo two shows A₀²≡0, hence A₀ and B₀ are both divisible by two in A. Remove the common factor and repeat. Consequently a,b themselves lie in A.

Apply the real embedding and its golden conjugate to a²+b²=1. Both a and sigma(a) have absolute value at most one, as do b and sigma(b). Write a=m+n phi with integers m,n. The difference a-sigma(a)=n√5 has absolute value at most two, hence n=0. The same holds for b. The ordinary integer equation a²+b²=1 has exactly the four stated solutions. QED.

Corollary: every exact diagonal unitary with entries in D+iD has diagonal entries among the four Gaussian unit phases. In particular no exact infinite-order diagonal phase is available in this fixed orthonormal representation, whereas non-diagonal matrices over the same ring can have infinite projective order (preprint 030).

This is consistent with preprint 026: (1+i)/2 is an entry of the phase-encoded Hadamard, not a scalar of norm one. The combined operator is unitary even though that individual entry has squared magnitude one-half.

## 3. Exact normalized target obstruction

Recall tau=2-phi=phi^-2, a unit of A, and the desired projective coefficient vector from preprint 025,

$$
s=(1,\tau,\tau,-1),\qquad
s^\dagger s=2(1+\tau^2)=6\tau.
$$

**Theorem 2.** No exactly normalized complex vector on the projective line of s has all entries in D+iD.

Proof. Every nonzero vector on this line equals c s for some complex scalar c. If all its entries belong to D+iD, its first entry c belongs to D+iD. Write c=a+ib. Exact normalization would require

$$
6\tau(a^2+b^2)=1.
$$

Clear powers of two by writing a=A₀/2^n, b=B₀/2^n:

$$
6\tau(A_0^2+B_0^2)=4^n.
$$

The left side vanishes modulo three in A, whereas the right side is one modulo three. The quotient A/3A is nonzero (in fact the field F₉), so this is impossible. QED.

This obstruction is independent of the choice of global complex phase; all such choices are included in c. It also applies to any exact circuit with dyadic golden matrix entries starting from the computational seed, because the ring is closed under matrix multiplication.

The exact preparation in preprint 029, which uses a coefficient denominator of six, escapes the obstruction. Division by three (or another enlargement of the coefficient system that makes the normalization equation soluble) is necessary for that specific target within this representation. The unnormalized projective vector is already native golden data, and a separately tracked norm can yield the same normalized read weights without storing normalized coefficients. That would change the state representation and is not a contradiction.

## 4. Exact versus approximate control

The combined result of preprints 030 and 031 is instructive:

| Resource or target | Exact dyadic golden status |
|---|---|
| Signed binary exchanges and quarter-phase | Available in the declared model |
| Phase-encoded Hadamard | Available |
| Local order-five quaternion comparative | Available |
| Infinite projective order of a gate word | Available |
| Dense projective two-qubit control | Proven in declared model |
| Infinite-order scalar unit phase | Impossible in fixed dyadic encoding |
| Exactly normalized golden CHSH state of 025 | Impossible in fixed dyadic encoding |
| Arbitrarily accurate approximation of that state | Permitted by density |
| Exact target using the broader arithmetic of 029 | Available algebraically |

In particular universality does not mean exact representability of all target unitaries or states. Exact-state preparation and approximate universal gate control have different arithmetic resource requirements.

No claim is made that every broader exact gate is physically available, that the original finite permutation group alone is universal, or that these theorems establish a quantum advantage.

## 5. Verification

The analytic proofs do not require enumeration. As an independent small diagnostic, [verify_030_031.js](Quantum_Verification/verify_030_031.js) exhausts numerator golden pairs with each integer coefficient from -4 to 4 and common denominators 2^n for n=0,1,2,3. All twelve representations satisfying the norm equation in that finite box reduce to the four permitted scalar phases. Multiple representations of the same phase are counted separately. The diagnostic was freshly executed in JavaScript using exact BigInt arithmetic on 16 December 2026. It supplements, but does not replace, the modular descent proof.

Related preprints: [025 — golden joint registration](025_Golden_Joint_Registration_and_Exact_CHSH_Witness.md), [026 — phase-encoded Hadamard](026_Native_Hadamard_from_Signed_Fold_Comparatives.md), [029 — exact preparation](029_Coherent_Preparation_of_Golden_Entangled_State.md), [030 — dyadic universality](030_Dyadic_Universal_Gates_from_Native_Order_Five.md).

## Conclusion

The IAM comparative gate model can approximate arbitrary logical two-qubit unitaries using dyadic golden arithmetic while still possessing rigorous exact-arithmetic obstructions. The original H5 generator avoids the need for an infinite-order diagonal scalar. The specific golden entangled state, by contrast, retains a genuine denominator-three normalization requirement. This separates mathematical control, exact arithmetic and physical execution rather than conflating them.

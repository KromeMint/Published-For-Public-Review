# Multichannel algebraic carriers and cyclotomic Root String folding

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M016 · 15 December 2026 · Version 1.0

## Abstract

We generalize the common circular, hyperbolic and elliptic phase carrier of M015 to m independent quadratic channels. For distinct nonzero complex parameters, the common multiquadratic carrier has genus 1+2^(m−1)(m−2). We give a complete character-indexed basis of holomorphic differentials, and prove that their primitives together with the m elementary conic phase primitives are algebraically independent over the carrier function field. For a cyclotomic choice of parameters the full differential product folds to (1−x^(2m))^−1/2; all Taylor coefficients outside multiples of m vanish in the corresponding squared radial variable. We give the exact integer-cleared convolution and a certified positive real integral readout. The generalized Humbert curve geometry and character decomposition have substantial prior literature; the specific comparative phase family, residue/period proof and Root String folding formulation are presented for review. Fresh exact computation checks 1,291 differential labels, 87,380 character orthogonality identities, 502 subset labels and 492 cyclotomic convolution coefficients.

## 1. Multiquadratic comparative carrier

Let m≥1 and let λ_1,...,λ_m be pairwise distinct nonzero complex numbers. Define S_m as the smooth connected projective curve with function field

$$
F=\mathbb C(x,y_1,\ldots,y_m),\qquad y_i^2=1-\lambda_i x^2.
$$

The square roots are initially chosen to equal one at x=0. This is a chosen analytic germ, not an assertion that the signs are globally single-valued functions of x. For each nonempty subset I of {1,...,m}, let Y_I=Π_(i∈I)y_i. Then

$$
Y_I^2=\prod_{i\in I}(1-\lambda_i x^2).
$$

The identity is purely algebraic and is independent of the choice of local branches. In the case m=2, λ_1=1, λ_2=−1, this is the circle/hyperbola common carrier of M015.

**Theorem 1.** The projection x has degree 2^m, and the genus of S_m is

$$
\boxed{g_m=1+2^{m-1}(m-2).}
$$

Proof. Each radicand has two simple zeros, disjoint from the zeros of every other radicand. Every nonempty product has a simple zero, so is not a square in C(x). The square classes are therefore independent; the elementary multiquadratic extension theorem gives degree 2^m with Galois group (C2)^m acting by independent sign reversals.

At each of the 2m branch values exactly one square root ramifies with index two; the other roots are locally nonzero units and admit local analytic square roots. Hence there are 2^(m−1) points of index two above each such value. Infinity is unramified since all radicands have even pole order and nonzero leading coefficients. Riemann–Hurwitz gives 2g_m−2=−2·2^m+2m·2^(m−1), yielding the formula. QED.

This is a generalized Humbert (generalized Fermat of type (2,2m−1)) curve with paired branch values; its genus is not a previously unknown genus formula. The m=1 case is a conic of genus zero. The construction is auxiliary mathematics and not a claim that these curves are subgroups or physical clock trajectories of the 600-cell.

For each subset I of size s≥1, the quotient with function field C(x,Y_I) is a double cover of the projective line branched at 2s distinct finite points. Its genus is s−1. The full carrier maps to this quotient with degree 2^(m−1), by the fixed-field theorem for the sign character indexed by I. The quotient is a conic when s=1, elliptic when s=2, and hyperelliptic when s≥3.

## 2. Theorem 2 — Complete comparative differential basis

For every subset I of size s≥2 and each j=0,...,s−2 define

$$
\omega_{I,j}=\frac{x^j\,dx}{Y_I}.
$$

These form a basis of the space H^0(S_m,Ω¹) of holomorphic differentials.

Proof. At an ordinary finite point each denominator is nonzero. At a branch point belonging to radicand i, a local parameter is y_i, and x−x_0 has order two, so dx has order one. If i∈I, the denominator has order one; otherwise its order is zero. Both cases give regularity.

At infinity t=1/x is a local parameter and each y_i has a simple pole. Therefore ω_(I,j) has order s−j−2≥0. Thus every listed differential is holomorphic.

Let ε=(ε_1,...,ε_m) be a sign reversal. The differential transforms by the character χ_I(ε)=Π_(i∈I) ε_i. Distinct subsets give distinct characters, and averaging against χ_I isolates that subset's contribution, by character orthogonality. Within one subset the polynomials 1,x,...,x^(s−2) are independent over C. Hence all the listed differentials are linearly independent over C. Their total count is

$$
\sum_{s=2}^m\binom ms(s-1)=1+2^{m-1}(m-2)=g_m.
$$

Since a smooth compact curve of genus g has g independent holomorphic differentials, the list is complete. QED.

In particular the character subspace for I is the pullback of the complete differential space on the quotient curve C(x,Y_I), of dimension |I|−1. This identifies the differential decomposition, not an integral decomposition of the full period lattice or a principal polarization isomorphism. Existing work on Jacobians of generalized Fermat curves addresses stronger isogeny statements.

For m=3 the carrier has genus five: the three two-element subsets supply one differential each, and the three-element subset supplies two. For m=4 the genus is seventeen: six pair channels, eight channels from triples, and three from the full subset. The count distinguishes independent holomorphic differentials from the mere number of subsets.

## 3. Theorem 3 — Algebraic independence of the varying phase hierarchy

Let U_i be a local primitive of η_i=dx/y_i, and let V_(I,j) be a local primitive of ω_(I,j). Fix all primitive constants at the ordinary basepoint x=0 on the chosen sheet. Then

$$
\boxed{\operatorname{trdeg}_{F}F(U_1,\ldots,U_m,(V_{I,j})_{I,j})
=m+g_m.}
$$

The same conclusion holds over every finite algebraic extension of F.

Proof. Each η_i is regular away from infinity, by the same local branch calculation as above. Choose constants c_i with c_i²=−λ_i. The 2^m infinity points have local expansions y_i=ε_i c_i/t+O(t), t=1/x, with all sign choices ε_i. The residues are

$$
\operatorname{Res}_{\epsilon}(\eta_i)=-\epsilon_i/c_i.
$$

Every ω_(I,j) has zero residue everywhere. The residue matrix for the η_i has rank m: multiply the i-th column by −c_i to obtain distinct coordinate sign characters, which are orthogonal on the full sign cube. Consequently any constant complex linear combination of the listed differentials with all periods zero must have all its η_i coefficients zero, by integrating small loops about infinity.

The remaining combination is holomorphic on the compact carrier. If all its periods vanish, path integration gives a single-valued holomorphic primitive on the compact connected curve, which must be constant. Hence the combination is zero, and Theorem 2 forces all its coefficients zero. In applying this argument on the punctured surface one may fill in the missing points, because the remaining differential is holomorphic there.

Thus the complex span of the vectors of all loop periods is the entire C^(m+g_m): otherwise some nonzero linear functional would annihilate all the periods. Choose m+g_m loops with independent period vectors.

Suppose there were a nonzero polynomial relation over F among the chosen local primitives. Choose an ordinary point where all the coefficient functions are finite and at least one is nonzero, and continue the relation along the selected loops. The loops can be taken to avoid all coefficient poles and any other finitely many forbidden points. The meromorphic coefficients return unchanged, while the primitives acquire additive period vectors. Arbitrary integer repetitions and inverses of these loops force the specialized polynomial to vanish on a translate of a full integer grid under an invertible complex linear transformation.

A nonzero polynomial in d variables cannot vanish on all of Z^d: hold d−1 coordinates fixed and apply the univariate root bound, then induct on the coefficient polynomials. The transformed polynomial is nonzero, a contradiction. This proves the transcendence degree formula.

Finally an algebraic extension of the base field does not change transcendence degree after forming the compositum; apply the tower law to the field generated by the primitives. QED.

The theorem is about varying analytic functions, not special values of those functions at a fixed algebraic endpoint. It does not establish numerical algebraic independence of e, π, or higher periods. Nor does it imply that every primitive gives a separate real-valued physical channel: most cyclotomic parameters are complex. The proof uses classical periods, residues and monodromy, with the explicit character basis of this carrier.

## 4. Theorem 4 — Cyclotomic comparative folding

Choose a primitive m-th root of unity ζ and let λ_i=ζ^i, i=0,...,m−1. Reindex the channels accordingly. With s=x², define the formal generating series

$$
B_i(s)=\sum_{k\ge0}b_k\zeta^{ik}s^k,\qquad
b_k=\binom{2k}{k}/4^k.
$$

The binomial series gives B_i(s)=(1−ζ^i s)^−1/2 with constant term one. The polynomial product identity ∏_(i=0)^(m−1)(1−ζ^i s)=1−s^m implies

$$
\boxed{\prod_{i=0}^{m-1}B_i(s)=\sum_{k\ge0}b_k s^{mk}.}
$$

Indeed the square of either side is (1−s^m)^−1, and a formal square root with constant term one is unique over C. Thus the exact coefficient identity for each k≥0 is

$$
\sum_{k_0+\cdots+k_{m-1}=k}
\prod_{i=0}^{m-1}(b_{k_i}\zeta^{ik_i})
=\begin{cases}
 b_{k/m}&m\mid k,\\
 0&m\nmid k.
\end{cases}
$$

After multiplying by 4^k this becomes an identity in the cyclotomic integer ring Z[ζ]:

$$
\boxed{\sum_{\sum k_i=k}\prod_i
\left(\binom{2k_i}{k_i}\zeta^{ik_i}\right)
=\begin{cases}
4^{k-k/m}\binom{2k/m}{k/m}&m\mid k,\\
0&m\nmid k.
\end{cases}}
$$

The powers of ζ may be computed using polynomial multiplication and reduction modulo the monic cyclotomic polynomial Φ_m. Central binomial coefficients may be formed by Pascal addition. This is an exact finite numerator convolution for each order, with no floating-point roots of unity. It extends the m=2 sign-alternating cancellation of M015 to the entire cyclotomic family. The generating function identity itself is a direct classical binomial and cyclotomic identity, not a claim of discovery of either.

The full subset curve is

$$
w^2=1-x^{2m},
$$

of genus m−1. The m−1 holomorphic differential channels from this quotient alone are x^j dx/w, 0≤j≤m−2. For m=2 this includes the lemniscatic arc. For m≥3 these are higher-genus hyperelliptic integrals, not all ordinary Euclidean arclengths.

## 5. Certified real readout

For the full product channel the positive real branch on 0≤x<1 is w=√(1−x^(2m)). Let

$$
A_{m,j}(x)=\int_0^x\frac{t^j\,dt}{\sqrt{1-t^{2m}}},
\qquad 0\le j\le m-2,\ m\ge2.
$$

Expanding and integrating gives

$$
A_{m,j}(x)=\sum_{k\ge0}
\frac{b_k x^{2mk+j+1}}{2mk+j+1}.
$$

If S_n is the sum of the first n terms, then

$$
0\le A_{m,j}(x)-S_n(x)
\le\frac{x^{2mn+j+1}}{(2mn+j+1)(1-x^{2m})}.
$$

Proof. On a compact real interval below one the binomial series converges uniformly. Since 0<b_k≤1 and every omitted denominator is at least the first omitted denominator, sum the geometric majorant. QED.

For an algebraic real endpoint strictly below one, rational endpoint brackets, monotonicity and this error bound give arbitrary certified precision using exact rational arithmetic. At x=1 the displayed remainder bound is not applicable. The improper integral nevertheless converges: near one, 1−t^(2m)≥1−t, and its tail from a to one is bounded by 2√(1−a) because t^j≤1. This supplies a separate certified endpoint method. In beta-function notation A_(m,j)(1)=B((j+1)/(2m),1/2)/(2m), by substitution u=t^(2m). This last expression is standard and does not by itself prove transcendence of an arbitrary special value.

A common golden reference x=φ^−1/2 is algebraic and lies strictly below one, so it is admitted in every positive real full-product readout. No torsion or special-value transcendence classification for m>2 is asserted by this paper.

## 6. Fresh exact verification

The following Python 3 script was executed on 15 December 2026 with SymPy. It counts the holomorphic basis labels, checks every pair of characters for m=1,...,8, and independently computes the numerator convolution for m=1,...,12 through order 40. The convolution first takes place in Z[z]/(z^m−1); reducing modulo Φ_m then selects the primitive-root value. The expected coefficients are computed separately by the closed formula.

~~~python
from math import comb
from sympy import Poly, symbols, cyclotomic_poly, ZZ
z=symbols('z')
counts={'basis_labels':0,'character_checks':0,
        'convolution_coefficients':0,'subsets':0}
for m in range(1,9):
    labels=[(s,j) for s in range(1,1<<m)
            for j in range(max(0,s.bit_count()-1))]
    assert len(labels)==1+2**(m-1)*(m-2)
    counts['basis_labels']+=len(labels)
    for s in range(1<<m):
        for t in range(1<<m):
            assert sum((-1)**((u&(s^t)).bit_count())
                       for u in range(1<<m))==((1<<m) if s==t else 0)
            counts['character_checks']+=1
    assert sum(comb(m,k)*(k-1) for k in range(2,m+1))==len(labels)
    counts['subsets']+=(1<<m)-1
for m in range(1,13):
    N=40
    A=[[1]+[0]*(m-1)]+[[0]*m for _ in range(N)]
    for i in range(m):
        C=[[0]*m for _ in range(N+1)]
        for k in range(N+1):
            for j in range(k+1):
                b=comb(2*j,j)
                for t,v in enumerate(A[k-j]):
                    C[k][(t+i*j)%m]+=b*v
        A=C
    P=Poly(cyclotomic_poly(m,z),z,domain=ZZ)
    for k,row in enumerate(A):
        expected=(4**(k-k//m)*comb(2*(k//m),k//m)
                  if k%m==0 else 0)
        assert Poly(sum(v*z**i for i,v in enumerate(row))-expected,
                    z,domain=ZZ).rem(P).is_zero
        counts['convolution_coefficients']+=1
print(counts)
~~~

Executed output:

    {'basis_labels': 1291, 'character_checks': 87380,
     'convolution_coefficients': 492, 'subsets': 502}

All assertions passed. The label and subset counts are enumeration counts rather than independent numerical evaluations of periods. The genus, analytic independence and arbitrary-accuracy enclosure statements follow from the symbolic proofs; no period numerical quadrature or hardware benchmark was run. The code is a formatting-equivalent transcription of the executed file, with an unused import removed.

## 7. Prior literature and review boundaries

* A decomposition of the Jacobian of a Humbert-Edge curve, arXiv:1905.12690, https://arxiv.org/abs/1905.12690 . Prior generalized Humbert geometry and Jacobian decomposition.
* Representations on canonical models of generalized Fermat curves and their syzygies, Quarterly Journal of Mathematics 76 (2025), https://academic.oup.com/qjmath/article/76/1/95/7931587 . Prior canonical representation theory for generalized Fermat curves.
* Decomposition of Jacobians of generalized Fermat curves, Advances in Geometry (2026), https://doi.org/10.1515/advgeom-2026-0001 . Related established decomposition research.
* Prime Framework M012–M015, especially M015, A Common Golden Carrier for Circular, Hyperbolic and Elliptic Phase: Exact Endpoint Classification and Functional Independence. https://github.com/KromeMint/Published-For-Public-Review .

The genus formula and character decomposition are established mathematics. The phase primitive theorem is an explicit application of classical Abelian-integral monodromy, not a claim of novelty for differential algebra or the general independence criterion. The cyclotomic convolution is an elementary specialization of binomial and cyclotomic identities. The proposed contribution is their precise comparative String organization, full phase count, and unified higher-channel readout. The targeted literature review is preliminary and does not establish priority. No assertion is made about numerical algebraic independence, general torsion over radical towers for higher genus, a physical law, or an implemented IAM hardware extension.

Standalone mathematical preprint; AI-assisted derivation and exact computational verification; not peer reviewed.

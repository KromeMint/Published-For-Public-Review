# Complementary period pairing and exact prime-power rank in the comparative curve hierarchy

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M020 · 15 December 2026 · Version 1.0

## Abstract

For the complete positive period channels of C_m: w²=1−x^(2m), we obtain the exact complementary ratio I_(m,r)/I_(m,m−r)=cot(πr/(2m)). Thus two individually transcendental measurements have an algebraic ratio. For every odd prime power m=p^n, we show that these pairings generate all algebraic-linear relations among the m−1 complete positive channels: their span over the algebraic numbers has dimension (m−1)/2. The proof uses the odd-degree quotient D_m, its cyclotomic isogeny decomposition, an elementary congruence proving primitivity of each CM type, and the established analytic subgroup theorem of Wüstholz. For m=5 we obtain an explicit golden-related quadratic identity between four periods. The beta reflection formulas, CM theory and linear relations of rational beta values have substantial prior literature, including Wolfart–Wüstholz; we present a specialized derivation in the comparative hierarchy, not an exclusive originality claim. Exact computation checks 41 prime-power CM types, 5,844 candidate stabilizers and the golden polynomial identity. A separate high-precision, noncertified numerical diagnostic checks 1,770 complementary ratios.

## 1. Scope and notation

Let m≥2 be an integer. On the smooth projective model of the algebraic curve

    C_m: w²=1−x^(2m),

write

$$
I_{m,r}=\int_0^1\frac{x^{r-1}\,dx}{\sqrt{1-x^{2m}}},
\qquad 1\le r<m.
$$

The positive branch of the square root is used. These are the complete channels L_(m,j) of M016–M019 with r=j+1. The genus is m−1 and the corresponding holomorphic differentials are x^(r−1)dx/w. The integrals are positive and finite; they are individually transcendental by the period argument of M017 using an established transcendence theorem. Their exact finite algebraic endpoint does not make the associated scalar integral algebraic.

Let Qbar denote the field of algebraic numbers embedded in C. We investigate linear dependence over Qbar of these particular numerical values. This is different from functional algebraic independence in M015–M016, and also different from algebraic independence of numerical values. No implication from one such notion to the other is presumed.

## 2. Theorem 1 — Exact complementary pairing

For every m≥2 and 1≤r<m,

$$
\boxed{\frac{I_{m,r}}{I_{m,m-r}}=\cot\left(\frac{\pi r}{2m}\right).}
$$

Proof. Substitute t=x^(2m), and put a=r/(2m). The beta integral gives I_(m,r)=B(a,1/2)/(2m). Its complementary parameter is 1/2−a. Euler's beta-gamma identity and the gamma reflection formula give

$$
\frac{B(a,1/2)}{B(1/2-a,1/2)}
=\frac{\Gamma(a)\Gamma(1-a)}
{\Gamma(1/2+a)\Gamma(1/2-a)}
=\frac{\pi/\sin(\pi a)}{\pi/\cos(\pi a)}
=\cot(\pi a).
$$

All arguments lie strictly between zero and one where necessary, so there are no poles or sign ambiguities. QED.

The ratio is nonzero algebraic: with ξ=exp(π i r/m), a root of unity, cot(πr/(2m))=i(ξ+1)/(ξ−1). Therefore every complementary pair is algebraically proportional, and

$$
\dim_{\overline{\mathbb Q}}\operatorname{span}\{I_{m,r}:1\le r<m\}
\le \lfloor m/2\rfloor.
$$

The possible fixed pair r=m/2 when m is even gives the identity ratio one. No claim is yet made that this upper bound is sharp for all composite even or odd m.

A further exact arithmetic fact: the ratio of a nonfixed complementary pair is irrational. If the positive cotangent were rational, ξ=(cot(πa)+i)/(cot(πa)−i) would lie in Q(i), whose only roots of unity are ±1,±i. Since 0<a<1/2, the only possibility is ξ=i, i.e. a=1/4. Thus each nonfixed pair is linearly independent over Q while dependent over Qbar. This is not a contradiction.

## 3. Theorem 2 — Odd prime-power completeness

Let m=p^n with p an odd prime and n≥1. Then

$$
\boxed{\dim_{\overline{\mathbb Q}}\operatorname{span}\{I_{m,r}:1\le r<m\}
=(m-1)/2.}
$$

A basis is the set of even-indexed channels I_(m,2k), 1≤k≤(m−1)/2. Every algebraic-linear relation is a linear combination of the complementary-pair identities from Theorem 1.

### 3.1. Odd-degree quotient and cyclotomic factors

The degree-two morphism (x,w)↦(u=x²,v=w) maps C_m to

    D_m: v²=1−u^m.

Since m is odd, D_m has genus g=(m−1)/2. Its holomorphic basis is η_k=u^(k−1)du/v, 1≤k≤g. Pullback gives 2 x^(2k−1)dx/w, so the positive integrals on D_m are exactly 2 I_(m,2k).

The automorphism T:(u,v)↦(ζ_m u,v), for ζ_m a primitive m-th root, acts on η_k by ζ_m^k. On the complexified rational first cohomology the eigenvalues are ζ_m^k and their conjugates, each nontrivial m-th root exactly once. The characteristic and minimal polynomial on rational first cohomology is therefore (X^m−1)/(X−1). The action on the Jacobian is faithful on rational homology.

The rational idempotents of the resulting algebra

$$
\mathbb Q[T]\cong\prod_{j=1}^n\mathbb Q(\zeta_{p^j})
$$

give, after clearing denominators, abelian subvarieties A_(p^j) whose addition map is an isogeny onto J(D_m). Indeed the orthogonal idempotents sum to identity; their images have direct-sum rational homology and exhaust it. For d=p^j the rational homology of A_d has dimension φ_E(d), where φ_E denotes Euler's totient (not the golden ratio). Its abelian dimension is φ_E(d)/2. The induced action of Q(ζ_d) has degree twice that dimension, so it is a CM action. The holomorphic CM type is identified by the eigenvalues on forms as

$$
S_d=\{a:1\le a\le(d-1)/2,\ \gcd(a,d)=1\}.
$$

Using a dual or inverse convention for the CM embeddings replaces this type by its conjugate and does not change its stabilizer. The computation follows because eigenvalues of exact order d among ζ_m^k have k=(m/d)a; the bound k≤(m−1)/2 is equivalent to a≤(d−1)/2. All factors and differential bases are defined over the algebraic numbers. This is the usual cyclotomic decomposition of the odd-degree hyperelliptic Jacobian.

### 3.2. Elementary primitive CM certificate

For d=p^j put H=(d−1)/2 and J=(d/p−1)/2. Then

$$
\sum_{a\in S_d}a=\frac{H(H+1)}2-p\frac{J(J+1)}2.
$$

Multiplying by eight gives d²−1−p((d/p)²−1). Reducing modulo d gives

$$
\boxed{8\sum_{a\in S_d}a\equiv p-1\pmod d.}
$$

Here d²/p is divisible by d since p divides d. The sum is a unit modulo d because p is odd and p does not divide p−1.

Suppose a unit b modulo d stabilizes S_d under multiplication. Summing the residues in the invariant set gives (b−1)Σ_(a∈S_d)a≡0 mod d. The unit-sum identity forces b≡1 mod d. Thus the stabilizer of this CM type is trivial.

By the standard CM primitivity criterion for an abelian Galois CM field, a trivial stabilizer makes the type primitive, and a CM abelian variety of primitive type is simple over C. Consequently each A_(p^j) is absolutely simple. Their dimensions p^(j−1)(p−1)/2 are strictly increasing with j, so no two are isogenous. This last distinction is important: the argument does not assume simplicity of the whole composite-degree Jacobian.

### 3.3. Period vector and Wüstholz's theorem

Choose a path γ on D_m from (0,1) to (1,0) along the positive sheet and then to (0,−1) along the negative sheet. Its η_k integral is 4 I_(m,2k). The automorphism T fixes both endpoints of this path, so Γ=γ−Tγ is a closed cycle, with period vector

$$
\Pi_k=\int_\Gamma\eta_k
=4(1-\zeta_m^k)I_{m,2k},\qquad 1\le k\le g.
$$

Each coordinate is nonzero. In particular the projection of this period vector into every cyclotomic factor is nonzero, because each factor has a nonempty set of the corresponding eigenforms. The coefficients of the differential bases and of the coordinate change under the isogeny are algebraic.

We use the established analytic subgroup theorem of Wüstholz in its standard period form: for an abelian variety over Qbar, a nonzero period vector lying in a Qbar-defined linear subspace of its Lie algebra is contained in the Lie algebra of an algebraic subgroup lying in that subspace. Equivalently, on a squarefree product of simple, mutually nonisogenous CM varieties the nonzero holomorphic eigenperiod coordinates have no algebraic-linear relation. This is prior transcendence theory, not a theorem proved here.

To see the application directly, transfer the vector via the differential of the isogeny to the Lie algebra of the product of the A_d. A period may become a rational period under the inverse isogeny, but its exponential is still an algebraic torsion point (or one may multiply the vector by the degree to obtain a genuine period). Every factor projection of the vector is nonzero. Any algebraic-linear relation among its g coordinates would place it in a proper Qbar-defined hyperplane. The analytic subgroup theorem would then give a proper connected algebraic subgroup with Lie algebra containing the vector. In a product of pairwise nonisogenous simple abelian varieties, every connected algebraic subgroup is a product of some of the factors up to isogeny. This follows from Poincaré reducibility and the vanishing of homomorphisms between nonisogenous simple varieties. A subgroup containing the vector must project nontrivially onto every factor, hence must be the full product. This contradicts containment in the proper hyperplane.

Thus all g coordinates are linearly independent over Qbar. Multiplying each by the nonzero algebraic inverse of 4(1−ζ_m^k) preserves independence, giving the stated independence of the even-indexed I_(m,2k). Since m is odd, each pair {r,m−r} contains exactly one even index. Theorem 1 expresses its odd-indexed member as an algebraic multiple of the even-indexed one. There are g disjoint pairs, so the rank is exactly g and their g relations span the entire relation space. QED.

This theorem is a special case of the much broader established theory of linear relations among rational beta values (Wolfart–Wüstholz). Its purpose is to provide a short direct certificate for this comparative family, including the elementary unit-sum proof of CM primitivity. It neither proves a new general analytic subgroup theorem nor claims priority over existing beta-value or CM literature.

## 4. Theorem 3 — Exact fivefold golden period relation

Write φ=(1+√5)/2. For m=5, the pair ratios are cot(π/10) and cot(π/5). Their ratio is √5. For completeness, the usual golden pentagon cosine identities cos(π/5)=φ/2 and cos(2π/5)=(φ−1)/2 give

$$
\left(\frac{\cot(\pi/10)}{\cot(\pi/5)}\right)^2
=\frac{(2+\phi)(3-\phi)}{(2-\phi)(1+\phi)}
=5.
$$

The last equality follows from φ²=φ+1, and all cotangents are positive. Consequently

$$
\boxed{I_{5,1}I_{5,3}=\sqrt5\,I_{5,2}I_{5,4}
=(2\phi-1)I_{5,2}I_{5,4}.}
$$

There are exactly two algebraic-linearly independent complete positive period channels at m=5, by Theorem 2. The ratio I_(5,2)/I_(5,4) is transcendental, since otherwise it would give an algebraic-linear relation between the two basis members. The quadratic identity displayed above is already a consequence of the two pair relations; it is not an extra independent nonlinear relation and does not prove algebraic independence of the two basis members.

For clarity, these are numerical periods on the declared algebraic curves, not a claim of a pentagonal physical clock realization. The golden coefficient in the identity is exact.

## 5. Reproducible verification

The following code was executed in Python with SymPy and mpmath in the current session. The stabilizer checks and golden identity are exact; the beta comparison is a separate high-precision numerical diagnostic, not a certified enclosure. It is not used to prove transcendence or independence.

~~~python
from math import gcd
from sympy import primerange, symbols, rem, expand
from mpmath import mp
mp.dps=65
nfields=nstabs=0
for p in primerange(3,100):
    d=int(p)
    while d<=1000:
        S={a for a in range(1,(d+1)//2) if gcd(a,d)==1}
        assert len(S)==(d-d//p)//2
        assert (8*sum(S)-(p-1))%d==0
        assert gcd(sum(S),d)==1
        for u in range(1,d):
            if gcd(u,d)==1:
                assert ({(u*a)%d for a in S}==S)==(u==1)
                nstabs+=1
        nfields+=1
        d*=p
phi=symbols('phi')
assert rem(expand((2+phi)*(3-phi)-5*(2-phi)*(1+phi)),
           phi**2-phi-1,phi)==0
npairs=0
err=mp.mpf(0)
for m in range(2,61):
    for r in range(1,m):
        a=mp.mpf(r)/(2*m)
        b=mp.mpf(m-r)/(2*m)
        ratio=mp.beta(a,mp.mpf('.5'))/mp.beta(b,mp.mpf('.5'))
        rel=abs(ratio*mp.tan(mp.pi*a)-1)
        assert rel<mp.mpf('1e-60')
        err=max(err,rel)
        npairs+=1
print(nfields,nstabs,npairs,mp.nstr(err,5))
for r in range(1,5):
    print(r,mp.nstr(mp.beta(mp.mpf(r)/10,mp.mpf('.5'))/10,22))
~~~

Executed output:

    41 5844 1770 7.4778e-65
    1 1.132308697521575372146
    2 0.6268653124086036334577
    3 0.455444308796217206214
    4 0.3679093980405880821727

All assertions passed. The 1,770 numerical cases count ordered complementary ratios, including both directions and fixed pairs; they are not distinct relation generators. The exact stabilizer checks cover primes below 100 and their powers at most 1000, not all prime powers by enumeration. The proof is general. No independent numerical quadrature or certified interval computation is claimed. No numerical algorithm proves the asserted linear independence: it follows from CM primitivity and Wüstholz's theorem.

## 6. Prior work and limitations

* NIST Digital Library of Mathematical Functions, §§5.5 and 5.12, gamma functional relations and beta identities: https://dlmf.nist.gov/5.5 and https://dlmf.nist.gov/5.12 . Classical basis of Theorem 1.
* J. Wolfart and G. Wüstholz, *Der Überlagerungsradius gewisser algebraischer Kurven und die Werte der Betafunktion an rationalen Stellen*, Math. Ann. (1985), DOI 10.1007/BF01455911. Established general research on algebraic-linear relations among rational beta values. The exact rank result here should be regarded as a specialized consequence and direct derivation within that literature.
* *An exploration of degeneracy in abelian varieties of Fermat type*, section discussing the Jacobian of y²=x^m−1 and primitive CM types: https://pure.mpg.de/rest/items/item_3624242_2/component/file_3624243/content . Closely related prior CM geometry, including the cyclotomic factors.
* *Constructing genus-3 hyperelliptic Jacobians with CM*, DOI 10.1112/S1461157016000322, for the standard primitivity/stabilizer criterion. The accessible article text states the criterion that a CM type is primitive if and only if the associated CM variety is simple.
* Ziyang Gao and Emmanuel Ullmo, *Hodge cycles and quadratic relations between holomorphic periods on CM abelian varieties*, DOI 10.1017/S1474748025101291, §1.1. The accessible article text states the established Wüstholz linear independence result and distinguishes it from open polynomial period relations. The underlying theorem is G. Wüstholz, *Algebraische Punkte auf analytischen Untergruppen algebraischer Gruppen*, Ann. Math. 129 (1989), 501–517.
* Prime Framework M016–M019, https://github.com/KromeMint/Published-For-Public-Review . Internal origin of the comparative curve and period-channel notation.

Targeted literature screening found substantial established mathematics directly covering the underlying period and CM theory. The contribution is an explicit complementary-pair rank derivation for the prime-power comparative family, including its golden fivefold identity. Priority for the specific elementary presentation is unconfirmed. The paper does not classify all algebraic-linear relations for arbitrary composite m or prove numerical algebraic independence of the independent basis periods, e, or π. It does not address every incomplete period phase or the remaining pairwise golden nonclosure problem of M019. No physical or hardware performance claim is made.

Standalone AI-assisted mathematical preprint; not peer reviewed.

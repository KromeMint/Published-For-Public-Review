# Signed residue rank and multiplicative period relations

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M022 · 15 December 2026 · Version 1.0

## Abstract

We extend the linear period classification of M021 to a proven lattice of multiplicative identities. For the m−1 positive complete period channels of the curve w²=1−x^(2m), the binary residue-signature matrix has rational rank exactly φ_E(2m)/2, where φ_E denotes Euler's totient. The proof uses odd Dirichlet characters and the nonvanishing of their primitive first generalized Bernoulli numbers. Every integer vector in the matrix kernel gives an algebraic period monomial, by the established Koblitz–Ogus gamma-product criterion. This kernel is saturated, of rank m−1−φ_E(2m)/2. Its equality with the entire lattice of algebraic monomials is conditional on the Rohrlich conjecture; no conjectural converse is used as a theorem. We further derive an explicit odd-multiplier distribution identity, giving algebraic factors without an existence-only criterion. The fivefold identity at index 25 has coefficient √5=2φ−1 and relates six channels in distinct linear proportionality classes. These statements are a specialized synthesis of classical gamma distributions, cyclotomic character theory and the comparative period hierarchy, with priority unconfirmed.

## 1. Definitions

For m≥2, N=2m, and 1≤r<m put

$$
I_{m,r}=\int_0^1\frac{x^{r-1}\,dx}{\sqrt{1-x^{2m}}}
=\frac{1}{2m} B(r/(2m),1/2).
$$

Let U_N=(Z/NZ)^×. Let [a]_N denote the least nonnegative residue. Define the binary matrix S, with rows t∈U_N and columns 1≤r<m, by S(t,r)=1 when [tr]_N<m and S(t,r)=0 otherwise. No entry involves a residue zero or m. Put H=2S−1, so its entries are ±1 and H(−t,r)=−H(t,r). In M021, equality of columns classifies algebraic-linear proportionality of these periods. Here, integer combinations of columns classify a sufficient condition for multiplicative algebraic relations.

Use Qbar for the algebraic numbers, φ_E for Euler's totient, and φ=(1+√5)/2 for the golden ratio. The symbol I always denotes the complete positive integral, not its incomplete phase function.

## 2. Theorem 1 — Exact signature matrix rank

$$
\boxed{\operatorname{rank}_{\mathbb Q}S=\operatorname{rank}_{\mathbb Q}H=\phi_E(2m)/2.}
$$

Proof. Let W be the complex span of the columns H_r, considered as functions on U_N. Each is odd under t↦−t. Multiplication of the argument by any unit sends a column to another column or its negative: reduce ur modulo N, and replace an upper-half label a by N−a with reversed sign. Hence W is invariant under the regular action of U_N. It suffices to prove that every odd character occurs in W; the space of odd functions on U_N has dimension φ_E(N)/2, with one copy of each odd character.

Let χ be any odd character on U_N. Let χ_0 be its primitive inducing character of conductor f dividing N. Then f>2. The label r=N/f is an allowed positive index, and H_r is the pullback of the sign function which equals +1 on residues 0<a<f/2 and −1 on f/2<a<f. Reduction U_N→U_f is surjective with constant fiber size, so the character coefficient of H_r at χ is nonzero exactly when the corresponding sign sum for χ_0 (or its conjugate) is nonzero.

Write T=Σ_(a=1)^(f−1) aχ_0(a), where the character vanishes off the units. The classical formula L(0,χ_0)=−T/f and the functional equation, together with Dirichlet's nonvanishing L(1,conjugate χ_0)≠0, give T≠0 for a primitive odd character.

If f is odd, multiplication by 2 permutes its units. Writing A=Σ_(0<a<f/2)χ_0(a), the upper-half sum is −A by oddness. Compute

    χ_0(2)^−1 T = Σ_a [2a]_f χ_0(a)
                  = 2T + f A.

Thus fA=(χ_0(2)^−1−2)T≠0, since χ_0(2) is a root of unity. The sign sum is 2A≠0.

If f is even, primitivity requires 4|f: when f is twice an odd integer the reduction map on units is an isomorphism to the units of the odd factor. For 4|f the kernel of U_f→U_(f/2) is {1,1+f/2}. Primitivity implies χ_0(1+f/2)=−1. For every lower-half unit a, its upper-half partner a+f/2 equals a(1+f/2) modulo f, since a is odd. Their contributions to T sum to −(f/2)χ_0(a). Hence T=−(f/2)A, again giving a nonzero sign sum.

Every odd character therefore has a nonzero projection of a column. Since the character eigenspaces of the regular representation are one-dimensional, invariance and character averaging imply W is the entire odd space. This proves the rank of H over C, and over Q because its entries are rational.

Finally the row indexed by 1 is the all-ones row in both H and S. Also H(t,·)=2S(t,·)−S(1,·), and S(t,·)=(H(t,·)+H(1,·))/2. Their rational row spaces are equal. QED.

This proof uses classical character theory and Dirichlet L-value nonvanishing. It establishes the rank at every integer m, not just those tested.

## 3. Theorem 2 — A saturated lattice of algebraic period products

Define K_m={n∈Z^(m−1): S n=0}. Then

$$
\boxed{n\in K_m\ \Longrightarrow\ \prod_{r=1}^{m-1}I_{m,r}^{n_r}\in\overline{\mathbb Q}^{\times}.}
$$

The lattice K_m is saturated and has rank m−1−φ_E(2m)/2.

Proof. Write each beta value B(a,1/2)=Γ(a)Γ(1/2)/Γ(a+1/2), a=r/N. Its gamma exponent vector has fractional-part sum at a unit t equal to

$$
\{tr/N\}+1/2-\{t(r+m)/N\}=1-S(t,r).
$$

Here braces indicate the fractional part. Since S(1,r)=1, the condition Sn=0 implies Σ_r n_r=0. The combined gamma exponent vector for the monomial consequently has fractional-part sum zero at every unit t. The established Koblitz–Ogus criterion states that a rational gamma exponent vector whose fractional-part sum is constant k has gamma product equal to π^k times a nonzero algebraic number. Applying it with k=0 proves the assertion. The rational normalization factors (2m)^−n_r do not affect algebraicity.

Rank follows from Theorem 1 and rank-nullity. Saturation follows because if k n lies in the kernel for a nonzero integer k, then kSn=0 in the torsion-free group Z^φ_E(N), so Sn=0. QED.

One can compute a full integer basis using Smith or Hermite normal form with unimodular transformations. A rational nullspace basis cleared of denominators gives independent relations, but need not give a full lattice basis without saturation. We do not assume those procedures yield explicit numerical algebraic multipliers: the Koblitz–Ogus theorem establishes their algebraicity.

### Conditional converse and scope

Under the Rohrlich conjecture in its fractional-part formulation, the Koblitz–Ogus condition is also necessary for a rational gamma monomial to belong to a rational power of π times the algebraic numbers. For an algebraic monomial in these I values, the fractional-part sum must therefore be constant. At t=1 it is zero, so the constant is zero. At t=−1 it is Σ_r n_r. Thus Σ_r n_r=0 and Sn=0. Under this premise K_m is the entire lattice of algebraic period monomials.

Unconditionally, the multiplicative group generated by the I values modulo algebraic factors has rank at most φ_E(2m)/2. Equality is conditional in this argument. This is not numerical algebraic independence of any basis. The stronger Rohrlich–Lang polynomial conjecture is not needed for this conditional monomial classification, and neither conjecture is proved here.

## 4. Theorem 3 — Explicit odd-multiplier distribution

Let d=2k+1 be any odd positive integer, m≥2, 1≤r<m, and M=dm. Then

$$
\boxed{
\frac{\prod_{j=0}^{k}I_{M,r+2mj}}
{\prod_{j=k+1}^{2k}I_{M,r+2mj-M}}
=\sqrt d\,I_{M,dr}.
}
$$

All indicated channels lie strictly between zero and M. Empty products are one, making d=1 tautological.

Proof. Let a=r/(2m)∈(0,1/2), b_j=(a+j)/d and B(b)=B(b,1/2). Gauss's multiplication theorem applied to the numerator and denominator gamma factors yields

$$
\prod_{j=0}^{d-1}B(b_j)
=\pi^{d/2} d^{d/2}\frac{\Gamma(a)}{\Gamma(a+d/2)}
=\frac{\pi^k d^{k+1/2}B(a)}
{\prod_{l=0}^{k-1}(a+1/2+l)}.
$$

For j≤k the b_j are lower-half arguments. For j≥k+1 they are upper-half arguments, and c_j=b_j−1/2=(a+j−d/2)/d lies in (0,1/2). Gamma recurrence gives the exact folding identity B(c) B(c+1/2)=π/c. Therefore the product of upper-half B(b_j) equals

$$
\frac{\pi^k d^k}{\prod_{l=0}^{k-1}(a+1/2+l)}
\left(\prod_{j=k+1}^{2k}B(c_j)\right)^{-1}.
$$

Substitution and cancellation give the lower-half product divided by the folded product as √d B(a). Since the net number of beta factors on each side is one, dividing by 2M gives precisely the displayed formula. QED.

This is an explicit derivation using classical gamma multiplication and recurrence. Unlike the sufficient algebraicity criterion, it computes the positive algebraic multiplier itself. In cross-level notation the right side is I_(m,r)/√d, since I_(m,r)=d I_(dm,dr).

### Integer-signature certificate for the distribution

The exponent vector in this identity lies in K_M. One can see this directly from the gamma fractional parts. For t a unit modulo 2M, t is coprime to d and odd. The residues of t(r+2mj) modulo 2M form a full coset modulo 2m, with precisely d members. If tr modulo 2m is in its lower half, exactly k+1 of these members lie in the lower half modulo 2M; otherwise exactly k lie there. The sum of their signed half indicators is consequently H_m(t,r). Folding the upper arguments by subtracting M negates the signed indicator (t is odd), and the label dr has indicator H_m(t,r). This proves the signed relation. The net exponent sum after subtracting the right side is zero, so it is also a binary signature relation.

## 5. Examples: beyond linear proportionality

At m=15, the d=3 construction from base index 5 and r=1 gives

$$
I_{15,1} I_{15,11}=\sqrt3\, I_{15,6} I_{15,3}.
$$

The four indices are in distinct signature classes. Thus the identity relates four channels that are linearly independent over Qbar, by M021; it is not just a product of pairwise proportionalities.

At M=25, use d=5, base m=5 and r=1:

$$
\boxed{I_{25,1}I_{25,11}I_{25,21}
=(2\phi-1) I_{25,6}I_{25,16}I_{25,5}.}
$$

The six channels belong to distinct signature classes. The coefficient √5=2φ−1 is exactly golden. These are products of transcendental period measurements with an algebraic ratio, not algebraic measurements themselves.

The following comparison uses M021's signature-class count (linear rank), Theorem 1's signature-matrix rank, and the proven kernel dimension. The last column counts independent exponent vectors, not independent polynomial relations in an ideal.

| m | linear rank | signature rank | proven exponent-kernel rank |
|---:|---:|---:|---:|
| 5 | 2 | 2 | 2 |
| 6 | 2 | 2 | 3 |
| 9 | 4 | 3 | 5 |
| 15 | 7 | 4 | 10 |
| 25 | 12 | 10 | 14 |
| 30 | 11 | 8 | 21 |
| 60 | 25 | 16 | 43 |
| 105 | 52 | 24 | 80 |
| 120 | 55 | 32 | 87 |

In particular, linear rank and signature matrix rank are different invariants. The latter controls a guaranteed lattice of multiplicative relations; it must not be called the proven transcendence degree.

## 6. Reproducibility and fresh verification

The following Python 3 program was executed on 15 December 2026. It uses modular elimination at the prime 1000003 to certify a nonzero maximal minor of H for each tested m: combined with the odd-row upper bound, this proves the rational rank in each finite test case. It checks the fractional-part identity and odd-multiplier residue certificates exactly using integer arithmetic. The mpmath comparison is a separate numerical diagnostic.

~~~python
from math import gcd
from collections import Counter
from mpmath import mp

def rankmod(A,p=1000003):
    A=[row[:] for row in A]; k=0
    for j in range(len(A[0])):
        i=next((i for i in range(k,len(A)) if A[i][j]%p),None)
        if i is None: continue
        A[i],A[k]=A[k],A[i]
        c=pow(A[k][j],-1,p)
        A[k]=[v*c%p for v in A[k]]
        for i in range(k+1,len(A)):
            c=A[i][j]
            if c:A[i]=[(a-c*b)%p for a,b in zip(A[i],A[k])]
        k+=1
        if k==len(A):break
    return k

def units(N):return [t for t in range(1,N) if gcd(t,N)==1]
def sig(m,r,U):return tuple(int((t*r)%(2*m)<m) for t in U)

counts=Counter(); examples={}
for m in range(2,121):
    U=units(2*m); W=[t for t in U if t<m]
    A=[[int((t*r)%(2*m)<m)*2-1 for r in range(1,m)] for t in W]
    assert rankmod(A)==len(W)
    cols={sig(m,r,U) for r in range(1,m)}
    counts['rank_certificates']+=1
    if m in (5,6,9,15,25,30,60,105,120):
        examples[m]=(len(cols),len(W),m-1-len(W))
    for r in range(1,m):
        for t in U:
            w=(t*r)%(2*m)+m-(t*(r+m))%(2*m)
            assert w==2*m*(1-int((t*r)%(2*m)<m))
            counts['fractional_checks']+=1
mp.dps=65; maxerr=mp.mpf(0)
for m in range(2,19):
    for d in (3,5,7,9,11):
        M=d*m;k=d//2; U=units(2*M)
        for r in range(1,m):
            plus=[r+2*m*j for j in range(k+1)]
            minus=[r+2*m*j-M for j in range(k+1,d)]+[d*r]
            for t in U:
                assert sum((t*a)%(2*M)<M for a in plus)==sum(
                    (t*a)%(2*M)<M for a in minus)
                counts['distribution_residues']+=1
            def B(a):return mp.beta(mp.mpf(a)/(2*M),mp.mpf('.5'))
            ratio=mp.fprod(B(a) for a in plus)/mp.fprod(B(a) for a in minus)
            err=abs(ratio/mp.sqrt(d)-1)
            assert err<mp.mpf('1e-60')
            maxerr=max(maxerr,err)
            counts['numeric_products']+=1
print(counts,examples,mp.nstr(maxerr,8))
~~~

Executed output:

    Counter({'fractional_checks': 463870, 'distribution_residues': 46244,
             'numeric_products': 765, 'rank_certificates': 119})
    {5: (2,2,2), 6: (2,2,3), 9: (4,3,5), 15: (7,4,10),
     25: (12,10,14), 30: (11,8,21), 60: (25,16,43),
     105: (52,24,80), 120: (55,32,87)}
    7.1216758e-66

All executed assertions passed. The numerical residual is not a certified interval error bound. The count of fractional-part and distribution residue checks is a count of integer equalities, not independent transcendence results. The general rank, lattice and product identities follow from the proofs.

## 7. Sources and limits

* NIST Digital Library of Mathematical Functions, §5.5, https://dlmf.nist.gov/5.5 . Gamma recurrence and Gauss multiplication formula.
* Koblitz and Ogus, Algebraicity of some products of values of the gamma function, appendix to P. Deligne, Valeurs de fonctions L et périodes d'intégrales (1979). For a statement of the criterion and the conjectural converse, see A. Barquero-Sanchez and R. Masri, The Chowla-Selberg formula for abelian CM fields and Faltings heights, §12, Theorem 12.1 and Conjecture 12.2, accessible at https://studylib.net/doc/10413800/the-chowla-selberg-formula-for-abelian-cm-fields-and-falt- . The sufficient criterion and conjectural converse are explicitly distinguished.
* NIST DLMF §25.15, https://dlmf.nist.gov/25.15 , and §24.16, https://dlmf.nist.gov/24.16 . Dirichlet L-functions, functional equation and generalized Bernoulli values. The nonvanishing of L(1,χ) for nonprincipal characters is classical.
* Prime Framework M020 and M021, https://github.com/KromeMint/Published-For-Public-Review . Comparative period notation and preceding linear relation classification.

The character proof, gamma identities and sufficient algebraicity theorem draw on established number theory. Originality of the specialized rank and distribution presentation relative to the broader gamma-distribution literature is unconfirmed; the literature search was targeted rather than exhaustive. The manuscript does not assert the Rohrlich conjecture, the Rohrlich–Lang conjecture, numerical algebraic independence of periods, or independence of e and π. It supplies no physical IAM implementation or hardware benchmark.

Standalone AI-assisted mathematical preprint, not peer reviewed.

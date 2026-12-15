# Equianharmonic quotient and uniform golden nonclosure in the threefold hierarchy

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M018 · 15 December 2026 · Version 1.0

## Abstract

We extend the uniform golden-radical nonclosure theorem of M014 and M017 from the even members of the curves C_m: w²=1−x^(2m) to every member with index divisible by three, including infinitely many odd indices. The new quotient is the equianharmonic elliptic curve E: v²=u³+1. Compatible embeddings of the golden radical tower at 11 and 29 imply that E acquires no new real torsion, even after the additional multiquadratic layer of M014: its torsion group is exactly cyclic of order six. The positive interior radial arc maps between consecutive torsion points, proving that every interior golden point and every difference of distinct such points has infinite Jacobian order. Its distinguished elliptic differential has transcendental normalized phase. Combining this with the lemniscatic result covers all indices divisible by two or three; indices coprime to six remain unclassified. Fresh exact computation verifies 1,044 finite-field points and 130 compatible radical residues. Classical elliptic arithmetic and transcendence theorems are credited; the specific uniform golden-tower application is submitted for review.

## 1. Golden tower and local embeddings

Put h=φ−1=φ⁻¹, a_n=h^(1/2^n) (positive real roots), and K_n=Q(a_n). Define K=union K_n and F=K(√b : b∈K, b>0). This is precisely the one additional multiquadratic layer of M014, not the full real radical closure.

The polynomial h²+h−1 vanishes and the absolute norm of h is −1. Inductively the absolute norm of a_n remains −1: a_n is not a square in K_n since the norm of a square is a rational square, the next quadratic extension has relative norm −a_n, and [K_n:Q] is even. Thus [K_n:Q]=2^(n+1).

The roots h=3 modulo 11 and h=23 modulo 29 are simple roots of H²+H−1. Their multiplicative orders are respectively 5 and 7. Since squaring is bijective in an odd-order cyclic group, choose at each level the unique square root of the current residue within the same subgroup. Hensel lifting gives compatible embeddings of every K_n, hence K, into Q_11 and Q_29. The real sign selection is not required to be preserved by these local embeddings. The residue cycles are (3,5,4,9) at 11 and (23,20,7) at 29.

Any point defined over F has coordinates in some finite extension M=K_n(√b_1,...,√b_s), with all b_i in K_n. Under either local embedding the resulting local extension embeds in a compositum of quadratic extensions of Q_p. Its residue degree is at most two: the local multiquadratic Galois group has exponent two and its residue quotient is cyclic. Consequently the relevant residue field lies inside F_(p²). This bound would not justify allowing arbitrarily many sequential radical layers.

## 2. Theorem 1 — Uniform equianharmonic torsion

Let E be the elliptic curve v²=u³+1, with the usual identity O at infinity. Its discriminant is −432, so 11 and 29 are good reduction primes.

Both primes are congruent to two modulo three. The cube map on F_p is bijective; hence counting solutions by summing the quadratic character of u³+1 gives #E(F_p)=p+1. The Frobenius endomorphism has characteristic polynomial T²+p, and therefore Fr²=[−p]. All points over F_(p²) are annihilated by p+1. The exact exponents are 12 and 30 at 11 and 29 respectively; these are independently confirmed by the enumeration in section 6. Only the upper bounds are needed for the proof.

Suppose P∈E(F) is a torsion point of order N. The standard good-reduction injection on prime-to-residue-characteristic torsion implies that the prime-to-11 part of N divides 12, and the prime-to-29 part divides 30. The first excludes a factor of 29 and the second excludes a factor of 11. Hence N divides gcd(12,30)=6.

The six rational points

    O, (-1,0), (0,±1), (2,±3)

are a cyclic group of order six. Indeed the tangent slope at (2,3) is 2, giving twice that point as (0,1); the latter has order three by its horizontal tangent. Adding (2,3) to (0,1) gives (-1,0), of order two. Thus (2,3) has order six. The real elliptic curve is connected (its cubic has precisely one real root). As a compact connected real one-dimensional Lie group it is isomorphic to R/Z and has exactly six points annihilated by six. All six are already listed. Since F is real, it follows that

$$
\boxed{E(F)_{\rm tors}=E(\mathbb Q)_{\rm tors}\cong C_6.}
$$

This is a uniform field theorem, not an extrapolation from finite radical levels.

## 3. Theorem 2 — Golden nonclosure for every threefold member

Let m=3k with k≥1 and define the smooth projective curve C_m by w²=1−x^(2m). The affine formula

$$
f:C_m\longrightarrow E,\qquad (x,w)\longmapsto (-x^{2k},w)
$$

preserves the defining equation and extends to a nonconstant morphism of smooth projective curves. Let B=(1,0) and P_x=(x,√(1−x^(2m))) on its positive real radial branch.

For x∈K with 0<x<1, both coordinates of P_x belong to F. Its image Q_x has -1<u<0 and v>0, so it is not among the six torsion points classified above. The image of B is (-1,0), which is torsion. Pushforward of divisors induces a group homomorphism from the Jacobian of C_m to E; the image of [P_x−B] is Q_x−(-1,0), which is non-torsion. Thus

$$
\boxed{[P_x-B]\text{ has infinite order whenever }3\mid m.}
$$

For genus greater than one the order is an order in the Jacobian, not an elliptic group law on curve points.

The image of P_0=(0,1) has order three. On the real group the open arc -1<u<0, v>0 lies between the consecutive six-torsion points (0,1) and (-1,0). It contains no other six-torsion point, and has length one sixth of the full period when measured with the invariant differential (up to orientation): under the real Lie group identification, the six torsion points are equally spaced. The difference of two distinct points of that open arc therefore has a nonzero phase of absolute value strictly less than one sixth of a turn. Since both points and their difference belong to E(F), their difference cannot be torsion. The function x↦−x^(2k) is injective on the positive radial interval, so the same argument applied to pushforward proves

$$
\boxed{[P_x-P_z]\text{ has infinite order for distinct }x,z\in K\cap(0,1).}
$$

This uses only the single additional multiquadratic layer, and applies at every finite golden radical depth.

## 4. Theorem 3 — The normalized equianharmonic phase

Use the differential du/(2v) on E. Under f it pulls back to

$$
f^*\frac{du}{2v}=-k\,\frac{x^{2k-1}dx}{w}.
$$

Put A(x)=∫_0^x t^(2k−1)dt/√(1−t^(6k)) and L=A(1). The real integral along the image arc has magnitude kA(x). By the consecutive-torsion argument the primitive positive real period of the differential is 6kL. Hence the normalized oriented phase measured from (0,1) toward (-1,0) is

$$
\boxed{\rho_{3k}(x)=\frac{A(x)}{6L}
=\frac{\int_0^{x^{2k}}du/\sqrt{1-u^3}}{6\int_0^1du/\sqrt{1-u^3}}.}
$$

Both equalities follow by the substitution u=t^(2k). The phase lies in (0,1/6) for interior radial points.

For x∈K∩(0,1), this phase is irrational by non-torsion of the point relative to (0,1); changing the origin by that rational torsion point does not affect non-torsion. By the established Schneider ratio theorem, an algebraic ratio of an elliptic logarithm of an algebraic point to a nonzero period must belong to the elliptic endomorphism field. In characteristic zero this field is Q or imaginary quadratic; here it is Q(√−3) from the automorphism u↦ζ_3 u. Its real elements are rational. Thus ρ_(3k)(x) is transcendental. The same theorem applied to the logarithm of Q_x−Q_z establishes transcendence of every nonzero pairwise phase difference.

These conclusions are about individual normalized numerical values, not joint algebraic independence. The complete integral L is transcendental by the classical nonzero elliptic period theorem, or by M017.

## 5. Coverage and the remaining frontier

M017 establishes the corresponding nonclosure for even m using the quotient (x,w)↦(x^(m/2),w) to the lemniscatic quartic. The present theorem extends the classification to all m with gcd(m,6)>1. For indices divisible by six both quotient certificates apply; the associated differentials have indices m/2−1 and 2m/3−1 respectively in the basis x^j dx/w, and are distinct.

The first unresolved curve indices are 5, 7, 11, 13, 17, 19, 23, 25. Nothing in the proof establishes closure or nonclosure there. In particular the two available elliptic quotient constructions do not imply that arbitrary higher-genus Jacobians have elliptic factors. The uniform torsion result is specific to the stated golden field and E; the full real radical field is outside its scope.

## 6. Fresh exact computational certificate

The following Python 3 standard-library script was executed on 15 December 2026. It uses F_(p²) represented by pairs a+bt with t²=2, a nonsquare at both primes. It enumerates every point and its exact order by successive additions, independently of the Frobenius argument.

~~~python
from collections import Counter

def audit(p,h,order):
    d=next(k for k in range(2,p) if pow(k,(p-1)//2,p)==p-1)
    z=(0,0); one=(1,0)
    def add(a,b):return ((a[0]+b[0])%p,(a[1]+b[1])%p)
    def neg(a):return (-a[0]%p,-a[1]%p)
    def sub(a,b):return add(a,neg(b))
    def mul(a,b):return ((a[0]*b[0]+d*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
    def sc(a,k):return (k*a[0]%p,k*a[1]%p)
    def div(a,b):return sc(mul(a,(b[0],-b[1]%p)),pow((b[0]**2-d*b[1]**2)%p,-1,p))
    def ec(P,Q):
        if P is None:return Q
        if Q is None:return P
        x,y=P;u,v=Q
        if x==u and add(y,v)==z:return None
        s=div(sc(mul(x,x),3),sc(y,2)) if x==u else div(sub(v,y),sub(u,x))
        w=sub(sub(mul(s,s),x),u)
        return w,sub(mul(s,sub(x,w)),y)
    field=[(a,b) for a in range(p) for b in range(p)]
    squares={}
    for v in field:squares.setdefault(mul(v,v),[]).append(v)
    pts=[None]+[(u,v) for u in field for v in squares.get(add(mul(mul(u,u),u),one),[])]
    hist=Counter()
    for P in pts:
        Q=None
        for n in range(1,p+2):
            Q=ec(Q,P)
            if Q is None:break
        assert Q is None and (p+1)%n==0
        hist[n]+=1
    assert len(pts)==(p+1)**2 and max(hist)==p+1
    assert (h*h+h-1)%p==0 and pow(h,order,p)==1 and all(pow(h,k,p)!=1 for k in range(1,order))
    a=h; seq=[]
    for j in range(65):
        assert pow(a,2**j,p)==h
        seq.append(a)
        a=pow(a,pow(2,-1,order),p)
    print(p,d,len(pts),sorted(hist.items()),seq[:10])
    return len(pts)
assert audit(11,3,5)+audit(29,23,7)==1044
~~~

Executed output:

    11 2 144 [(1, 1), (2, 3), (3, 8), (4, 12), (6, 24), (12, 96)] [3, 5, 4, 9, 3, 5, 4, 9, 3, 5]
    29 2 900 [(1, 1), (2, 3), (3, 8), (5, 24), (6, 24), (10, 72), (15, 192), (30, 576)] [23, 20, 7, 23, 20, 7, 23, 20, 7, 23]

All assertions passed. The finite group orders and radical residues are computational checks; the infinite tower, Jacobian non-torsion, and transcendence statements follow from the proofs and cited theorems. No numerical period values or hardware benchmarks were obtained.

## 7. References and review boundaries

* Andrew Snowden, Math 679, Lecture 8: Elliptic curves over DVRs, https://public.websites.umich.edu/asnowden/teaching/2013/679/L08.html . Good reduction and prime-to-p torsion injection over local fields.
* Joseph H. Silverman, The Arithmetic of Elliptic Curves, chapters V and VII. Frobenius and reduction of torsion.
* Michel Waldschmidt, Elliptic Functions and Transcendence, Surveys in Number Theory (2008); related survey Transcendence of Periods, https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/TranscendencePeriods.pdf . Classical Schneider elliptic integral and ratio results.
* Prime Framework M014, A Uniform Lemniscatic Closure Obstruction over the Golden Radical Tower, and M017, Higher-Genus Finite Returns, Golden Nonclosure and Transcendental Period Channels. https://github.com/KromeMint/Published-For-Public-Review .

The standard elliptic quotient, reduction theorem, real Lie group theory, and transcendence theorems are established mathematics. The proposed contribution is their uniform application to the specified golden radical tower and the threefold comparative hierarchy, complementing M017. A preliminary literature search checked the underlying reduction and period results; priority of the golden specialization is not established. This standalone AI-assisted mathematical preprint is not peer reviewed and makes no physical implementation or hardware performance claim.

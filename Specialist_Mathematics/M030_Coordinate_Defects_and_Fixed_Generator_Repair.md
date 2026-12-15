# Coordinate defects and fixed-generator repair of comparative odd minors

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M030 · 15 December 2026 · Version 1.0

## Abstract

M029 observed unit determinants for the natural elementary-first binary pivot order at eighteen tested levels. We disprove its possible universal extension: at m=156 the selected minor has determinant -3. In 209 distinct audited indices (all 2 through 200, plus ten larger indices), six have nonunit odd determinants. All six defective minors nevertheless select an integral basis of the entire saturated comparative kernel; the defect lies solely in the coordinate projection. We prove the exact factorization of every nonsingular maximal minor into coordinate and generator indices, give a dual signature-lattice description of the coordinate defect, and derive a fixed-generator repair rule and a one-row exchange criterion. Five defective minors admit a single row replacement yielding determinant of absolute value one; the remaining case m=770 admits a two-determinant Bezout repair retaining all selected generators. This is a corrective and constructive extension of M029, based on classical lattice-index and determinantal-divisor identities. Universal primitivity of the natural selected columns remains unproved.

## 1. Setup and scope

Let h=floor(m/2). In the complementary-folded coordinates E'=Z^h, let S be the binary half-residue signature matrix from M021–M029. Put K=ker_Z S. Write A for the folded odd-prime distribution generators and V for the signed-cube representatives of the even prime subsets constructed in M028. Set B=[A V] with elementary columns first, as in M029. The preceding proofs give im_Z B=K, a saturated free lattice of rank r=h-totient(2m)/2. The relation A C=2V provides doubled elementary certificates. These are dependencies, not re-proved here.

The natural selection rule is exactly that of M029: scan columns in their existing order, take the first available nonzero pivot row in the current row order over F_2, swap it into the pivot position, and eliminate below. Let R and J denote the ordered original row and column labels retained. Then M=B[R,J] has rank r and odd determinant. If r=0 its empty determinant is one. M029 did not assert that this determinant is always a unit; the present work tests and resolves that proposed extension.

## 2. Theorem 1 — Two independent index defects

For any nonsingular r-by-r minor M=B[R,J], write L=im_Z B[:,J], and let pi_R be projection onto the ordered R coordinates. Define the generator defect g=[K:L] and the coordinate defect c=[Z^r:pi_R(K)]. Then

    |det M|=c g.

Proof. Projection pi_R restricts to an injective map on the rational span of K because the selected minor is nonsingular and has full rank. In particular pi_R is an isomorphism of K onto its image and of L onto M Z^r. Hence [pi_R(K):pi_R(L)]=[K:L]. Multiplication of the two indices in the chain pi_R(L) subset pi_R(K) subset Z^r proves the identity. More precisely the finite groups fit in the exact sequence

    0 -> K/L -> Z^r/M Z^r -> Z^r/pi_R(K) -> 0.

No canonical splitting of this extension is asserted. QED.

Since K is saturated in Z^h, L has saturation K. The classical determinantal-divisor theorem gives g as the gcd of all maximal minors of B[:,J]. Likewise c is the gcd of all maximal minors of B[R,:], since that matrix generates pi_R(K) of full rank r in Z^r. Equivalently each is the product of the nonzero Smith factors of the corresponding rectangular matrix. These statements separate an insufficient generator selection from an insufficient coordinate selection. A nonunit determinant by itself does not distinguish them.

The determinant is a unit if and only if both indices equal one. For an odd determinant both indices are odd.

## 3. Theorem 2 — Dual signature description

Let T be the complement of R among the h coordinates, and let S_T be the corresponding column restriction. Put Q=im_Z S. There is a canonical isomorphism

    Z^r/pi_R(K) ≅ Q/im_Z S_T.

Proof. Define Z^r -> Q/im S_T by x -> S_R x modulo im S_T. It is surjective because every element of Q is S_R x+S_T y. The kernel consists exactly of x for which S_R x=-S_T y for some integer y, which is precisely the condition that x extends to an integral vector in K. This kernel is pi_R(K). The first isomorphism theorem proves the assertion. The group is finite by the nonsingularity of M. QED.

Consequently a coordinate projection is integral and bijective on K exactly when the omitted signature columns generate the entire signature image lattice. This criterion involves integer span, not merely rational span or linear independence modulo two. It is dual to the selected-generator criterion. The formula concerns the image of the signature matrix, not its whole ambient target, which can have much higher dimension.

## 4. Theorem 3 — Fixed-generator repair

Suppose g=1, so L=K and the selected columns already constitute an integer basis. Then all necessary determinant repairs can retain J. For each prime p dividing |det M|, B[:,J] has full column rank modulo p, since K is saturated and the selected columns are a basis. Select r independent rows modulo p to obtain another minor M_p with determinant not divisible by p. The gcd of the original determinant and all these repair determinants is one. The extended Euclidean algorithm supplies integer coefficients whose weighted determinant sum equals one. As in M029, the corresponding adjugate witnesses combine to an exact integer coefficient vector for every k in K, with only the selected generator columns used. This is a finite construction; it does not assert that factoring the initial determinant is inexpensive.

Conversely if g>1, every maximal minor retaining J is divisible by g, so no Bezout combination of such determinants can equal one. Changing only rows cannot repair an insufficient generator family. The symmetric statement holds for retaining R if c>1.

A simple local criterion can avoid the multi-minor repair. Write Lmat=B[:,J] and H=Lmat adj(M). If row position j of R is replaced by an unused original row i, with all other row positions fixed, the new determinant is exactly H[i,j]. This follows by cofactor expansion in the replaced row, or by multiplying by M inverse over Q. Thus a one-row unit repair exists exactly when some such entry equals +1 or -1. This criterion tests single exchanges only. Its failure does not imply that no unit minor exists after multiple row changes.

## 5. Exact counterexamples and audit

On 15 December 2026 the M029 Python implementation of B (including signed cube and doubled-certificate checks) was reused unchanged. A packed-binary implementation of the same row pivot rule and SymPy DomainMatrix exact determinant were used to audit every index 2 through 200 and the ten additional indices 210,231,270,330,385,420,462,510,630,770. Four levels were tested twice across batches; the following counts refer to distinct indices. Among 209 distinct indices, 203 have unit determinant, including 52 rank-zero cases with empty determinant. Of 157 positive-rank cases, 151 have unit determinant. Six have nonunit odd determinants. The smallest failure in the consecutive range is m=156.

For reproducibility, at m=156, B has shape 78 by 65, with 62 elementary columns and three obstruction columns. The pivot lists, one-based and in their actual order, are

    R=(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,29,27,26,30,32)
    J=(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,52,54,63,64,65).

Its exact determinant is -3. Replacing original row 1 with row 31 at the same position gives determinant -1, retaining every generator.

The following independent Smith audits compute both indices of Theorem 1 for every defective case. All six selected-column matrices have only unit nonzero Smith factors. All six selected-row matrices have one nonunit Smith factor, equal to the coordinate defect. The last columns give exact single-exchange results, calculated using H and independently recomputed determinants. The row indices are one-based.

| m | r | det M | c | g | old row -> new row | repaired determinant |
|---:|---:|---:|---:|---:|---|---:|
| 156 | 30 | -3 | 3 | 1 | 1 -> 31 | -1 |
| 330 | 85 | -3 | 3 | 1 | 25 -> 87 | 1 |
| 385 | 72 | -3 | 3 | 1 | 1 -> 74 | 1 |
| 420 | 114 | -7 | 7 | 1 | 41 -> 109 | 1 |
| 510 | 127 | -3 | 3 | 1 | 129 -> 135 | -1 |
| 770 | 145 | 15 | 15 | 1 | none in one exchange | — |

For m=770, the original determinant is 15. Keeping J, modular row selection at primes three and five produces determinants 5 and 6 respectively. Thus 6-5=1 is an exact Bezout repair with just those two row minors and no change of generators. All these determinants were calculated over the integers; no floating-point approximations were used. This audit checks determinants, index identities, and row repairs, not new random full reconstruction queries. It does not prove that every natural selected column family is primitive at untested indices, or that every index admits an unmodified unit minor.

## 6. Reproduction

The following audit core uses the existing M029 functions matrix(m), minor(B,p), and the same cube and elementary-generator order. The companion scripts m030_audit.py and m030_fixed_columns.py accompany the chat report; the former reuses the definitions in m029_audit.py, and both run under Python 3 with SymPy. The determinant and Smith computations are exact. The actual audit used packed binary pivot rows to speed up minor(B,2); the pivot labels are identical by construction.

~~~python
from math import prod, gcd
from sympy import ZZ, factorint, totient
from sympy.polys.matrices import DomainMatrix
from sympy.matrices.normalforms import smith_normal_form

def maximal_index(X):
    D=smith_normal_form(X,domain=ZZ)
    return prod(abs(int(D[i,i])) for i in range(min(D.shape)) if D[i,i])

def det(X):
    return int(DomainMatrix.from_Matrix(X).det())

for m in list(range(2,201))+[210,231,270,330,385,420,462,510,630,770]:
    B,s,certs=matrix(m)
    R,J=minor(B,2)
    r=m//2-int(totient(2*m))//2
    assert len(R)==r and set(range(s,B.cols))<=set(J)
    M=B.extract(R,J)
    d=det(M) if r else 1
    assert d%2
    if abs(d)==1:continue
    L=B[:,J]
    g=maximal_index(L)
    c=maximal_index(B[R,:])
    assert c*g==abs(d)
    print(m,r,d,c,g)
    if g==1:
        ds=[d]
        for p in factorint(abs(d)):
            R1,J1=minor(L,p)
            assert len(R1)==r and J1==list(range(r))
            d1=det(L[R1,:]);assert d1%p
            ds.append(d1)
        assert gcd(*ds)==1
        N,den=DomainMatrix.from_Matrix(M).inv_den()
        H=(L*N.to_Matrix())*d/den
        assert all(x.q==1 for x in H)
        hits=[(i,j,int(H[i,j])) for i in sorted(set(range(B.rows))-set(R))
              for j in range(r) if abs(H[i,j])==1]
        if hits:
            i,j,dnew=hits[0]; rr=R[:];rr[j]=i
            assert det(L[rr,:])==dnew
~~~

The script above summarizes the actually completed determinant, Smith and exchange audits. No hardware timing or speedup benchmark was performed. The dual signature description is proved symbolically, not separately Smith-tested on all signature matrices.

## 7. References and boundaries

* Prime Framework M028, Signed Distribution Cubes and Search-Free Lifts for Every Even Prime Subset, blob 73b42a068fc9144d3ed041eb126e4365f002cf72; M029, Odd-Minor Readout and Exact Comparative Reduction, blob b0beacf67bd73cf5e1d256bdcef6d1d3af28ad96. https://github.com/KromeMint/Published-For-Public-Review .
* FLINT documentation, Hermite and Smith normal forms, https://flintlib.org/doc/algorithms/linear-algebra/hermite-smith.html . Classical determinantal-divisor invariance and Smith form. The proofs here use the ordinary lattice-index interpretation, not a new Smith theorem.

The determinant counterexample is specific to the fixed comparative matrix and pivot order. The defect factorization, signature quotient and fixed-generator repair are elementary lattice arguments specialized to this construction. Priority for their application here is unconfirmed; no exhaustive literature search was made. The universal unit-minor hypothesis is false for this ordering. Universal generator primitivity, existence of a unit minor under some other order, and optimal repairs remain open in this investigation. No new transcendence result, physical claim or hardware benchmark is asserted.

Standalone AI-assisted mathematical preprint, not peer reviewed.

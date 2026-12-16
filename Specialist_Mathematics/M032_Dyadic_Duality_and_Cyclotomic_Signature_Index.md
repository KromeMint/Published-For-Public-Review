# Dyadic duality and the cyclotomic signature index

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**
Specialist mathematics preprint M032 · 15 December 2026 · Version 1.0

## Abstract

We construct a direct dual transform between the half-residue comparative signature and the centered first-Bernoulli residue function for every odd curve index m. The transform is a difference of twice the identity and a signed permutation induced by multiplication by two. Its inverse is a finite weighted sum along the signed doubling cycle, with a single exact scalar denominator. The determinant of this transform is computed from the order of two modulo m up to sign. For a prime index p, we derive the exact index of the binary signature image in its natural independent-row ambient lattice in terms of the classical relative class number of Q(zeta_p) and the signed doubling order. This recovers a determinant of Demjanenko type, with substantial established precedents. It is not a new class-number theorem. Exact tests verify 100 odd levels, 20,400 residue and inverse identities, 100 signed cycle determinants and 25 prime determinant cases. This duality addresses the signature image, not the outstanding natural generator primitivity conjecture of M030–M031.

## 1. Coordinates

Let m>=3 be odd, N=2m. The complete period channels and binary signatures are those of M021–M031:

    I_(m,r)=integral from 0 to 1 of x^(r-1)/sqrt(1-x^(2m)) dx,
    S(t,r)=1 if 0<[tr]_(2m)<m, and 0 otherwise,

for 1<=r<m and t a unit modulo 2m. Here [a]_m is the least nonnegative residue of a modulo m. Complementary pairs r,m-r have equal signatures. Since m is odd, precisely one member of each pair is even. Use r=2k, 1<=k<=(m-1)/2, as the folded coordinate labels in this paper. This is merely a permutation of the lower-half folded labels used previously.

Reduction of units modulo 2m to units modulo m is an isomorphism. Let U be the set of positive representatives u<m/2 of the sign pairs of units modulo m, in increasing order. Its cardinality g=totient(m)/2, and its first element is 1. Restrict the signature to those rows (using the unique odd lift to a unit modulo 2m). Denote the resulting binary matrix by S_0, with g rows and (m-1)/2 columns.

Define two integer residue functions on Z/mZ:

    h(a)=0 if a=0, +1 if 0<[a]_m<m/2, -1 otherwise;
    b(a)=0 if a=0, 2[a]_m-m otherwise.

Both are odd under negation. At unit rows u and labels k in the specified range, uk is never zero modulo m. The signed matrix H=(h(uk)) satisfies H=2S_0-J, where J is the all-ones matrix. The centered residue matrix B=(b(uk)) is the scaled first periodic Bernoulli function, with the value at zero set to zero.

Let T act on the integer lattice of odd functions on the unit group by (Tf)(u)=f(2u). In the U coordinates T is a signed permutation matrix, because two is a unit. The results below do not use matrix inversion.

## 2. Theorem 1 — Exact doubling transform and inverse

Let e be the least positive integer with 2^e congruent to delta modulo m, where delta is either +1 or -1. This is the order of the class of two in U_m/{+1,-1}. Then

    m H=(T-2I)B,

and

    (2^e-delta) B = -m sum_(j=0)^(e-1) 2^(e-1-j) T^j H.

Proof. For a nonzero residue a in the lower half, [2a]_m=2[a]_m, so b(2a)-2b(a)=m. In the upper half [2a]_m=2[a]_m-m, giving -m. At a=0 both sides vanish. Thus b(2a)-2b(a)=m h(a) at every residue, yielding the first matrix equation. The signed permutation satisfies T^e=delta I on odd functions. Consequently

    (2I-T) sum_(j=0)^(e-1) 2^(e-1-j) T^j=(2^e-delta)I.

Multiplying the first equation by this finite sum proves the inverse identity. Since 2^e-delta is positive, it is nonzero. QED.

The same proof gives the scalar identity for every residue a (unit or nonunit), replacing T^j H with h(2^j a). It computes the centered residue from a signed binary string by weighted additions and one exact division. The number of terms is e; the formula is not claimed to be a faster way of computing an ordinary residue on a conventional computer. It is an explicit duality, independent of the integer normal form or coordinate projection of M029–M031.

## 3. Theorem 2 — Exact cycle determinant and image index

    det(2I-T)=(2^e-delta)^(g/e).

Proof. Multiplication by the class of two acts freely in cycles of length e on the quotient unit group by sign, so there are g/e cycles. In each signed permutation cycle the product of signs is delta, by T^e=delta I. Its characteristic polynomial is X^e-delta (a diagonal sign change puts the cycle in companion form). Substituting X=2 and multiplying over the cycles proves the determinant formula. QED.

Write Q_H, Q_B and Q_S for the integer column images of H, B and S_0 in Z^g. They all have full rational rank g. Indeed M022 proves the signature rank g; restricting to sign representatives loses no rank since signed rows are opposites and binary opposite rows sum to the all-ones first row. The first row of S_0 and H is all ones, and H_i=2(S_0)_i-(S_0)_1 for i>1. Hence H is obtained by a rationally invertible row transform of S_0 with determinant 2^(g-1), and the doubling transform is invertible over Q.

The image lattice indices are therefore related by

    [Z^g:Q_H]=2^(g-1) [Z^g:Q_S],
    [Z^g:Q_S] =
        [Z^g:Q_B] (2^e-delta)^(g/e) / (m^g 2^(g-1)).

For the second equation, use m Q_H=(T-2I)Q_B and the determinant scaling of a full-rank lattice. This holds for arbitrary odd m, including composite m, without requiring Q_B or Q_S to be the entire ambient lattice. The index is in the independent-row ambient coordinates; it is not the coordinate projection defect of a particular relation minor in M030.

## 4. Theorem 3 — Prime index and relative class number

For an odd prime p, the matrices in section 1 are square of size g=(p-1)/2 and nonsingular. Let h_p^- be the relative class number of the cyclotomic field Q(zeta_p), i.e. its ideal class number divided by that of its maximal real subfield. Then

    |det S_0| = h_p^- (2^e-delta)^(g/e) / p.

Here e and delta are the signed doubling parameters at p.

Proof. We first derive the centered matrix determinant using the classical odd-character group determinant. The matrix B has entries b(uk). Replace its columns indexed by k by representatives of the inverse classes and adjust signs so that the resulting matrix has entries b(u k^(-1)); this is a signed column permutation and does not change the absolute determinant. On the space of odd functions on the unit group, the resulting matrix is the convolution by b with one representative per sign pair. For each odd character chi its eigenvalue is

    sum_(k in U) b(k) chi(k)^(-1)
       = (1/2) sum_(a=1)^(p-1) b(a) chi(a)^(-1)
       = sum_(a=1)^(p-1) a chi(a)^(-1).

The first equality uses b(-a)=-b(a) and chi(-1)=-1. The second uses the vanishing full sum of a nontrivial character. These g odd characters form a basis of odd functions. The classical prime cyclotomic relative class-number formula (Kummer) states

    h_p^- = 2p product_(chi odd) (-B_(1,chi)/2),
    B_(1,chi) = (1/p) sum_(a=1)^(p-1) a chi(a).

This is prior number theory; in particular every odd character at prime conductor is primitive. Taking absolute values and using that inversion permutes the odd characters gives

    |det B|=(2p)^(g-1) h_p^-.

Substituting into Theorem 2 yields the asserted binary determinant. QED.

This is a comparative-coordinate derivation of a determinant of Demjanenko type. Classical literature already links binary and centered residue determinants with relative class numbers. No priority for this identity or new class-number algorithm is claimed.

An exact consequence is that S_0 is unimodular if and only if h_p^-=1 and (2^e-delta)^(g/e)=p: the signed cycle factor is divisible by p, and both remaining factors in the determinant are positive integers. Thus even when there is no nontrivial comparative relation kernel after folding at a prime index, the signature image can have a nontrivial index. For example, p=11 has index 3 despite relative class number one. The relation kernel and the signature image measure different arithmetic properties.

## 5. Executed exact audit

Python 3 and SymPy were used on 15 December 2026. The following code is the actual executed audit. It tests all residues for every odd m from 3 through 201, computes the signed-permutation determinants exactly by DomainMatrix, and evaluates three exact matrices at each odd prime through 101. The values labelled h_p^- below are inferred from the centered determinant theorem; they are not independently computed ideal class groups. The small known values p<23 and p=23 are separately checked by assertions.

~~~python
from math import gcd
from sympy import Matrix, primerange, totient
from sympy.polys.matrices import DomainMatrix

def det(A): return int(DomainMatrix.from_Matrix(A).det())
def half(m,a):
    a%=m
    return 0 if a==0 else (1 if 2*a<m else -1)
def saw(m,a):
    a%=m
    return 0 if a==0 else 2*a-m
def cycle(m):
    a=2%m;e=1
    while a not in (1,m-1):a=2*a%m;e+=1
    return e,1 if a==1 else -1

checks=0; inverses=0; cyclechecks=0
for m in range(3,202,2):
    e,sg=cycle(m); c=2**e-sg
    U=[u for u in range(1,(m+1)//2) if gcd(u,m)==1]
    g=len(U);assert g==int(totient(m))//2 and g%e==0
    T=Matrix.zeros(g)
    for i,t in enumerate(U):
        x=2*t%m;T[i,U.index(min(x,m-x))]=half(m,x)
    assert det(2*Matrix.eye(g)-T)==c**(g//e)
    cyclechecks+=1
    for a in range(m):
        assert saw(m,2*a)-2*saw(m,a)==m*half(m,a)
        checks+=1
        assert c*saw(m,a)==-m*sum(
            2**(e-1-j)*half(m,pow(2,j,m)*a) for j in range(e))
        inverses+=1
print('odd levels',cyclechecks,'residue identities',checks,
      'inverse identities',inverses)
for p in primerange(3,102):
    g=(p-1)//2;e,sg=cycle(p);c=2**e-sg
    H=Matrix(g,g,lambda i,j:half(p,(i+1)*(j+1)))
    S=H.applyfunc(lambda x:(x+1)//2)
    B=Matrix(g,g,lambda i,j:saw(p,(i+1)*(j+1)))
    dh,ds,db=map(lambda X:abs(det(X)),[H,S,B])
    assert dh==2**(g-1)*ds
    assert dh*p**g==db*c**(g//e)
    hm,rem=divmod(db,(2*p)**(g-1));assert rem==0
    assert ds*p==hm*c**(g//e)
    if p<23:assert hm==1
    if p==23:assert hm==3
    if p in [3,5,7,11,13,17,19,23,29,31,37,41,43,47,101]:
        print(p,e,sg,ds,hm)
print('prime determinant cases',len(list(primerange(3,102))))
~~~

Executed totals: 100 odd levels, 10,200 residue identities, 10,200 inverse identities, 100 cycle determinants, and 25 prime determinant cases. All assertions passed. Selected output:

| p | e | delta | abs(det S_0) | inferred h_p^- |
|---:|---:|---:|---:|---:|
| 3 | 1 | -1 | 1 | 1 |
| 5 | 2 | -1 | 1 | 1 |
| 7 | 3 | 1 | 1 | 1 |
| 11 | 5 | -1 | 3 | 1 |
| 13 | 6 | -1 | 5 | 1 |
| 17 | 4 | -1 | 17 | 1 |
| 19 | 9 | -1 | 27 | 1 |
| 23 | 11 | 1 | 267 | 3 |
| 29 | 14 | -1 | 4520 | 8 |
| 31 | 5 | 1 | 8649 | 9 |
| 37 | 18 | -1 | 262145 | 37 |
| 41 | 10 | -1 | 3100625 | 121 |
| 43 | 7 | -1 | 10533753 | 211 |
| 47 | 23 | 1 | 124044295 | 695 |
| 101 | 50 | -1 | 39544774840238193766015625 | 3547404378125 |

No independent class-group computation, even-index extension, composite image-index Smith census, new reconstruction benchmark or runtime comparison was performed. The determinant and duality results follow from the proofs, not extrapolation.

## 6. Literature and limitations

* Unification of Chowla's Problem and Maillet–Demyanenko Determinants, Mathematics 11 (2023), 655, https://www.mdpi.com/2227-7390/11/3/655 . Established discrete Fourier transforms with parity and determinant expressions for relative class numbers.
* John Myron Masley, On the first factor of the class number of prime cyclotomic fields, Journal of Number Theory 10 (1978), 273–290, https://doi.org/10.1016/0022-314X(78)90024-0 . Established binary class-number determinant constructions.
* Serge Lang, Cyclotomic Fields I and II, section on bounds for class numbers; Lawrence C. Washington, Introduction to Cyclotomic Fields, Theorem 4.17. Standard relative class-number formula.
* Demjanenko matrix, class number, and Hodge group, Journal of Number Theory (1990), https://www.sciencedirect.com/science/article/pii/0022314X9090147J . Prior connection of Demjanenko determinants with relative class numbers and Hodge groups.
* Prime Framework M021–M031, especially M022 (signature rank) and M030–M031 (coordinate projection defects and integral basis repair). https://github.com/KromeMint/Published-For-Public-Review .

The literature search identified substantial direct precedents. The contribution is the finite signed doubling inverse and the comparative image-index interpretation, presented as a specialized derivation for independent review; priority is unconfirmed. The result applies to odd m only. Even levels require a different operator since multiplication by two is not invertible on the corresponding units. It does not settle universal natural generator primitivity or prove any new general transcendence statement. No physical or hardware performance claim is made.

Standalone AI-assisted mathematical preprint; not peer reviewed.

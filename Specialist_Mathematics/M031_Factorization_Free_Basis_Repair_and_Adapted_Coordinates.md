# Factorization-free basis repair and obstruction-adapted comparative coordinates

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M031 · 15 December 2026 · Version 1.0

## Abstract

We separate the unresolved natural-generator primitivity conjecture of M030 from the constructive problem of obtaining a provably integral comparative basis. A lattice insertion lemma gives an exact enlargement factor equal to the least denominator of an incoming generator's coordinates. Extended gcd transformations incorporate it without factoring that denominator. Scanning the entire augmented comparative generator family therefore constructs an integral kernel basis together with integer certificates in both directions. A further unimodular binary-coordinate adaptation gives a basis whose last coordinates modulo two are precisely the prescribed prime-subset obstruction bits; doubling those basis members gives an exact basis of the elementary relation lattice. Fresh tests include 22 natural selections through index 1155, 27 basis-repair runs (including intentionally scaled, nonprimitive initial lattices), 108 reconstruction queries and 88 obstruction-adapted queries. All natural selections tested were primitive, including a coordinate minor of determinant -20096075. The universal natural-selection conjecture is not proved. The insertion and adaptation use classical Euclidean lattice methods, and novelty of this specialized presentation is unconfirmed.

## 1. Definitions

Let E=Z^h, h=floor(m/2), be the complementary-folded comparative period coordinates. Let S be the signature matrix of M021, and K=ker_Z S. The folded odd-prime distribution matrix A generates D. Let V be the signed-cube representatives of M028, ordered by even prime subsets, and B=[A V]. Write s for the column count of A and t for that of V.

The dependencies from M022–M029 are

    im_Z B=K,    K/D ≅ F_2^t,
    t=2^(omega(m)-1)-1,
    r=rank K=h-totient(2m)/2.

In particular the quotient map Q:K→F_2^t sends A columns to zero and each V column to its designated unit vector. Thus if Bz=k then Q(k) is the last t entries of z modulo two, regardless of the choice of z. K is saturated. M030 proves that the determinant of any nonsingular maximal minor is the product of its coordinate and generator defects. No natural unit-minor assumption is made here.

## 2. Theorem 1 — Exact single-generator insertion

Let Lmat be an integer matrix with r independent columns in K, spanning K over Q. Denote their lattice by L. For x in K write x=Lmat(n/d), with integer n, d positive, and d the least common denominator of the rational coordinates. If d=1 nothing is required. Otherwise gcd(d,n_1,...,n_r)=1.

The order of x+L in (L+Zx)/L is exactly d: a positive integer j satisfies jx in L precisely when all coordinates jn_i/d are integers, which is equivalent to d dividing j. Hence

    [L+Zx:L]=d.

A basis of the enlarged lattice can be obtained without factoring d. Let g=gcd(n_1,...,n_r)>0. There is a unimodular integer U with Un=g e_1, constructed by successive extended gcd operations. Replace the current basis by Lmat U^(-1). Then x has coordinates (g/d,0,...,0). Since gcd(g,d)=1, find integers a,b with ag+bd=1. If l'_1 is the first column of the transformed basis, set

    l''_1=a x+b l'_1=l'_1/d.

Retain every other transformed basis member. The resulting basis generates L+Zx: it lies therein by the displayed combination; l'_1=d l''_1 and x=g l''_1 show the reverse inclusion. Its columns remain independent. No prime factorization or Smith form is needed. The initial rank-zero case is trivial.

For completeness the elementary row transformation reducing a pair of numerator coordinates (u,v) is the unimodular matrix

    [[alpha,beta],[-v/g0,u/g0]],

where g0=gcd(u,v)>0 and alpha*u+beta*v=g0. Its determinant is one. Signs can be normalized by a unimodular sign change. The inverse transformation on the basis columns maintains their coordinate relation. QED.

## 3. Theorem 2 — Complete basis and exact bidirectional certificate

Start with any independent r-column family in K given by integer combinations of B. Its matrix is Lmat=B W for an integer certificate W. Choose any r coordinate rows R for which Lmat[R,:] is nonsingular; the coordinate matrix of all original generators is

    X=Lmat[R,:]^(-1) B[R,:].

Since every generator lies in the rational span of Lmat, the equality Lmat X=B holds on all rows, not merely on R. X is independent of the chosen nonsingular coordinate projection: it consists of the unique rational basis coordinates.

Scan the columns of B once. For each column use Theorem 1 if its current coordinate denominator exceeds one. Whenever the basis is transformed by U^(-1), replace W by W U^(-1) and X by U X. During the final insertion replace the first certificate column by a times the unit vector of the incoming original generator plus b times its current certificate column. Simultaneously multiply the first row of X by d. This maintains

    Lmat=B W,     Lmat X=B.

The basis lattice grows by the exact factor d at each nontrivial insertion, and never loses an earlier generator. After the scan all B columns belong to the resulting lattice. Since all new basis members are integer combinations of B, that lattice equals K. Therefore X and W are integral and the final Lmat is an integral basis. Independence implies X W=I_r. These identities provide a directly checkable certificate.

If the successive nontrivial denominators are d_i, the generator defect of the initial family is exactly product_i d_i. In particular the initial selection was primitive if and only if its initial X is integral. This also provides a coordinate-independent primitivity test for any natural selection without computing a Smith form.

The number of nontrivial insertion steps is at most floor(log_2 g_init), where g_init=[K:L_initial], since each divides the remaining defect by an integer at least two. If the initial family is a binary basis of K/2K, its defect is odd and every nontrivial denominator is odd, improving the bound to floor(log_3 g_init). This is an insertion-count bound, not a bound on rational arithmetic bit complexity or intermediate coefficient sizes. QED.

## 4. Theorem 3 — Obstruction-adapted integral basis

Given the integral basis Lmat and certificate W of Theorem 2, form T by taking the bottom t rows of W modulo two. The matrix T has full row rank t, since Q is onto and Lmat generates K. Binary column elimination transforms T into [0 I_t]. Every operation used can be lifted to a unimodular integer column operation: swaps and additions of one column to another suffice. Apply the same operations to W and the inverse row operations to X. Denote the resulting basis by H=[H_0 H_1], with r-t columns in H_0 and t in H_1.

Then the quotient coordinates satisfy

    Q(H_0 y+H_1 z)=z mod 2,

and the elementary relation lattice is exactly

    D=im_Z [H_0  2 H_1].

Indeed D is the kernel of Q. The basis coordinates of a vector are unique, and the last t coordinates of a vector lie in 2Z precisely when it belongs to that kernel. The displayed columns are independent and generate D. Thus a single basis is adapted simultaneously to K and D, with the prescribed prime-subset bits of M028 retained rather than permuted by an unknown isomorphism.

More explicitly, if k=H_0 y+H_1 z, write z=2u+epsilon with epsilon in {0,1}^t. Then

    k=H_0 y+2 H_1 u+H_1 epsilon.

All three coordinate vectors are uniquely determined once H is fixed. This is a normal form relative to the chosen basis, not a canonical basis independent of the initial ordering. The first r-t and doubled last t vectors also have elementary certificates: in their B certificates the V entries are even, so replace twice a V column by the doubled elementary certificate of M028. The final t basis vectors have the same quotient labels as the original V, but need not have the same support or algebraic multiplier. QED.

## 5. Fresh exact audit

The Python 3/SymPy experiments executed on 15 December 2026 reuse the M029 matrix constructor and M030 binary pivot rule. For each natural selection the exact determinant is computed with DomainMatrix. If its determinant is nonunit, the exact rational coordinates are checked for integrality using inv_den and integer divisibility. A unit determinant already certifies integrality. Results at 22 indices:

| m | r | determinant | generator basis integral |
|---:|---:|---:|---|
|156|30|-3|yes|
|330|85|-3|yes|
|385|72|-3|yes|
|420|114|-7|yes|
|510|127|-3|yes|
|770|145|15|yes|
|231|55|1|yes|
|270|63|-1|yes|
|462|111|-1|yes|
|630|171|-1|yes|
|105|28|1|yes|
|210|57|1|yes|
|120|28|1|yes|
|150|35|-1|yes|
|180|42|1|yes|
|225|52|-1|yes|
|315|85|1|yes|
|390|99|5|yes|
|546|129|9|yes|
|858|189|-3|yes|
|910|167|-63|yes|
|1155|337|-20096075|yes|

The large determinant at 1155 is thus entirely a projection defect, using M030's index factorization. No natural generator-defect counterexample was located in this audit, and no universal theorem about the natural selection follows from it.

To exercise the repair branch even when all natural bases are primitive, nine levels (6,15,30,42,60,105,120,156,210) were tested with three initial bases: the natural basis, that basis with its first column multiplied by 3, and that basis with its first two columns multiplied by 6 and 10 (only the first scaled by 6 in rank one). These intentional artificial defects are not counterexamples to the natural selection. The 27 repair runs had the following results: nine unchanged, nine with insertion denominator 3, eight with denominators 6 and 10, and one rank-one case with denominators 3 and 2. The product equaled the planted defect every time. Every repair step checked the maintained matrix identity. Four reproducible random queries per run verified reconstruction, 108 in total.

A second script tested obstruction adaptation at eleven levels (6,10,15,25,30,42,60,105,120,156,210), starting with the 6/10-scaled basis (or the rank-one 6-scaled basis). All 88 queries passed reconstruction and equality of the final coordinate parity with the original V coefficients. The adapted coordinate matrices also satisfied the exact block form modulo two and even elementary coordinates. The largest full repair/adaptation case is 210, not 1155. The latter was tested for natural basis integrality only.

The audit core is reproduced here (the functions matrix, bitminor and egcd are from the M029–M030 reproducibility scripts):

~~~python
from math import lcm, prod
from sympy import Matrix

def repair(B,J,R,scales):
    r=len(J); s=B.cols
    L=B[:,J]*Matrix.diag(*scales)
    W=Matrix(s,r,lambda i,j:scales[j] if i==J[j] else 0)
    X=L[R,:].inv()*B[R,:]
    ds=[]
    for col in range(s):
        d=lcm(*(int(X[i,col].q) for i in range(r)))
        if d==1:continue
        n=[int(X[i,col]*d) for i in range(r)]
        for j in range(1,r):
            a,b=n[0],n[j]
            if b==0:continue
            g,u,v=egcd(a,b)
            x,y=X[0,:],X[j,:]
            X[0,:]=u*x+v*y
            X[j,:]=(-b//g)*x+(a//g)*y
            x,y=W[:,0],W[:,j]
            W[:,0]=(a//g)*x+(b//g)*y
            W[:,j]=-v*x+u*y
            n[0],n[j]=g,0
        g=n[0]; gg,u,v=egcd(g,d)
        assert gg==1
        w=v*W[:,0];w[col]+=u;W[:,0]=w
        X[0,:]=d*X[0,:];ds.append(d)
        assert (B*W)*X==B
    assert all(x.q==1 for x in X)
    L=B*W;assert L*X==B
    return L,W,ds,X

def adapt(B,s,W,X):
    W=W.copy();X=X.copy();r=W.cols;t=B.cols-s
    for i in range(t):
        j=r-t+i
        pool=list(range(r-t))+list(range(j,r))
        p=next(p for p in pool if W[s+i,p]%2)
        W.col_swap(p,j);X.row_swap(p,j)
        for k in range(r):
            if k!=j and W[s+i,k]%2:
                W[:,k]=W[:,k]+W[:,j]
                X[j,:]=X[j,:]-X[k,:]
    assert all(int(W[s+i,j])%2==int(j==r-t+i)
               for i in range(t) for j in range(r))
    L=B*W;assert L*X==B
    assert all(X[j,k]%2==0 for j in range(r-t,r)
               for k in range(s))
    assert all(int(X[j,s+i])%2==int(j==r-t+i)
               for i in range(t) for j in range(r-t,r))
    return L,W,X
~~~

The script handles rank zero separately. Random seeds were 3101 and 3102, with uniform integer coefficients in [-5,5] and [-10,10] respectively. No runtime comparison, memory cost, minimal support, coefficient-growth bound or hardware benchmark was performed. The general theorem follows from exact lattice identities, not the finite experiments.

## 6. Prior mathematics and limitations

Extended gcd basis transformations and Hermite normal form are classical. See G. Havas, B. S. Majewski and K. R. Matthews, Extended GCD and Hermite Normal Form Algorithms via Lattice Basis Reduction (1998), https://doi.org/10.1080/10586458.1998.10504362 ; FLINT, Hermite and Smith normal forms, https://flintlib.org/doc/algorithms/linear-algebra/hermite-smith.html . The specialized contribution here is the denominator-index insertion applied to the comparative kernel and the unimodular adaptation preserving the prescribed obstruction coordinates. These are not asserted as new general lattice algorithms.

Internal dependencies: M024 (binary obstruction exponent), M028 (signed-cube construction), M029 (integer reduction), M030 (coordinate and generator defects, blob 28449abf7d2b088afcece75323b12b0581225d46), https://github.com/KromeMint/Published-For-Public-Review . The universal natural-generator primitivity question remains unresolved; the repair procedure removes the need to assume it. No proof of Rohrlich's conjecture or classification beyond the proven signature kernel is asserted. Originality of the specialized presentation is unconfirmed.

Standalone AI-assisted mathematical preprint for independent review; not peer reviewed.

# Complete prime-power comparative obstruction classification: cyclotomic layers of repeated moments and periodic integration

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M038 · 18 December 2026 · Version 1.0  
AI-assisted mathematical development and independent exact computational audit.

## Abstract

M008 proved the determinant, field rank and delayed recovery of repeated binomial path moments, and M010 identified the same polynomial multiplier in higher periodic comparative integration. Both left the complete integral prime-power classification open beyond their single-layer and early-order cases. We resolve that classification for every finite window, every prime, arbitrary prime-power repetition, and arbitrary ramification of the period. Each cyclotomic layer contributes a balanced block of elementary divisors determined by the remaining comparative window after subtracting all preceding layer degrees; every subsequent layer raises the existing nonunit exponents by exactly one. We prove the formula using an integral fiber product of adjacent cyclotomic orders and an exact index computation on the p-adic kernel of comparative multiplication. This method accounts for the integral gluing that prevents simply taking a direct sum of the independent cyclotomic factors. It yields complete Smith forms for periodic comparative integration of any order and period, and for the repeated path-moment observations of M008, including composite coefficient moduli. The proof uses classical cyclotomic and Smith theory; the explicit comparative-layer formulas and their unifying application are submitted for independent review.

## 1. Definitions and the two existing questions

All scalar arithmetic is over integers unless stated otherwise. Let L,R be positive integers, interpreted as an observation period and repetition count. Put

    C_(L,R)(t) = sum_(i=0)^(R-1) (1+t)^(iL).

For a nonnegative window length n, multiplication by this polynomial in Z[t]/(t^n) is represented by a lower triangular Toeplitz matrix T_(L,R,n) with entries

    T[i,j] = [t^(i-j)] C_(L,R)(t),  if i>=j;
             0,                     otherwise.

Here [t^k] denotes integer coefficient extraction. For n=0 the matrix and its cokernel are empty and trivial. For n>0 its determinant is R^n, since every diagonal entry is R.

M008 expresses the first L chronological binomial moments of an exactly repeated observation String as T_(L,R,L) applied to its first single-period binomial comparative moments. The single-period binomial moment transform is integral unimodular. Thus these are exactly the Smith invariants of that repeated observation map. An arbitrary formal window n need not be a physical set of independent path observations.

For the periodic comparative integration problem in M010, E denotes the length-N cyclic shift, and Delta=E-I. For integer r>=1, M010 proved

    coker(Delta^r) = Z ⊕ coker T_(1,N,r-1)

as abelian groups. Briefly, the cyclic module is Z[t]/(t C_(1,N)(t)), and quotienting by t^r splits off the constant term and leaves multiplication by C_(1,N) on Z[t]/(t^(r-1)). This establishes the connection between higher periodic comparative integration and formal repeated-path moments.

We ask for the full finite elementary divisors, not just their product or rank after reduction modulo a prime. The answer requires distinguishing p-adic and t-adic depth.

## 2. Theorem 1 — Complete cyclotomic layer formula

Let p be a prime, a=v_p(L), and s=v_p(R). If s=0 there is no p-primary obstruction. Otherwise, for j=1,...,s, define

    d_j = p^(a+j-1)(p-1),
    D_(j-1) = p^a(p^(j-1)-1) = sum_(i=1)^(j-1) d_i,
    m_j = max(0,n-D_(j-1)),
    q_j = floor(m_j/d_j),
    b_j = m_j mod d_j.

**Theorem.** The positive p-primary elementary exponents of T_(L,R,n) are the multiset union, over j=1,...,s, of the following:

* if q_j>0, d_j-b_j copies of q_j+s-j;
* if b_j>0, b_j copies of q_j+1+s-j.

There are no copies of the first type if q_j=0. In other words, first form the balanced exponents q_j and q_j+1, delete zero entries, and only then add s-j. Omitting zero exponents before the shift is essential.

Pad with zeros to n entries and arrange in nondecreasing order to obtain the p-adic Smith valuations of the n-by-n Toeplitz matrix. A positive exponent e denotes a cyclic summand Z/p^e Z of the finite p-primary cokernel.

The nonunit count, exponent sum, and largest exponent (for n>0, s>0) are respectively

    min(n,p^a(p^s-1)),
    s*n,
    s-1+ceil(n / (p^a(p-1))).

The entire finite group is given by a finite arithmetic formula using the cyclotomic degrees and quotient/remainder operations. It does not require constructing the repeated-moment matrix or searching its minors.

### Equivalent recursive formulation

At each new cyclotomic layer, increase every previous **positive** exponent by one. Append the balanced exponents of a degree-d_j layer with window max(0,n-D_(j-1)), deleting its zeros. Repeat. This is an additive group classification; the actual ring does not generally split as the direct product of the separate cyclotomic integer rings.

## 3. Reduction to the consecutive cyclotomic tower

Work over the ring of p-adic integers R_p=Z_p. Scalar p-primary elementary divisors of integer matrices may be computed there because integers prime to p are units.

Write L=p^a u and R=p^s v with p not dividing u v. The formal substitution z=(1+t)^u-1 has unit linear coefficient u. Its formal inverse exists recursively over R_p, so it induces an automorphism of the truncated series ring R_p[t]/(t^n), carrying coefficient variables without changing Smith invariants.

The multiplier becomes sum_(i=0)^(p^s v-1) (1+z)^(p^a i). Separate the sum into p^s blocks:

    sum_(i=0)^(p^s-1) (1+z)^(p^a i)
      * sum_(h=0)^(v-1) (1+z)^(p^(a+s)h).

The second factor has unit constant v and is invertible in the truncated ring. The first is the polynomial

    F_s(z) = ((1+z)^(p^(a+s))-1) / ((1+z)^(p^a)-1)
           = product_(j=1)^s f_j(z),
    f_j(z) = Phi_(p^(a+j))(1+z).

Here Phi_m is the cyclotomic polynomial. The quotient notation denotes the indicated integer polynomial identity; there is no division by a nonunit coefficient in the truncated module.

Every f_j is monic Eisenstein at p, of degree d_j: modulo p it equals z^d_j by Frobenius, and its constant coefficient is p but not p^2. Consequently B_j=R_p[z]/(f_j) is a totally ramified discrete valuation ring, with uniformizer z, residue field F_p, and p equal to z^d_j times a unit. This standard Eisenstein cyclotomic fact is the same one used in M008 and M010.

Put

    A_j = R_p[z]/(F_j),    j>=1.

It is free of rank D_j=sum_(i=1)^j d_i and has reduction A_j/p A_j = F_p[z]/(z^D_j). The cokernel of the original truncated multiplier is additively isomorphic to

    A_s / z^n A_s

by taking the two polynomial quotient ideals in either order. Multiplication by z on A_s is injective: over Q_p it is invertible since F_s(0)=p^s is nonzero. The quotient is finite. Its order is p^(s*n), equivalently by the triangular determinant of multiplication by F_s in the truncated window.

Thus it suffices to classify the additive group A_j/z^n A_j at arbitrary j.

## 4. Base layer and integral gluing

### 4.1. The single-layer case

A_1=B_1 is a discrete valuation ring of degree d_1. The quotient A_1/z^n A_1 has p-adic filtration lengths measured by z-adic length because p is associated to z^d_1.

For any k>=1,

    log_p | A_1 / (z^n A_1+p^k A_1) | = min(n,k d_1).

If a finite abelian p-group has elementary exponents e_i, the analogous length is sum_i min(k,e_i), and the difference between lengths at k and k-1 counts exponents at least k. Therefore writing n=q d_1+b gives d_1-b copies of q and b copies of q+1, deleting zeros. This is the theorem for one layer, including a>0.

### 4.2. The fiber-product presentation for a new layer

Suppose s>=2 and write

    A=A_(s-1), B=B_s, D=D_(s-1), d=d_s.

Notice 0<D<d. The identity

    f_s(z) = sum_(h=0)^(p-1) (1+z)^(h p^(a+s-1))

gives f_s congruent to p modulo F_(s-1), because (1+z)^(p^(a+s-1))-1 is divisible by F_(s-1). Thus

    R_p[z]/(F_(s-1),f_s) = A/pA = W,
    W = F_p[z]/(z^D).

On the B side the class of F_(s-1) has z-adic valuation exactly D: it is monic of degree D and every other coefficient is divisible by p, whose valuation in B is d>D. Accordingly the same quotient W is also B/z^D B under the natural polynomial map.

The product of the two monic polynomials generates the intersection of their principal ideals, since they are coprime over Q_p and monic division retains p-adic integral coefficients. The elementary exact sequence for two ideals therefore identifies

    A_s = { (x,y) in A ⊕ B : x mod pA = y mod z^D B in W }.

This is an integral sublattice, not the full direct product. Its index in A⊕B is |W|=p^D. Multiplication by z is componentwise.

The statement that adjacent levels are glued along a finite residue module is a conventional property of the prime-power cyclotomic order. The following kernel-index computation uses that gluing rather than discarding it.

## 5. Theorem 2 — The layer recurrency, with proof

Fix n>=0. For a finite free R_p lattice H carrying multiplication by z, put

    g_H(k) = log_p | H / (z^n H + p^k H) |, k>=0.

If e_i are the elementary exponents of z^n on H (including zeros to its rank), then g_H(k)=sum_i min(k,e_i). The numbers g_H(k)-g_H(k-1) uniquely recover all positive exponents.

The inductive claim is that, in passing from A to A_s, all nonzero elementary exponents of A increase by one, and a new balanced block appears of degree d and window m=max(0,n-D). Equivalently we must prove for every k>=1

    g_(A_s)(k) = g_A(k) + b_A(k) + min(kd,m),             (1)

where b_A(k) counts the old elementary exponents e with 1<=e<k.

### 5.1. Characteristic-p first layer

Over F_p, A_s/pA_s is the truncated monomial ring of length D+d, and A/pA has length D. Hence

    g_(A_s)(1)=min(n,D+d),
    g_A(1)=min(n,D).

The difference is min(d,max(0,n-D)), exactly (1) since b_A(1)=0. This also handles cases where a new block has no positive entries at all.

### 5.2. A useful old-layer divisibility bound

Take k>=2 and assume the formula already proved at s-1. Apply it with window kd rather than n. Every earlier degree d_j satisfies d_j<=d/p and D_(j-1)<d_j. Thus

    floor((kd-D_(j-1))/d_j) >= kp-1 >= k+1.

In particular each of the D old matrix exponents for multiplication by z^(kd) is at least k+1. Therefore

    z^(kd) A ⊂ p^(k+1) A.                                (2)

This is a statement about the existing integral lattice A, not just eigenvalue norms. It follows from the induction hypothesis and is the divisibility needed to control the coupling.

### 5.3. Exact index formula

For the fixed window n, let

    A' = {x in A : z^n x in p^k A},
    B' = {y in B : z^n y in p^k B}.

On these lattices respectively define

    F_A(x) = (bar x, overline(z^n x / p^k)) in W⊕W,
    F_B(y) = (bar y, overline(z^n y / p^k)) in W⊕W.

The bars denote their respective common quotient maps from Section 4.2. Both divisions are integral on their explicitly declared domains. Let h be the F_p-rank of the combined image Im F_A + Im F_B.

A pair (x,y) represents a kernel element of the multiplication z^n map on A_s/p^k A_s precisely when it belongs to A_s and its multiplied pair, divided by p^k, again belongs to A_s. This is exactly F_A(x)=F_B(y). Let H' be this sublattice of A'⊕B'. Then

    log_p [A⊕B:H'] =
        log_p [A:A'] + log_p [B:B'] + h.

Since A_s has index p^D in A⊕B,

    log_p [A_s:H'] =
        log_p [A:A'] + log_p [B:B'] + h-D.

The finite endomorphism of A_s/p^k A_s has kernel and cokernel of equal cardinality. Also [A:A']=p^(kD-g_A(k)). In B the valuation of p is d, so B'=z^max(0,kd-n) B and [B:B']=p^max(0,kd-n). Combining these identities gives

    g_(A_s)(k) = g_A(k) + min(kd,n) + D - h.              (3)

The remaining task is to evaluate h exactly, without assuming the two cyclotomic components can be separated integrally.

### 5.4. Case n<=kd

In B put p^k=z^(kd) u with u a unit. Then every y in B' can be written

    y=z^(kd-n) u v,   z^n y/p^k=v,

for v in B. Hence Im F_B is the graph (z^(kd-n) bar u bar v, bar v), and has dimension D. Quotienting W⊕W by this graph amounts to the map

    (w_1,w_2) -> w_1 - z^(kd-n) bar u w_2.

Apply it to F_A(x), using any lift u_A in A of the residue bar u. The second term is the reduction of

    z^(kd-n) u_A (z^n x/p^k)
        = u_A z^(kd) x/p^k.

It vanishes modulo pA by (2). Thus the projected image of F_A is exactly the image of A' modulo pA. In a Smith source basis for multiplication by z^n on A, the condition defining A' is divisibility by p^max(0,k-e_i) in coordinate i. Its reduced dimension is precisely #{i:e_i>=k}. Therefore

    h = D + #{i:e_i>=k}.

Substitute in (3). The old positive count is min(n,D) by reduction modulo p, so

    g_(A_s)(k)-g_A(k)
        = n - #{i:e_i>=k}
        = max(0,n-D) + b_A(k)
        = min(kd,m)+b_A(k).

This is (1) in the first case.

### 5.5. Case n>kd

Now B'=B. Its image is the graph

    (bar y, z^(n-kd) overline(u^(-1)) bar y).

It again has dimension D. By (2), z^n A is contained in p^(k+1) A, so A'=A and F_A(x)=(bar x,0). In particular every old elementary exponent is at least k+1, and b_A(k)=0.

In the quotient by the B graph, the A image has rank equal to the rank on W of multiplication by z^(n-kd) times a unit. Since W=F_p[z]/(z^D), this rank is max(0,D-(n-kd)). Thus

    h=D+max(0,D-(n-kd)).

Substitute in (3):

    g_(A_s)(k)-g_A(k)
      = kd-max(0,D-(n-kd))
      = min(kd,n-D)
      = min(kd,m)+b_A(k).

This proves (1) also in the second case.

### 5.6. Completion of the induction

For an old positive exponent e, the increase in min(k,e) on replacing e by e+1 is one if e<k and zero otherwise. Old zero exponents are not shifted. The total contribution of this operation is exactly b_A(k).

The balanced exponent block of a degree-d Eisenstein layer at window m contributes length min(kd,m), by the single-layer calculation in Section 4.1. Thus (1) is exactly the length function of the claimed multiset. These length functions for all k>=1 uniquely determine the elementary divisors. The induction is complete.

Successively shifting the earlier positive blocks yields Theorem 1, including the offsets s-j. The positive count follows by summing min(d_j,max(0,n-D_(j-1))) over the consecutive degree intervals, giving min(n,D_s); the total exponent sum is s*n by the determinant. For n>0 the first block has maximal exponent s-1+ceil(n/d_1), since all later d_j are at least d_1, their m_j at most n, and their shifts smaller. QED.

The crucial estimate (2) followed from the induction hypothesis and the strict degree separation d_j<=d/p. The proof would not justify applying this layer rule to arbitrary products of unrelated Eisenstein factors of comparable degree.

## 6. Consequences for String Mathematics

### 6.1. Every periodic integration Smith form

For a period N=p_1^s_1 ... p_q^s_q and any order r>=1, apply Theorem 1 with a=0, n=r-1, and each pair (p_i,s_i). Sort the exponents for each prime in increasing order and pad on the left with zeros to N-1 entries. Multiply the aligned prime powers to form the N-1 positive integer Smith invariants, and append one zero for the constant obstruction.

This completely classifies the integral higher-order comparative operator Delta^r for every period and order, including non-squarefree periods. The same formula applied to each of g shorter cycles handles the equal-order multistride equivalence of M010.

For example, take N=8 and r=16. Then n=15 and the three dyadic layer degrees are 1,2,4. Their positive exponent blocks are respectively (17), (8,8), and (3,3,3,3). The complete Smith form, including the free zero, is

    8,8,8,8,256,256,131072,0.

The exponent sum is 45=3*15 as required. Neither the field-rank theorem nor the determinant alone distinguishes these highly unequal cyclic factors.

### 6.2. Every repeated path-moment Smith form

With repetition R, period L and window n=L, apply Theorem 1 at each prime dividing R with a=v_p(L). The unimodular single-period binomial moment map in M008 does not change the elementary divisors.

The largest p-primary exponent simplifies for the original first-L-moments window to

    s-1 + ceil((L/p^a)/(p-1)).

Thus increasing the p-power part of a period while keeping its prime-to-p part fixed increases the number of arithmetic coordinates, but not the maximal individual exponent, at fixed repetition p^s. The full distribution is nevertheless needed to recover all arithmetic constraints.

For a concrete native-length example, the period L=30 repeated R=4 times, considered at its prime-two component, has a=1, s=2 and n=30. The first block has degree 2 and contributes two exponents 16; the next block has degree 4 and leftover window 28, contributing four exponents 7. The other 24 Smith factors are units. The finite obstruction group is

    (Z/65536 Z)^2 ⊕ (Z/128 Z)^4,

of order 2^60=4^30. This gives more information than the earlier mod-two rank of 24.

These examples concern declared independent formal observation slots; they make no new assumption about geometric path closure, independently writable memory, or physical measurement eligibility.

### 6.3. Exact readout ambiguity over composite moduli

If the coefficient module is Z/p^k Z, a diagonal factor p^e has kernel size p^min(k,e). Hence the repeated-path/readout kernel size is exactly p^g(k), with g(k) now explicitly evaluated by the layer formula. Periodic integration has one extra constant coordinate, so its kernel size is p^(k+g(k)).

For any composite modulus, multiply the prime-primary counts by the Chinese remainder theorem. These are cardinalities of linear solution sets (when nonempty), not merely field ranks. The explicit formulas also determine the cokernel cardinalities and elementary cyclic obstructions. They do not themselves supply a Smith change of basis or a bit-complexity bound for computing one.

## 7. Exact reproduction

The accompanying [m038_audit.py](verification/m038_audit.py) computes the layer prediction without building a matrix, and compares it against independent exact local elimination on the chronological moment matrices, Toeplitz coefficient matrices derived by integer polynomial division, and direct powered cyclic shifts. With `--sympy` it also tests independently computed integer Smith forms on a separate finite grid. The audit uses no floating-point arithmetic.

Executed on 18 December 2026:

| Exact comparison family | Passed |
|---|---:|
| Period-one prime-power windows | 1,040 |
| Shifted cyclotomic towers and coprime factors | 504 |
| Direct chronological moment matrix prime components | 414 |
| Direct powered cyclic difference prime components | 430 |
| Independent integer Smith forms of repetition matrices | 216 |
| Independent integer Smith forms of cyclic differences | 91 |
| Total | 2,695 |

The period-one grid includes primes 2,3,5,7,11 and prime-power exponents through four. The shifted grid includes ramification depths through three and windows through 64. Run the full test as `python m038_audit.py --sympy` after installing SymPy.

The [raw deterministic JSON output](verification/m038_audit_results.json) contains the exact test counts and representative exponent distributions. The proof in Section 5 establishes the universal result; the finite tests independently check concrete cases rather than serve as its premise.

## 8. Literature and scope

Internal dependencies:

* [M008, Integral reconstruction of ordered path moments and arithmetic obstructions under repetition](M008_Integral_Path_Moments_and_Arithmetic_Repetition_Obstructions.md), especially Theorem 5 and its stated unresolved cases.
* [M010, Higher periodic comparative integration: integral obstructions, sharp anchors and multistride equivalence](M010_Higher_Periodic_Comparative_Integration_and_Multistride_Equivalence.md), especially Theorem 4 and its stated unresolved prime-power cases.

Classical background and closely related work:

* Brian K. Schmidt, *Quotients of the augmentation ideal of a group ring by powers of itself*, Illinois Journal of Mathematics 19 (1975), https://doi.org/10.1215/ijm/1256050919 . The additive structure of the augmentation-ideal quotients is an established problem.
* Joongul Lee, *Powers of the augmentation ideal of a cyclic group ring*, Honam Mathematical Journal 37 (2015), 265–267, https://doi.org/10.5831/HMJ.2015.37.2.265 . Related cyclotomic evaluation lattice and congruences for prime-power cyclic groups.
* William Stein, *Algebraic Number Theory, a Computational Approach*, chapter 2, https://wstein.org/books/ant/ant/Ch2.html . Smith normal form and finitely generated abelian group structure.
* Standard Eisenstein theory of totally ramified cyclotomic extensions; the relevant single-layer argument is recalled in Section 4.1.

The cyclic augmentation-ideal presentation, the Smith normal form, and the cyclotomic arithmetic are classical. Our contribution under review is the explicit balanced layer recursion, its proof from the integral coupling index, and the unified application to ordered comparative moments and higher periodic integration. The limited literature search does not establish priority or novelty over all published results. The theorem does not assert an independent physical memory count, a hardware performance result, or a general Smith formula for unrelated polynomial factors.

Standalone AI-assisted specialist mathematical preprint for independent review, not peer reviewed.

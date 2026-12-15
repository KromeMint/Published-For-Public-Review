# Exact product depth and prime-digit composition of periodic Root Strings

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M011 · Version 1.0 · 15 December 2026

## Abstract

We determine the exact product filtration of the periodic Newton comparative Strings on a clock of length p^a over a field of characteristic p. The depth of the product of two individual binomial basis Strings is given by digitwise saturated addition. The sharp depth bound over two entire initial comparative spaces is different: all digits at and below the highest overfull digit saturate. We prove that the span of all products is precisely the comparative space at this depth, and extend the formula to arbitrarily many ordered independent factors. For a fixed scalar polynomial function over the prime field we also determine the exact maximum depth of its composition with a String of bounded depth, by polarization and scalar interpolation. Finally the depth law classifies the multiplicatively closed initial spaces. The standard binomial basis, Lucas congruence, cyclic-code and Schur-product theory are credited. The specific digit formula and its comparative composition derivation are submitted for independent mathematical and priority review. Fresh exact computation verifies 9,379 basis products, 9,379 full two-factor depth bounds, 38,332 three-factor identities, and 75,176 individual power evaluations.

## 1. Comparative depth

Let p be prime, a≥1, N=p^a, and K a field of characteristic p. Let V=K^N be the space of scalar functions on a cyclic clock of length N, equipped with pointwise multiplication and the forward shift E f(n)=f(n+1). Indices are periodic. Set Δ=E−I. Define the binomial Base Strings

$$
e_j(n)=\binom nj\bmod p,\qquad 0\le j<N,
$$

where binomial coefficients are evaluated over integers before reduction. No factorial denominator is inverted in K.

Frobenius gives (1+z)^N=1+z^N in characteristic p. Hence these functions are periodic of period dividing N. Pascal's identity gives Δe_j=e_(j−1) for j≥1 and Δe_0=0. Evaluation on the positions 0,...,N−1 gives a triangular matrix with diagonal one, so these Strings form a basis. In particular

$$
V_d=\operatorname{span}_K(e_0,\ldots,e_d)=\ker\Delta^{d+1},
\quad 0\le d<N.
$$

For nonzero f its depth is the largest index of a nonzero Newton boundary coefficient, equivalently the largest j with Δ^j f≠0. The zero String has depth −infinity. This is the degree of its terminating comparative hierarchy, not necessarily a degree of a formal polynomial over K. For instance e_p(n) depends on the next base-p digit of the index, which cannot be recovered from n modulo p alone.

The shift has one unipotent Jordan chain of length N, with linear recurrence order d+1 for a nonzero String of depth d. The basis and that connection to the recurrence order are established in prior literature; we use them as a starting point.

For subspaces U,W of V define U*W to be the linear span of pointwise products u w. This is the usual Schur product of linear spaces, not a Cartesian product or an assertion that every element factors as one product.

## 2. Theorem 1 — Exact basis product depth

Write i,j in base p, with digits i_l,j_l for 0≤l<a. Then

$$
\boxed{\operatorname{depth}(e_i e_j)
=\sum_{l=0}^{a-1}\min(p-1,i_l+j_l)p^l.}
$$

Proof. First work on one digit, with 0≤u,v<p. Counting ordered subsets A,B of an n-element set with |A|=u, |B|=v by the size k of their union gives the integer polynomial identity

$$
\binom nu\binom nv
=\sum_{k=\max(u,v)}^{u+v}
\frac{k!}{(k-u)!(k-v)!(u+v-k)!}\binom nk.
$$

This is a combinatorial identity for nonnegative integer n and therefore an identity of rational polynomials. Evaluating at a digit n in {0,...,p−1} eliminates all terms with k≥p. For max(u,v)≤k≤min(p−1,u+v) all factorials in the displayed multinomial are p-units. Its coefficient is therefore nonzero modulo p. In particular the largest surviving index is min(p−1,u+v).

Now write n in base p. Lucas's congruence, obtained by expanding (1+z)^n as the product of (1+z^(p^l))^(n_l) in characteristic p, gives

$$
e_i(n)=\prod_{l=0}^{a-1}\binom{n_l}{i_l}.
$$

The product e_i e_j consequently expands as the product of the one-digit binomial expansions. Each combination of digit indices gives a distinct multi-digit basis index, with coefficient the product of its digit coefficients. Its support consists exactly of those indices k with

$$
\max(i_l,j_l)\le k_l\le\min(p-1,i_l+j_l)
$$

for every l. The componentwise maximum is the largest ordinary integer index in the support, and its coefficient is a unit. This proves the result. QED.

For p=2 this specializes to the familiar bitwise union e_i e_j=e_(i OR j). The general support formula is stronger than just the highest degree. It is obtained directly from ordinary subset counting and Lucas congruence.

## 3. Theorem 2 — Sharp product depth of two full comparative spaces

The highest depth of e_d e_e itself need not be the highest possible product of a String in V_d with one in V_e. Define the bound D_p(d,e) as follows. Write the base-p digits of d,e as d_l,e_l. Let h be the largest position with d_h+e_h≥p, taking h=−1 when no such position exists. Define

$$
D_p(d,e)=
\begin{cases}
d+e & h=-1,\\
p^{h+1}-1+\sum_{l>h}(d_l+e_l)p^l & h\ge0.
\end{cases}
$$

**Theorem.** The full product filtration obeys

$$
\boxed{V_d*V_e=V_{D_p(d,e)}.}
$$

The maximum depth among actual products is D_p(d,e), attained by a pair of binomial basis Strings.

Proof. By Theorem 1 and bilinearity, the sharp degree bound is the maximum of the digitwise saturated sum of i,j over 0≤i≤d, 0≤j≤e.

If no digit overflows for d,e, taking i=d,j=e gives d+e. To show it is maximal, consider the highest digit where either i differs from d or j differs from e. At that digit each operand that differs must have decreased, since all of its higher digits agree with its respective bound. The original sum there is less than p, so the new digit sum strictly decreases. All higher sums are unchanged, and lower digits cannot compensate in the integer comparison. Thus any other choice has smaller saturated sum.

If h≥0, the same highest-digit argument shows that no choice can exceed the stated bound: a first deviation above h decreases an unsaturated sum, whereas if all digits above h agree the remaining h+1 digits cannot exceed p−1 each.

To attain the bound, keep both operands' digits above h. At digit h decrease one operand's digit by one (it can be chosen positive because their sum is at least p). Set all lower digits of that operand equal to p−1, and leave the other operand unchanged. The decreased operand is still below its original bound, and the sum at h remains at least p−1. Every lower digit saturates. Theorem 1 gives the claimed depth.

Finally the product span is invariant under E, because E(fg)=(Ef)(Eg) and each factor space is E-invariant. Hence it is invariant under Δ. It contains one String of depth D=D_p(d,e). Successive differences of that String, from order zero through D, have successively decreasing depths and nonzero leading coefficients. These Strings form a triangular basis for V_D. The product span is contained in V_D by the established upper bound, so equality follows. QED.

The distinction between the two theorems is material. For p=2, d=10 and e=6 on a length-16 clock, the product e_10 e_6 has depth 14, but e_9 e_6 has depth 15. Thus the full space saturates at 15 rather than the depth of the two highest-index basis Strings alone.

## 4. Theorem 3 — Any number of independent ordered factors

Let d^(1),...,d^(m) be m≥1 independent input depth bounds. Let S_l be the sum of their base-p digits at position l. Let h be the largest l with S_l≥p, or −1 if none. Define

$$
D_p(d^{(1)},\ldots,d^{(m)})
=\sum_{l>h}S_lp^l+
\begin{cases}0&h=-1,\\p^{h+1}-1&h\ge0.\end{cases}
$$

Then

$$
\boxed{V_{d^{(1)}}*\cdots*V_{d^{(m)}}=V_{D_p(d^{(1)},\ldots,d^{(m)})}.}
$$

Proof. The Schur product of subspaces is associative by bilinear expansion, so the two-factor theorem gives an iterative rule. To see that the closed form agrees with iteration, suppose the preceding partial sums had their highest overflow at h_0. The current bound has the exact partial digit sums above h_0 and all lower digits equal to p−1. On adding the next operand, any new overflow above h_0 is exactly an overflow of the full original digit sum there. If such a digit exists, the highest such digit determines the new saturated suffix. If none exists, digits above h_0 remain the original total sums, and the already saturated suffix stays saturated, whether or not an additional overflow is triggered there. The full original sum still overflows at h_0. The case h_0=−1 starts with the unchanged sums. This proves the formula by induction. QED.

There exists an actual m-factor product attaining the depth: if every actual product had smaller depth then their span would be contained in the preceding comparative space, contradicting the theorem. By expansion one may choose each factor to be a binomial basis String. This does not assert that every product has the maximal depth or that a product of the m highest basis indices always attains it.

The formula also gives the universal depth bound for independent ordered factors valued in any associative unital K-algebra A. Indeed expand every factor in the scalar binomial basis with A-valued coefficients. The scalar coefficients are central and no noncommuting factors are interchanged. Every resulting ordered product has the same scalar basis support bound. Attainment follows by choosing scalar multiples of the identity of a nonzero unital algebra. Equality of the corresponding scalar product span is the statement above; the ordered extension is a bound and sharpness result, not a commutativity claim.

## 5. Theorem 4 — Exact scalar composition depth

Now take K=F_p, and let f be a fixed nonconstant scalar polynomial function F_p→F_p. It has a unique reduced polynomial representative of degree 1≤r≤p−1, obtained by reduction modulo X^p−X. For g∈V_d consider the composed String f(g(n)). Then

$$
\boxed{
\max_{g\in V_d}\operatorname{depth} f(g)
=D_p(\underbrace{d,\ldots,d}_{r\ {\rm copies}}).
}
$$

Proof. Each term of the reduced polynomial is an ordinary pointwise power of g. The r-fold product space contains every lower product space because 1 belongs to V_d. Theorem 3 proves the upper bound.

For sharpness let W be the span of the composed Strings f(g). For any fixed g, all f(cg), c∈F_p, belong to W. The evaluation map on the p possible scalar values c is invertible on polynomials in c of degree at most p−1 (a nonzero polynomial of degree less than p cannot vanish at all p values). Taking a linear combination of these evaluations extracts the leading coefficient of f(cg), which is the nonzero leading coefficient of f times g^r. Thus W contains every r-th power of a String in V_d.

Since r<p, the standard polarization identity

$$
r!\,g_1\cdots g_r
=\sum_{J\subseteq\{1,\ldots,r\}}(-1)^{r-|J|}
\left(\sum_{j\in J}g_j\right)^r
$$

holds with an invertible r!. It follows by multinomial expansion and inclusion-exclusion: only terms using every factor survive, and total degree r forces one occurrence of each. Consequently the span of the r-th powers is the full r-factor Schur product. Theorem 3 gives W=V_D and hence at least one actual composition has depth D. QED.

For a fixed nonzero constant outer function the maximum is zero; for the identically zero function every output is zero. The theorem is for scalar polynomial functions over the prime field. Over a larger characteristic-p field, the same proof works for a polynomial of degree r<p with at least r+1 distinct scalar evaluation points. It does not justify replacing X^p by X in a larger field, nor extending polarization with division by r! when r≥p. For a single prescribed g, cancellation can lower its actual depth. The maximum theorem is not a claim of exact depth for every input.

An example illustrates saturation. On the 27-position ternary clock take d=4, with digits 011. The maximum composition depth for a quadratic is 8 (022 in base three). For d=5, with digits 012, twice its lowest digit overflows, so the maximum depth is 8 as well, rather than the ordinary sum 10. For d=7, digits 021, the next digit overflows and the maximum is again 8. For d=10, digits 101, quadratic composition reaches 20 (202). On the 25-position five-state clock, d=7 (12 in base five) and r=3 give sums (3,6), so the bound is 19 (34).

## 6. Corollary — All multiplicatively closed initial spaces

The initial comparative space V_d is a pointwise unital subalgebra exactly when

$$
\boxed{d=p^b-1,\qquad 0\le b\le a.}
$$

Proof. By Theorem 2 closure is equivalent to D_p(d,d)=d. If d=0 this is immediate. Otherwise let j be its highest nonzero digit. If twice that digit is below p, the output digit at j strictly increases; so closure is impossible. If it is at least p, the entire suffix at and below j saturates to p−1. Equality with d holds exactly when d=p^(j+1)−1. Conversely these depths are unchanged by saturated addition. QED.

In fact V_(p^b−1) is precisely the space of functions depending only on the lowest b digits of the clock index: Lucas's theorem proves inclusion, and both spaces have dimension p^b. The result classifies closure of these initial comparative spaces, not every subalgebra of the function algebra.

The digit formula determines precisely when a general bounded product can be represented by its retained Root String column. A depth D allows D+1 Newton boundary values to determine the entire result. This is a statement about the full product span; particular products can be represented more compactly. It supplies no claim of faster multiplication, unbounded compression, or increased independent storage.

## 7. Fresh exact verification

The following Python 3 standard-library script was executed on 15 December 2026. Its oracle evaluates every tested binomial String at every position, multiplies the samples, and determines the actual degree by successive modular differences. It does not use the digit formula to generate the expected observations.

~~~python
from math import comb
from itertools import product
from collections import Counter

def digits(n,p,a):
    return [(n//p**j)%p for j in range(a)]
def cap(ds,p,a):
    s=[sum(v) for v in zip(*(digits(d,p,a) for d in ds))]
    h=max((j for j,t in enumerate(s) if t>=p),default=-1)
    return sum((p-1 if j<=h else t)*p**j for j,t in enumerate(s))
def top(v,p):
    k=-1;j=0
    while v:
        if v[0]%p:k=j
        v=[(b-a)%p for a,b in zip(v,v[1:])];j+=1
    return k
counts=Counter()
for p,a in [(2,1),(2,2),(2,3),(2,4),(2,5),(2,6),
            (3,1),(3,2),(3,3),(5,1),(5,2),(7,1),(7,2)]:
    N=p**a
    V=[[comb(t,i)%p for t in range(N)] for i in range(N)]
    R=[[0]*N for _ in range(N)]
    for i in range(N):
        for j in range(N):
            k=top([x*y%p for x,y in zip(V[i],V[j])],p)
            expect=sum(min(p-1,u+v)*p**l for l,(u,v)
                       in enumerate(zip(digits(i,p,a),digits(j,p,a))))
            assert k==expect
            R[i][j]=max(k,R[i-1][j] if i else 0,
                        R[i][j-1] if j else 0)
            assert R[i][j]==cap([i,j],p,a)
            counts['basis_products']+=1
            counts['class_bounds']+=1
    for d in range(N):
        for e in range(N):
            for f in range(N) if N<=9 else [0,1,N//2,N-1]:
                assert cap([R[d][e],f],p,a)==cap([d,e,f],p,a)
                counts['triple_bounds']+=1
for p,a in [(2,3),(3,2),(5,1)]:
    N=p**a
    V=[[comb(t,i)%p for t in range(N)] for i in range(N)]
    for d in range(N):
        peaks=[-1]*(p-1)
        for cs in product(range(p),repeat=d+1):
            v=[sum(c*V[i][t] for i,c in enumerate(cs))%p
               for t in range(N)]
            for r in range(1,p):
                peaks[r-1]=max(peaks[r-1],top([pow(x,r,p) for x in v],p))
                counts['power_vectors']+=1
        assert peaks==[cap([d]*r,p,a) for r in range(1,p)]
        counts['power_bounds']+=p-1
print(counts)
~~~

Executed result:

~~~text
Counter({'power_vectors': 75176, 'triple_bounds': 38332,
'basis_products': 9379, 'class_bounds': 9379, 'power_bounds': 46})
~~~

All assertions passed. The 75,176 power evaluations contribute to 46 independently checked maximum-depth bounds; they are not each separate predicted equality assertions. The three-factor checks compare the closed formula to the iterative rule with the first pair bound independently obtained from sample products. They are not 38,332 full independent three-factor enumerations. The exhaustive power tests cover scalar powers, not every possible outer polynomial; the latter conclusion follows from interpolation and polarization. The displayed code is a formatting-equivalent version of the executed script.

## 8. Literature, scope and research positioning

* *An Efficient Algorithm to Compute the Linear Complexity of Binary Sequences*, Mathematics 10 (2022), article 794, https://www.mdpi.com/2227-7390/10/5/794 . The binomial sequence basis and its highest-index/recurrence-order relationship are prior mathematics.
* *A new algebraic approach to binary sequences and Boolean functions*, Applicable Algebra in Engineering, Communication and Computing (2026), https://doi.org/10.1007/s00200-026-00736-7 . Related binary binomial representation and Boolean function theory.
* *The Schur product of evaluation codes and its application to CSS-T quantum codes and private information retrieval*, https://doi.org/10.1007/s40314-026-03667-8 . Related general product-space and monomial evaluation theory.
* Prime Framework public preprints 005 and 008, and specialist M002 and M010, https://github.com/KromeMint/Published-For-Public-Review . These supply the comparative boundary reconstruction, golden prime-field setting, ordered recurrence products and periodic difference framework.

The classical Newton and Lucas identities, repeated-root cyclic modules, polarization and Schur products are established. We do not claim them as new. The specific contribution here is the exact highest-overflow suffix saturation formula for initial cyclic Newton spaces, its independent-factor extension, sharp fixed scalar outer-function composition bound and explicit comparative proof. Targeted literature searches located substantial adjacent mathematics, but were not exhaustive and did not establish priority for these statements. A comparison with the recent binary and nonbinary binomial-sequence literature and repeated-root cyclic code product theory is a natural reviewer task.

This is a standalone mathematical preprint, AI-assisted synthesis and exact verification, not peer reviewed. No physical, cryptographic or hardware performance claim is made.

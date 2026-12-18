# Prime-selective comparative gates: depth scheduling, forced coupling, and native coordinate recovery

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M044 · 18 December 2026 · Version 1.0  
AI-assisted mathematical development and exact computational audit.

## Abstract

[M043](M043_Universal_Prime_Emergence_and_Golden_Transfer_Pencil.md) proved universal prime-power emergence for a three-generator binary icosian word and the complete Smith valuation law for primes greater than five. We convert that result into a selective arithmetic gate with an exact finite scheduling criterion, prove unavoidable coupling between some distinct primes, and construct fixed native coordinate anchors for reconstruction at all primes on its even Fibonacci branch. A finite integer certificate gives four signed null directions with coefficients in $\{0,\pm1\}$, and the same four additional state coordinates suffice at every activated prime greater than five. The ambiguity submodule is explicitly generated at arbitrary target valuation. A native example activates $13^3$ while preserving seventeen specified guard prime components after baseline anchoring; activation of 29 is unavoidable in this family whenever 13 is active. We demonstrate exact coordinate recovery, ambiguity injection, and composite-modulus roundtrips on the 120-state carrier, including its golden-quaternion labeling.

## 1. Gate definition and inherited obstruction law

Use the binary icosian elements $a,b,c$ of orders 3, 5, 3 specified in M043. With $c_n=b^n c b^{-n}$ and $D_g=P_g-I$, define the word
$$
 M_n=D_{c_n}D_b^{2n}D_a,\qquad n\ge1.
$$

The output permutation $P_b^n$ can be removed, leaving $D_c S^n D_a$, where $S=P_b+P_b^{-1}-2I$. In the regular 120-state action the rational rank is always 80. M043 gives, at every prime $p>5$, the 80 finite valuations (including unit valuations zero)
$$
 \{0^{[72]},v_p(Z_n)^{[4]},v_p(H_n)^{[4]}\},
$$

and 40 free zero Smith entries. Here
$$
 Z_n=\begin{cases}F_nL_{n+1}&n\text{ even},\\L_nF_{n+1}&n\text{ odd},\end{cases}
 \qquad
 H_n=\begin{cases}7+3L_{n-1}^2&n\text{ even},\\7+15F_{n-1}^2&n\text{ odd}.\end{cases}
$$

A prime is **clear** if both factors are units there, and **active** otherwise. Clear does not mean globally invertible: all words have 40 free directions, which must be removed by baseline anchors. Active primes give predictable extra ambiguity. The gate is selective relative to a specified set of guard primes, not necessarily to all primes.

## 2. Complete finite criterion for selectivity

For $p>5$ put $Q=\begin{pmatrix}1&1\\1&0\end{pmatrix}$ and let $\tau_p$ be its multiplicative order modulo $p$ (the Fibonacci period). The identity $Q^n=F_nQ+F_{n-1}I$ shows that this is exactly the first return of $(F_n,F_{n+1})$ to $(0,1)$. It is even, because $\det Q=-1$ and $p$ is odd. Thus it preserves both the sequence residues and the parity of $n$.

Let $R_p\subset\mathbb Z/\tau_p\mathbb Z$ be the set of active depth-index residues:
$$
 R_p=\{i:Z_iH_i\equiv0\bmod p\}.
$$

At residue zero evaluate any positive multiple of $\tau_p$. More directly, if $(f,g)=(F_i,F_{i+1})$ modulo $p$, the residue conditions can be computed without representing large integers:
$$
 (Z_i,H_i)\equiv
 \begin{cases}
 (f(2f+g),\,7+3(3f-g)^2),&i\text{ even},\\
 ((2g-f)g,\,7+15(g-f)^2),&i\text{ odd}.
 \end{cases}
$$

**Theorem 1 (finite selective-depth criterion).** For any finite set of target primes and guard primes, the allowable indices are exactly the simultaneous residue solutions with $n\bmod\tau_p\in R_p$ for each target and $n\bmod\tau_q\notin R_q$ for each guard. If positive target valuations or exact valuations are prescribed, replace the corresponding target period by the order of $Q$ modulo a sufficient prime power and select its residue set using the same factor equations. A fixed final generator $c_n=c$ is enforced by the additional congruence $n\equiv0\bmod5$.

This is an exact effective criterion by M043 and finite Fibonacci recurrence. To solve the resulting finite constraints, intersect allowed residue sets with generalized Chinese remaindering: residues $a\bmod m$ and $b\bmod n$ combine if and only if $a-b\equiv0\bmod\gcd(m,n)$, in which case the intersection is a unique residue modulo $\operatorname{lcm}(m,n)$. Induction gives a complete residue set modulo the joint period or certifies that it is empty. There is no claim that enumeration of joint residues is always practical; the period or number of classes may become large.

### Directional forced coupling

Prime $p$ **forces** prime $q$ within this family if every depth at which $p$ is active also activates $q$. With $d=\gcd(\tau_p,\tau_q)$, Theorem 1 gives an especially small certificate:
$$
 \boxed{p\Rightarrow q
 \quad\Longleftrightarrow\quad
 \operatorname{pr}_d(R_p)\cap
 \operatorname{pr}_d((\mathbb Z/\tau_q\mathbb Z)\setminus R_q)=\varnothing.}
$$

Indeed a depth activating $p$ and clearing $q$ exists exactly when one active target residue and one clear guard residue agree modulo $d$. A congruence solution has a positive representative.

For example the exact profiles are:
| Prime | Period | Active residues |
|---:|---:|---|
| 13 | 28 | 0, 13, 14, 27 |
| 29 | 14 | 0, 6, 7, 13 |
| 17 | 36 | 0, 17, 18, 35 |
| 19 | 18 | 0, 8, 9, 17 |

Therefore 13 forces 29, and 17 forces 19, at *every* depth in the M043 family, with either parity and any allowed output registration. The first implication is directional: $n=6$ activates 29 and clears 13. The exhaustive period calculation on the 43 primes $7\le p<200$ gives 33 nontrivial directed forced pairs (complete list in the companion output). These are finite census data, not an assertion for every prime.

There is also a structural restriction on the fixed-generator mode. If $5\mid n$, prime 11 is always active: the exact period modulo 11 is 10 and its active residues include both 0 and 5. Equivalently $F_{10}$ and $L_5$ contain 11. Thus the moving final generator, which has only five possibilities, can be important for guard selection. Other native word families are not subject to this particular impossibility result; M042 already gives a 13-active word whose Smith torsion has no 29.

## 3. Exact prescribed-valence scheduling on the Fibonacci branch

For the even branch, suppose $p\mid F_n$. M043 shows $v_p(Z_n)=v_p(F_n)$ and $v_p(H_n)=0$. There are exactly four equal nonunit local factors. Let $r_p$ be the first positive index with $p\mid F_{r_p}$, and $\epsilon_p=v_p(F_{r_p})$. Then
$$
 v_p(F_n)=
 \begin{cases}
 0,&r_p\nmid n,\\
 \epsilon_p+v_p(n/r_p),&r_p\mid n.
 \end{cases}
$$

This is the classical Fibonacci valuation law; for completeness, if $p\mid F_r$ then $Q^r=sI+F_rQ$ with $s$ a unit. The first index $r_p$ is the order of $Q$ modulo scalar matrices, so all such indices are multiples of it. In the binomial expansion for $(sI+F_rQ)^m$ with $p\nmid m$, the first off-scalar coefficient has valuation $v_p(F_r)$ and higher terms have greater valuation. Raising to $p$ increases the valuation by exactly one, since the first off-scalar term gains one factor of $p$, while every higher term has strictly larger valuation for odd $p$. Repeating gives the formula. The coefficient of $Q$ in each successive power is precisely the corresponding Fibonacci number.

For exact exponent $e\ge\epsilon_p$, put
$$
 d=\operatorname{lcm}(2,r_p p^{e-\epsilon_p}),
 \qquad n=ds,\quad p\nmid s.
$$

Then the target has exactly four $p^e$ factors. In fixed-generator mode replace 2 with 10 in the lcm. The formula is exact because $p>5$ and $p\nmid r_p$ (the ratio-of-roots argument in M043 gives $r_p\mid p-(5/p)$). Below $\epsilon_p$ exact positive valuation is impossible on this branch. For a guard $q$, test $ds\bmod\tau_q$ against its bad residue set. Equivalently use the reduced period $\tau_q/\gcd(d,\tau_q)$ in the variable $s$. The condition $s\not\equiv0\bmod p$ is another finite residue constraint. This produces a complete finite scheduling criterion for the exact Fibonacci target exponent and finite guards, without forming high-depth matrices. A bounded search for small $s$ can find useful schedules, but its failure alone does not establish impossibility; only the exact residue condition or a structural obstruction does.

If $r_q\mid d$ for any guard then the even Fibonacci branch necessarily activates it, irrespective of $s$. This is an immediate obstruction in addition to the full-period criterion above.

## 4. A depth-programmable native anchor set

Fix the lexicographic state labels, input/output cycle roots and regular pencil $X,Y$ of M043. Let $U$ be the unimodular 80-by-80 map from root-zero input coordinates to the nonroot coordinates of $D_a x$. Its invertibility over the integers follows by telescoping each oriented order-three cycle from its root. In those coordinates the register-corrected word is
$$
 (uX+vY)U,\qquad u=A_n,\quad v=-A_{n-1},
$$

with $A_n$ as in M043. For an even branch with $p\mid F_n$, $u\equiv0\bmod p$ and $v$ is a unit, so the reduced matrix is $vYU\bmod p$, independent of depth apart from a unit multiplier.

The finite native certificate is as follows. Enumerate cycles of $a$ and $c$ starting at their least sorted state index; enumerate cycles by increasing least index. Concatenate their nonroot coordinates as in M043. Let
$$
 J=\{0,1,\ldots,73,75,77\},\qquad C=\{75,77,78,79\}
$$

be zero-based output row and input column indices in the respective 80-dimensional coordinate systems (both lists explicitly recorded by the audit). If $E_C$ selects those four input columns, then the integer matrix
$$
 B=\begin{pmatrix}(YU)_{J,:}\\ E_C\end{pmatrix}
$$

has absolute determinant
$$
 \boxed{|\det B|=3^{10}5^{65}.}
$$

The numerical certificate is computed by selecting independent rows/columns of $YU$ over the rationals and reducing the resulting matrix exactly. It is independently reproducible by the audit. In particular the determinant is a unit in *every* $\mathbb Z_p$ with $p>5$. The input column indices correspond to the four ordinary native input state labels 109, 99, 94, 114; in the exact golden-quaternion labeling certified by M042/M043 they are 54, 76, 39, 116.

**Theorem 2 (uniform coordinate recovery).** On an even Fibonacci-active branch, 40 cycle-root input readouts and those same four additional input state readouts suffice for unique reconstruction modulo $p^k$ for every $p>5$ and every $k\ge1$. This is sharp.

Subtract each known root constant from its cycle to obtain the 80 unknown root-zero input coordinates. From the observed output remove $P_b^n$ and read the 76 selected nonroot output coordinates $J$. Add the four known root-relative input readouts. The augmented square matrix reduces mod $p$ to the matrix $B$ with its first 76 rows multiplied by the unit $v$. Hence it is invertible over $\mathbb Z/p^k\mathbb Z$ for all $k$. The M043 modular nullity is 44, proving the lower bound for scalar linear anchors. At a clear prime, 40 roots and the full 80 nonroot output readouts suffice, since the registered transfer is invertible. This is a statement about ordinary coordinate readouts, not merely existence of arbitrary linear functionals.

For a composite modulus whose components are specified Fibonacci-active targets or clear guards, apply the local decoders and combine coordinate values by CRT. The same 44 input coordinates suffice across all those components; if all are clear, 40 suffice. The result assumes the modulus decomposition is known; it is not a factorization algorithm.

## 5. Explicit four-dimensional native ambiguity

The same certificate provides an integer basis $V$ of the root-zero nullspace of $YU$, normalized by the four extra anchors:
$$
 V=B^{-1}\begin{pmatrix}0_{76\times4}\\I_4\end{pmatrix},
 \qquad YUV=0,\quad E_CV=I_4.
$$

Remarkably in this labeling **every entry of $V$ is $0$ or $\pm1$**, exactly checked and recorded in the audit. In particular no division is needed to encode vectors in these four null directions. The dimension and the determinant certificate prove the following full modular description, not merely four examples.

At an even Fibonacci-active prime with $e=v_p(F_n)>0$, fix the 40 root values. For modulus $p^k$ all output-equivalent variations of the remaining input are precisely
$$
 \boxed{\delta x=p^{\max(0,k-e)}V\alpha\bmod p^k,\quad
 \alpha\in(\mathbb Z/p^{\min(k,e)}\mathbb Z)^4.}
$$

Indeed $(uX+vY)UV=uXUV$ and $p^e\mid u$. Each displayed variation is therefore annihilated. Since $E_CV=I_4$, there are exactly $p^{4\min(k,e)}$ distinct variations. This is the entire residual kernel because M043 gives that kernel size after the baseline roots are fixed. The extra four anchors record these degrees of freedom. The signed basis and its four anchor coordinate values are independent of depth and target prime.

This is a controlled information-loss and recovery mechanism. With known composite components one can write a variation on an active prime-power component and zero on clear guards using CRT; the original output remains unchanged, while the four anchor values distinguish the variations. It does **not** create additional physical memory capacity or make information unrecoverable to an observer with the required anchors. It is not a confidentiality claim.

## 6. Concrete selective gate and recovery experiment

The target $13^3$ has $r_{13}=7$, $\epsilon_{13}=1$, so the even branch has step $d=2\cdot7\cdot13^2=2366$. For the following 17 guards the first multiplier $s=1$ fails (19 activates), and $s=2$ succeeds:
$$
 n=4732,\qquad 2n=9464.
$$

| Component | Result |
|---|---|
| 13 | Four factors with valuation exactly 3 |
| 29 | Four factors with valuation exactly 1; forced coupling |
| 7, 11, 17, 19, 23, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79 | All 80 finite factors are units |

This chooses the least multiplier in the stated even Fibonacci schedule, not the least depth among all possible comparative words. The 19 local Smith predictions (target, companion, and 17 guards) are independently checked against the actual 120-by-120 modular word.

Modulo $13^5$, with the 40 roots set, the residual kernel has exactly $13^{12}$ elements. In the known composite register
$$
 \boxed{m=13^5\,7^2\,11^2\,17^2=636203500933,}
$$

the same $13^{12}$ root-anchored ambiguity remains and the three guard components have no extra ambiguity. Six independent random full 120-coordinate roundtrips recover the state exactly using actual modular word measurements, root values, four fixed extra input values, local unit-elimination decoders and CRT. The golden-coordinate version uses the transported anchors and actual native quaternion left-action permutations. Explicit nonzero ambiguity variations are also tested, keeping both output and baseline roots unchanged.

The recorded alternative schedules include $13^1$ at $n=322$ against the same guards, and $7^1$ at $n=472$ against every other prime from 7 through 79.

## 7. Audit and implementation boundary

The [audit](verification/m044_audit.py) and [recorded output](verification/m044_audit_results.json) give the complete certificate, signed 80-by-4 basis, root order and output row selection, forced-coupling census and direct tests. Run with the previously published M040–M043 helpers, NumPy and SymPy:

    python Specialist_Mathematics/verification/m044_audit.py

| Check family | Count |
|---|---:|
| Fibonacci period residue checks | 5514 |
| Directed prime-pair CRT checks | 1806 |
| Exact anchor determinant and signed basis certificate | 1 |
| Selective schedule examples | 3 |
| Same-anchor direct prime recovery checks | 236 |
| Targeted direct coordinate recoveries | 54 |
| Explicit ambiguity writes | 54 |
| Direct local Smith checks for the main schedule | 19 |
| Composite local coordinate recoveries | 24 |
| Composite CRT roundtrips | 6 |
| Golden-coordinate recoveries | 12 |
| **Total** | **7729** |

All assertions passed. Direct modular words are evaluated using exact cyclic polynomial powering modulo $x^5-1$, not by materializing extremely large integer powers. The schedule and valuation tests can use Fibonacci fast doubling in logarithmically many modular operations in the index. These are compact algebraic evaluation methods, not a hardware benchmark: physically executing every comparative tick has a different cost, and decoder work and anchor readout must be counted in any implementation. The period-intersection scheduler may be costly for many large guard primes. No speedup over conventional arithmetic or practical factoring has been established.

This study covers primes greater than five, the exact M043 family, and uniform anchor recovery on its even Fibonacci branch. The $H_n$-only branch and the case in which both factors are active may need different extra anchors. Other native families may break specific forced couplings; the implication results here do not preclude that. Small-prime individual obstructions remain as in M043.

Classical background: [Lengyel, The order of the Fibonacci and Lucas numbers](https://www.fq.math.ca/Scanned/33-3/lengyel.pdf), [integer Smith normal form](https://wstein.org/books/ant/ant/node10.html). The contributions here are the selective native scheduling, coupling criterion, fixed coordinate certificate and explicit ambiguity basis.

# Guarded 13-adic depth lifting: equivariant prime decoupling and a six-direction native gate

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M045 · 18 December 2026 · Version 1.0  
AI-assisted mathematical development and exact computational audit.

## Abstract

[M044](M044_Prime_Selective_Comparative_Gates_and_Anchored_Recovery.md) established exact prime scheduling and a forced coupling: in the particular three-generator family of M043, activating prime 13 necessarily activates prime 29. We break that coupling at arbitrary prescribed precision by a different native word of orders 3, 10, 3, using the three fixed elements first identified in M042. The rank-80 regular-carrier transfer has a rank-74 reduction at 13. Its six-dimensional kernel and cokernel have a one-dimensional equivariant intertwiner space; the first depth derivative of the Schur obstruction is an invertible intertwiner. We prove a depth-lifting theorem: a single 13-adic digit cancels the whole six-dimensional obstruction at every successive precision. A unique 13-adic depth root classifies the entire guarded progression. For every positive integer $e$ there is a depth with exactly six factors of valuation $e$ at 13 and no torsion at 29. An extended progression preserves all eighteen other primes from 7 through 79 for the constructed depths. Forty baseline cycle-root readouts plus six fixed additional native coordinates suffice for exact recovery, and the ambiguity submodule is explicitly parameterized. The proof is valid at arbitrary precision; finite exact certificates, direct local Smith calculations through exponent twelve, and golden-coordinate reconstructions accompany it.

## 1. Alternative native word and problem

Let $P_g f(v)=f(g^{-1}v)$ and $D_g=P_g-I$. Work with the regular 120-state action of $2I\cong SL(2,5)$ on the lexicographically sorted determinant-one matrices modulo five. Fix the elements of orders 3, 10, 3 from [M042](M042_Ordered_Comparative_Words_and_Cycle_Interface_Obstructions.md):
$$
 a=\begin{pmatrix}3&1\\2&1\end{pmatrix},\quad
 b=\begin{pmatrix}4&0\\2&4\end{pmatrix},\quad
 c=\begin{pmatrix}4&4\\1&0\end{pmatrix}.
$$

Use the word $M(r)=D_cD_b^rD_a$ for positive integer $r$. Unlike M043, all three generators remain fixed, without conjugating the last generator. The M042 example $r=1$ has exact Smith form
$$
 1^{[66]},\quad3^{[8]},\quad39^{[2]},\quad936^{[4]},\quad0^{[40]},
$$

where brackets specify multiplicities. Thus at 13 there are six factors of valuation one, and at every other prime greater than five all eighty finite factors are units. The question is whether it is possible to raise the 13-valence without activating 29, rather than merely finding a single decoupled example.

Each of $a,c$ has forty regular-action cycles of length three. Quotient the input by the forty-dimensional lattice of $a$-cycle constants, using the root-zero representative and one coordinate for each nonroot state. On the output, use the eighty nonroot coordinates of the saturated cycle-sum-zero image of $D_c$. Roots are the least sorted index in each cycle and cycles are ordered by root, with nonroot states in cycle order. In these coordinates the word is the integer square transfer $T(r)$ of size 80. The full word has the same finite Smith factors as this transfer, with 40 free entries appended when the transfer is rationally invertible. This quotient and output restriction are integral unimodular reductions.

## 2. Middle power periods and guarded phases

For any prime $q>5$ the middle $b$ action consists of 10-cycles, and $D_b$ is invertible on their cycle-sum-zero augmentation over $\mathbb F_q$. Its period $d_q$ can be computed exactly in $\mathbb F_q[x]/(x^{10}-1)$:
$$
 (x-1)^{d_q}=1-\frac1{10}\sum_{i=0}^9 x^i.
$$

The right side is the projector $E$ onto the augmentation sector. The constant sector is killed by every positive comparative depth. The polynomial formula is faithful on a 10-cycle, so this is the least period of the middle action on the augmentation. The order divides $q^{\operatorname{ord}_{10}(q)}-1$: all tenth roots of unity lie in the field of that degree and are distinct. Starting with this bound, repeated prime-factor removal and exact cyclic polynomial powering computes and certifies the least order. The audit obtains:
$$
 d_{13}=1680,\qquad d_{29}=280.
$$

In particular set $p=13$, $L=1680$. Then all $r=1+Ls$ with integer $s\ge0$ satisfy $T(r)\equiv T(1)\bmod p$ and $T(r)\equiv T(1)\bmod29$. The latter reduction has rank 80, so the rational rank is 80 throughout the progression, and 29 is always clear. This phase is our basic guarded phase. We shall later extend the simultaneous guard set.

## 3. Equivariant depth-lifting lemma

The following applies to a finite permutation action and positive middle powers, whenever the domain and codomain transfer lattices have a commuting symmetry action, as here. Work over $R=\mathbb Z_p$ for odd $p$ not dividing the middle order. Let $L$ be a positive multiple of its augmentation period modulo $p$, and suppose that $T(r)$ is expressed in fixed integral transfer coordinates. Let $r_0\ge1$ and consider $r=r_0+Ls$.

Choose fixed pivot rows and columns for the rank of $\overline{T}(r_0)$ modulo $p$, write the transfer in reordered blocks, and form the Schur complement
$$
 T(r)=\begin{pmatrix}A&B\\C&D\end{pmatrix},\qquad
 S(r)=D-CA^{-1}B .
$$

The pivot block $A$ is a unit matrix over $R$ in the sense of invertibility over $R$, not necessarily equal to the identity. It remains invertible throughout the guarded phase because the transfer mod $p$ is fixed. The Schur complement reduces to zero mod $p$. In the reordered coordinates the maps identifying its residual domain and range with the kernel and cokernel of $\overline T$ are
$$
 K=\begin{pmatrix}-\bar A^{-1}\bar B\\I\end{pmatrix},
 \qquad
 Q=\begin{pmatrix}-\bar C\bar A^{-1}&I\end{pmatrix}.
$$

These matrices are defined modulo $p$. For a commuting symmetry with input and output actions $G_{\rm in},G_{\rm out}$, the induced actions on the kernel and cokernel are $H_{\rm in},H_{\rm out}$ in these coordinates.

**Depth-lifting theorem.** Suppose the space of matrices $U$ such that $UH_{\rm in}=H_{\rm out}U$ for all the chosen symmetry generators is one-dimensional over $\mathbb F_p$, and suppose the depth derivative
$$
 J=\frac{S(r_0+L)-S(r_0)}p\bmod p
$$

is invertible. The quotient is well-defined in $R$ since both endpoint complements are divisible by $p$. Then there is a unique $\theta\in\mathbb Z_p$ with the following property: for every $k\ge1$,
$$
 S(r_0+Ls)\equiv0\bmod p^k
 \quad\Longleftrightarrow\quad s\equiv\theta\bmod p^{k-1}.
$$

If the transfer is rationally invertible throughout the phase, then the nonunit Smith valuations in the residual block at **every** nonnegative integer $s$ are all equal to
$$
 \boxed{1+v_p(s-\theta).}
$$

This is finite for such $s$.

### Proof: symmetry forces simultaneous lifting

Write the exact block elimination as
$$
 L_T T R_T=\operatorname{diag}(A,S),\quad
 L_T=\begin{pmatrix}I&0\\-CA^{-1}&I\end{pmatrix},
 \quad R_T=\begin{pmatrix}I&-A^{-1}B\\0&I\end{pmatrix}.
$$

These operations are integral over $R$. Equivariance of $T$ implies equivariance of the transformed diagonal matrix for the transformed input and output actions $R_T^{-1}G_{\rm in}R_T$ and $L_TG_{\rm out}L_T^{-1}$. Taking their lower-right blocks yields an exact intertwining equation for $S$. Their reductions modulo $p$ are precisely the fixed actions on kernel and cokernel described above. If $S$ is divisible by $p^k$, the reduced matrix $\beta=S/p^k\bmod p$ therefore lies in the one-dimensional intertwiner space.

### Proof: depth derivative at every precision

On the middle augmentation over $R$, $D_b^L=I+pG$ for an integral endomorphism $G$; on the full module replace the identity by the cycle augmentation projector $E$. Since $p$ is odd,
$$
 (I+pG)^{p^{k-1}t}\equiv I+p^k tG\bmod p^{k+1}
$$

for every $k\ge1$ and nonnegative digit $t$. This follows inductively by the binomial theorem. All positive middle powers already kill the constant sector. Hence for every depth in the phase
$$
 T(r+Lp^{k-1}t)\equiv T(r)+p^k t\dot T\bmod p^{k+1},
$$

with $\dot T$ fixed mod $p$ across the phase. Indeed the transfer difference is the appropriate restriction of $D_cD_b^r G D_a$, whose reduction does not vary when $r$ varies by multiples of $L$. Expanding the Schur complement and the inverse of the unit pivot block to first order gives
$$
 S(r+Lp^{k-1}t)\equiv S(r)+p^k t Q\dot T K\bmod p^{k+1}.
$$

The coefficient $Q\dot T K$ equals $J$ by the definition at $r_0$ and $k=1$. It is equivariant, either directly by this derivative map or by taking the difference of the normalized Schur matrices at level one. Thus $J$ spans the intertwiner space.

Whenever $p^k\mid S(r)$, its normalized obstruction $\beta$ is a scalar multiple of $J$. Exactly one digit $t\in\{0,\ldots,p-1\}$ cancels $\beta+tJ$. Every other digit makes $\beta+tJ$ invertible; all residual valuations are then exactly $k$. Starting at $r_0$, where $S$ vanishes mod $p$, induction proves a unique compatible digit sequence
$$
 \theta=t_1+p t_2+p^2t_3+\cdots
$$

and proves the equivalence and valuation formula. At precision $k$ the congruence contains all future depths with those initial digits, since changing $s$ by a multiple of $p^{k-1}$ leaves the transfer unchanged modulo $p^k$. If an ordinary nonnegative integer $s$ equaled $\theta$, its Schur block would vanish at all precisions and thus exactly over $R$, contradicting rational invertibility. This completes the proof.

## 4. Native finite symmetry certificate

As right regular permutations commute with left regular permutations, they induce integral input and output actions for the transfer quotient and image. A right multiplier sends a state indexed by $g$ to $gh$, so its action on the full input and output is known exactly. On the input quotient, subtract each new $a$-cycle root value; on the output restrict to the nonroot coordinates of the $c$-cycle-sum-zero image.

Use $r_0=1,p=13$. Modular elimination on $T(1)$ certifies rank 74, with pivot rows and columns 0 through 73 (zero based) and free rows and columns 74 through 79. The kernel and cokernel each have dimension six. For right multipliers $a,b,c$ form the induced six-dimensional actions $H_{\rm in},H_{\rm out}$ using $K,Q$ from Section 3. The three multipliers generate the full 120-element group, also exactly checked. Writing $U H_{\rm in}-H_{\rm out}U=0$ as linear homogeneous equations in the 36 entries of $U$ gives a coefficient matrix of rank **35 over $\mathbb F_{13}$**. Thus the intertwiner space has dimension one. The full right-action matrices and pivot orders are recorded as finite certificates.

At $L=1680$, the computed derivative modulo 13 is
$$
 J=\begin{pmatrix}
 2&11&6&0&7&4\\
 0&1&1&6&4&1\\
 4&11&7&1&11&1\\
 4&11&4&1&0&12\\
 2&7&12&3&6&1\\
 11&1&3&9&0&6
 \end{pmatrix}.
$$

Its rank is six. $S(1)/13\equiv 2J\bmod13$, so the first lift digit is 11. The certificates are constructed from the actual permutation word, fixed root quotient and pivot blocks using arithmetic mod $13^2$, not numerical eigenvalues. The auditor verifies all induced actions, intertwining and derivative rank. Consequently the depth-lifting theorem applies at every precision with no need for an assumption of irreducibility from a character table.

## 5. Universal 13/29 decoupling and exact depth law

The first twelve digits, in least-significant-first order, of the native 13-adic root for $L=1680$ are
$$
 (11,10,0,1,4,3,1,3,5,4,6,3).
$$

For every $e\ge1$, choose the first $e-1$ lift digits of $s$ and any digit at position $e-1$ other than the next lifting digit. This gives $r=1+1680s$ whose exact Smith valuations at 13 are
$$
 \boxed{0^{[74]},\ e^{[6]},\ \text{40 free entries}.}
$$

At 29 the 80 finite valuations are all zero. Thus M044's forced 13-to-29 coupling is decisively broken for arbitrary valuation by this alternative native word.

The first nonlifting digit minimizes the positive depth among this fixed progression with valuation exactly $e$. Examples (all directly checked by modular Smith reduction of the original 120-by-120 word):
| Desired 13 valuation | Least exact depth in the 1680 progression | At 29 |
|---:|---:|---|
| 1 | 1 | clear |
| 3 | 520801 | clear |
| 10 | 7178566795681 | clear |
| 12 | 1468054400420161 | clear |

The exact depth always admits the general bound $1+L(p^e-1)$, since only $e$ base-$p$ digits are necessary. This bound concerns comparative depth, not physically executed tick speed. The digit algorithm uses fixed-size matrix arithmetic at increasing modular precision and cyclic powering, so it need not materialize integer matrices with astronomically large entries.

## 6. Guard extension and all other primes through 79

For any finite guards $q$ with $q>5$, $q\ne13$ and $p\nmid d_q$, use a multiple $L'$ of $1680$ and all their periods that is prime to 13. Every guard is clear at $r=1$ by the exact M042 Smith form, hence remains clear throughout $1+L's$. The derivative scales by $L'/1680\bmod13$, a nonzero scalar, so the lift theorem holds. The audit includes a phase with $L'=1767719257920$, protecting sixteen such guards below 80.

More generally write $d_q=p^{j_q}d_q'$ with $p\nmid d_q'$ and take $L'$ a prime-to-$p$ multiple of 1680 and all $d_q'$. For a prescribed valuation $e\ge j_q+1$, the necessary first $j_q$ digits of $s$ are fixed by the 13-adic root. All such depths are congruent modulo $d_q$ once that prefix has been fixed. The guard state can therefore be checked once at that prefix. If it is clear, it remains clear for those higher valuations. At lower valuations one may test the admissible nonlifting digits. Unlike a simple period-lcm strategy, this does not destroy the derivative by multiplying the step by 13.

For the complete set of eighteen guards
$$
 7,11,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79
$$

choose $L'=5303157773760$. The exact period certificates give $d_q\mid13L'$ for every guard. The first lifting digit is 10; the prefix depth $r_2=53031577737601$ has rank 80 modulo **every** guard, checked directly. Therefore every lifted depth with valuation at least two is clear at all eighteen guard primes. For valuation one, $r=1$ already meets the requirement. The resulting least exact depth in this phase for each $e$ is certified by choosing the first nonlifting digit; tested through $e=12$. In particular **for every prescribed positive 13 valuation there exists a word of the same three fixed generators with all eighteen guards clear**. The proof does not assert that every depth with valuation one in this larger phase clears every guard, nor that primes outside the specified set are inactive.

## 7. Fixed coordinate decoder and six ambiguity directions

At all depths in these phases, the rank-74 pivot submatrix of $T(r)$ remains a unit modulo 13 and hence modulo every $13^k$. With 40 cycle-root readouts at the input, the remaining 80 input coordinates are root-relative. Supplement the 74 selected nonroot output coordinates by the six input coordinates indexed by free columns 74 through 79:
$$
 (96,94,85,101,90,116)
$$

in the exact sorted 120-state labels. The resulting square measurement matrix is invertible modulo 13 because its pivot block is; it stays invertible modulo every $13^k$. Thus 46 ordinary coordinate anchors suffice, and are necessary by nullity modulo 13. In the exact golden-quaternion labeling these six additional coordinates are $(85,39,53,38,73,7)$. At a clear guard only the 40 baseline roots are required; the 80 remaining output coordinates form an invertible transfer there. For known composite prime-power moduli, use local decoders and CRT.

For a depth with exact valuation $e$, define the six-column kernel-coordinate map over $\mathbb Z/13^k\mathbb Z$ using the actual pivot block:
$$
 V_r=\begin{pmatrix}-A^{-1}B\\I_6\end{pmatrix}
$$

in reordered columns. The full modular variation space after fixing the 40 roots is
$$
 \boxed{\delta x=13^{\max(0,k-e)}V_r\alpha\bmod13^k,
 \qquad\alpha\in(\mathbb Z/13^{\min(k,e)}\mathbb Z)^6.}
$$

Because $T V_r=(0,S)^T$ in the eliminated coordinates and the Schur block has precisely six valuations $e$, these variations vanish and exhaust the kernel. The free input coordinates are the six identity coordinates of $V_r$, so distinguish every variation. Unlike M044's particular signed basis, the remaining coordinates of $V_r$ can depend on depth and precision; the six coordinate readouts are fixed. The ambiguity is controlled within the existing state space, not a creation of new physical storage.

At $r=520801$, exact $e=3$, the audit verifies native and golden-coordinate direct recoveries, explicit ambiguity injections and full composite-register roundtrips modulo $13^5\cdot29^2=312257413$. Its 40-root-anchored ambiguity count is $13^{18}$. There is no residual ambiguity at 29 after its baseline roots are set.

## 8. Audit, reproduction, and scope

The [exact verifier](verification/m045_audit.py) reuses the M040–M043 permutation and Smith routines. It calculates the fixed period, equivariance and derivative certificates; constructs lifting digits; compares predictions against direct cyclic-polynomial powers of the actual word and modular Smith elimination; and tests recovery in the regular and golden 120-state coordinate actions. The [recorded output](verification/m045_audit_results.json) contains all periods, symmetry matrices, digits, guard prefix checks and examples.

| Check family | Count |
|---|---:|
| Baseline independent integer Smith | 1 |
| Exact symmetry certificate | 1 |
| Exact period certificates | 19 |
| Depth lift steps (three phases through exponent 12) | 36 |
| Direct high-depth local Smith comparisons | 36 |
| Arbitrary phase direct local Smith comparisons | 72 |
| Direct guard ranks at prescribed depths | 420 |
| Full guard prefix rank certificates | 18 |
| Native coordinate recoveries | 9 |
| Native ambiguity injections | 9 |
| Composite coordinate roundtrips | 5 |
| Golden high-depth Smith and guard comparisons | 5 |
| Golden coordinate recoveries | 6 |
| **Total** | **637** |

All assertions passed. Run from the repository root with Python, NumPy and SymPy:

    python Specialist_Mathematics/verification/m045_audit.py

Finite computations certify the starting matrix data and exercise the formula. The all-depth, all-positive-valuation conclusions follow from the induction theorem, not experimental extrapolation. Direct high-depth calculations use modular cyclic polynomial powering and arbitrary-precision integers where required. This does not count literal hardware ticks or establish a runtime advantage over conventional number-theoretic arithmetic. The general lifting criterion is conditional on the verified symmetry and derivative properties; it does not classify every prime, holonomy, or guard set. The complete 13-adic phase classification is specific to these certified progressions. Values at primes 2, 3, 5, and all unlisted guards are not classified here. No novel cryptographic security, factoring complexity, or physical memory capacity is claimed.

Classical background: [Schur complement and block elimination](https://mathworld.wolfram.com/SchurComplement.html), [integer Smith form](https://wstein.org/books/ant/ant/node10.html). The contribution is the equivariant depth-lifting mechanism, the native certificate, constructive guard extension and fixed coordinate recovery.

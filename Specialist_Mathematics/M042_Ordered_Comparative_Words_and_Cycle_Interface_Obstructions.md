# Ordered comparative words and cycle-interface obstructions

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M042 · 18 December 2026 · Version 1.0  
AI-assisted mathematical development and exact computational audit.

## Abstract

[M040](M040_Weighted_Forest_Higher_Noncommutative_Comparatives.md) and [M041](M041_Antipodal_Dyadic_Gluing_and_Full_Binary_Icosian_Reconstruction.md) classify stacked higher registered comparative measurements. Sequential composition is different: the loss channels of each stage interact with the transported outputs of later stages. We give an integral cycle-interface presentation of the kernel and cokernel of an arbitrary ordered word of finite permutation differences, including noncommuting and repeated factors. It replaces the word matrix by a strictly block-upper-triangular matrix of transported cycle constants and root-zero integrations; the presentations are isomorphic over every additive coefficient group. For two stages the obstruction is exactly an orbit-intersection matrix. For three stages a transported interface map on the kernel of one overlap matrix into the cokernel of the other supplies additional rank and torsion. On the binary icosian regular action, every unordered pair of nontrivial cyclic subgroups has overlap torsion supported only at 2, 3, and 5. Nevertheless, an explicit sequential word of orders 3, 10, 3 has six independent 13-primary torsion factors. Two further triples have identical adjacent overlap Smith forms but different final ranks. Thus the stacked-channel restriction on torsion primes fails for sequential noncommuting composition. The arbitrary-word theorem is integral and constructive; the native pair census and examples are exact finite calculations.

## 1. Ordered words versus stacked measurements

Let $X$ be a finite nonempty state set of cardinality $N$. For a permutation $g$ use the push-forward operator $P_g f(v)=f(g^{-1}v)$ and the comparative $D_g=P_g-I$. As in [M007](M007_Joint_Noncommutative_Comparative_Strings.md), registered ordered commutators can be represented in this form, with the effective permutation $x^{-1}y^{-1}xy$. Here we study a product in prescribed application order,
$$
 M=D_{g_s}D_{g_{s-1}}\cdots D_{g_1}.
$$

The first stage is $D_{g_1}$. All factors operate on the same state coordinates. A depth-$r$ factor $D_g^r$ is a run of $r$ repeated first-order factors, so the theorem covers any finite word of arbitrary positive run lengths. It does not assert that the expanded interface matrix is bounded independently of those lengths. The theorem for a stack of higher comparisons cannot be substituted for the theorem for their product: the product composes information losses rather than intersecting the input kernels.

We work with an arbitrary additive abelian coefficient group $A$ (with integer linear maps). Where Smith normal form is used, the coefficient lattice is $\mathbb Z$. In particular the identities do not require division, normalization or a scalar field.

## 2. Four integral maps of a cycle partition

For a single permutation $g$, enumerate its disjoint cycles $C=(v_0,\ldots,v_{L-1})$ with $g(v_j)=v_{j+1}$ cyclically. Pick $v_0$ as the root of each cycle. If there are $c_g$ cycles, define:
- $Q_g:A^X\to A^{c_g}$, sum of coordinates on each cycle.
- $K_g:A^{c_g}\to A^X$, extension of one constant to every state on its cycle.
- $E_g:A^{c_g}\to A^X$, insertion of one coordinate at each root and zero elsewhere.
- $A_g:A^X\to A^{c_g}$, readout of the root coordinates.

Here the symbol $A_g$ denotes the root readout map, not the coefficient group $A$. Define the root-zero integration map $R_g:A^X\to A^X$ by
$$
 (R_g y)(v_0)=0,\qquad
 (R_g y)(v_j)=-\sum_{\ell=1}^j y(v_\ell)\quad(1\le j<L).
$$

Because $(D_g x)(v_j)=x(v_{j-1})-x(v_j)$, direct telescoping gives
$$
 \boxed{D_gR_g=I-E_gQ_g,\qquad
 R_gD_g=I-K_gA_g.}
$$

Also $Q_gD_g=0$, $D_gK_g=0$, $Q_gE_g=I$, $A_gK_g=I$, $A_gR_g=0$, and $R_gE_g=0$. These identities hold even on a one-state cycle. In particular the image of $D_g$ consists exactly of its cycle-sum-zero outputs, and its kernel of cycle constants. When $Q_g y=0$, all solutions of $D_g x=y$ are
$$
 x=R_g y+K_g a,\qquad a\in A^{c_g}.
$$

This is the root-anchored periodic comparative integration used at first order in the previous papers, now retained as an interface at every stage.

## 3. The arbitrary-word interface presentation

Write $D_i,Q_i,K_i,R_i,E_i,A_i$ for the maps belonging to stage $i$, and $c_i$ for its number of cycles. Let $C=\sum_{i=1}^s c_i$. For each ordered pair of stages define the integer block
$$
 B_{ij}=\begin{cases}
 Q_iR_{i+1}R_{i+2}\cdots R_{j-1}K_j,&i<j,\\
 0,&i\ge j.
 \end{cases}
$$

The empty product for adjacent stages is the identity, so $B_{i,i+1}=Q_iK_{i+1}$. In addition define the output defect map $F:A^X\to A^C$ by
$$
 F(y)_i=Q_iR_{i+1}\cdots R_s y.
$$

When $i=s$ this is $Q_s y$. The full $C\times C$ interface matrix $B$ has all first block columns and last block rows zero. They can be suppressed when reducing the nonzero rectangular part $B_{\rm red}$, of dimensions $(C-c_s)\times(C-c_1)$; the omitted last block contributes $c_s$ free output directions to the cokernel.

**Theorem 1.** For every additive coefficient group, there are isomorphisms
$$
 \boxed{\ker M\cong\ker B,\qquad \operatorname{coker} M\cong\operatorname{coker} B.}
$$

For an observed final output $y$, a preimage exists exactly when
$$
 \boxed{Ba=-F(y)}
$$

is solvable in the stage-anchor coordinates $a=(a_1,\ldots,a_s)\in A^C$. Solutions correspond bijectively to all initial states by backward integration.

**Proof (backward reconstruction and kernel).** Let $x_i=D_i x_{i-1}$, with final $x_s=y$. The identities of Section 2 force
$$
 x_{i-1}=R_i x_i+K_i a_i,\qquad a_i=A_i x_{i-1}.
$$

Iterate them backwards, obtaining
$$
 x_i=R_{i+1}\cdots R_s y+
 \sum_{j=i+1}^s R_{i+1}\cdots R_{j-1}K_j a_j.
$$

The conditions $Q_i x_i=0$ for every $i$ are precisely $F(y)+Ba=0$. Conversely prescribe any $a$ satisfying those conditions and define all $x_i$ by the displayed backward recursion. Applying $D_i$ gives $D_i x_{i-1}=x_i-E_iQ_i x_i=x_i$; applying the root readout gives $A_i x_{i-1}=a_i$. Thus consistency is sufficient, and different anchor tuples determine different initial states, because the intermediate states and their roots are determined by $x_0$ and the forward word. Specializing to $y=0$ proves the kernel isomorphism.

**Proof (cokernel).** By the backward characterization, the kernel of the map $y\mapsto [F(y)]$ into $A^C/\operatorname{im} B$ is $\operatorname{im}M$. To prove surjectivity, choose an arbitrary $b=(b_1,\ldots,b_s)\in A^C$ and run a forward trajectory with prescribed injected root defects:
$$
 x_0=0,\qquad x_i=D_i x_{i-1}+E_i b_i.
$$

Then $Q_i x_i=b_i$. Since $R_iE_i=0$ we still have $x_{i-1}=R_i x_i+K_iA_i x_{i-1}$. Applying the same backward expansion shows $b=F(x_s)+Ba$ for $a_i=A_i x_{i-1}$. Hence every class $[b]$ is attained. The first isomorphism theorem gives the stated cokernel isomorphism. All constructions use only integer additions and signs.

The theorem includes arbitrary repeated permutations, mixed cycle lengths, identity factors and single-stage words. It also proves independence of all choices of cycle roots: the numerical entries of $B$ may change, but its kernel and cokernel invariants agree with those of the same word.

## 4. Exact ranks, Smith obstructions and anchors

Over any field, Theorem 1 gives the rank identity
$$
 \operatorname{rank} M=N-C+\operatorname{rank}B
 =N-C+\operatorname{rank}B_{\rm red}.
$$

Over $\mathbb Z$, if the nonzero Smith factors of $B_{\rm red}$ are $d_1\mid\cdots\mid d_r$, the word has $C-r$ free Smith entries and the same nonunit Smith factors. Its remaining nonzero factors are units, so the final list has exactly $N$ entries. Equivalently $M\oplus I_C$ and $B\oplus I_N$ have the same Smith form. This is a complete integral classification algorithm, not only a rank formula.

If a measurement modulo $q$ is consistent, the number of compatible initial states is
$$
 q^{C-r}\prod_{j=1}^r\gcd(q,d_j).
$$

For prime-power modulus $p^k$, the sharp minimum number of extra linear scalar anchors is $C-\operatorname{rank}_{\mathbb F_p}B_{\rm red}$, equal to the nullity of the word modulo $p$. Necessity follows from the subgroup of input vectors divisible by $p^{k-1}$; each anchor can remove at most one dimension there. Sufficiency follows by choosing nonpivot input coordinates of the word modulo $p$: the augmented measurement contains a full-rank minor that is a unit modulo $p^k$. The stage anchors of Theorem 1 are a constructive parameterization; they need not themselves be a minimum-size coordinate anchor set. For a general composite modulus, linear anchor readouts can be selected separately on each prime-power component and combined by the Chinese remainder theorem; the required number is the maximum of their local minima.

Constructing the interface involves successive integrations of cycle-constant columns without forming the full product $M$. Its dimensions depend on the total cycle count across stages. This can be substantially smaller than the state count for short words with long cycles, but may exceed the original $N\times N$ matrix for long words or short cycles. No universal runtime improvement or bounded-depth compression is claimed.

## 5. Two-stage theorem: overlap counts completely determine obstructions

For $M=D_2D_1$, Theorem 1 gives just one nonzero block,
$$
 B_{12}=Q_1K_2.
$$

Its entry in row cycle $U$ and column cycle $V$ equals the number $|U\cap V|$. If this overlap matrix is denoted by $J_{12}$, then
$$
 \boxed{\operatorname{coker}(D_2D_1)
 \cong \mathbb Z^{c_2}\oplus\operatorname{coker}J_{12}.}
$$

In particular its rank over any field is $N-c_1-c_2+\operatorname{rank}J_{12}$ and its nonunit Smith factors are precisely the overlap factors. This is a product statement and differs from the joint incidence reconstruction of M007.

For a regular group action, the cycles of $g$ are right cosets of $\langle g\rangle$. If two such cosets intersect, their intersection has exactly $|\langle g_1\rangle\cap\langle g_2\rangle|$ elements (translate a common element to the identity). Thus the overlap matrix is a scaled zero-one coset incidence matrix. Its Smith invariants depend only on the two cyclic subgroups, not their chosen generators. Reversing the stages transposes the overlap matrix, preserving the Smith invariants of the square word by Section 4.

## 6. Three stages: the transported interface obstruction

For three stages write
$$
 B_{\rm red}=
 \begin{pmatrix}
 J_{12}&Z_{13}\\
 0&J_{23}
 \end{pmatrix},\qquad
 Z_{13}=Q_1R_2K_3.
$$

The nonadjacent block is a transported cycle constant, not another bare overlap. For any coefficient ring there is an induced map
$$
 \overline Z:\ker J_{23}\longrightarrow\operatorname{coker}J_{12},
 \qquad v\longmapsto[Z_{13}v].
$$

Indeed $\ker J_{23}$ consists of third-stage constants that satisfy the middle cycle-sum condition, and $R_2$ transports those constants through the root-zero middle-stage integration. Changing middle roots changes this transported vector by a middle cycle constant; its image under $Q_1$ changes by a column of $J_{12}$, hence $\overline Z$ is root-independent.

**Theorem 2.** There is an exact sequence
$$
 0\longrightarrow
 (\operatorname{coker}J_{12})/\operatorname{im}\overline Z
 \longrightarrow\operatorname{coker}B_{\rm red}
 \longrightarrow\operatorname{coker}J_{23}\longrightarrow0.
$$

Projection to the lower block gives the surjection onto $\operatorname{coker}J_{23}$. A class in its kernel is represented by an upper-block vector after subtracting the image of a column with the required lower block. Such a representative is zero precisely when it is in $\operatorname{im}J_{12}+Z_{13}(\ker J_{23})$. This proves exactness. Over a field it implies
$$
 \boxed{\operatorname{rank}B_{\rm red}
 =\operatorname{rank}J_{12}+\operatorname{rank}J_{23}
 +\operatorname{rank}\overline Z.}
$$

The sequence need not split over the integers. Over a local principal ideal domain $\mathbb Z_p$, if both adjacent matrices have only unit nonzero Smith factors, their cokernels are free. The sequence splits at that prime because its final module is free; all torsion at that prime is therefore carried by the transported map $\overline Z$ between free modules. This makes new torsion possible even when neither adjacent stage pair has it.

## 7. Complete native two-channel prime-support census

Use the regular action of the 120-element binary icosahedral group $2I\cong SL(2,5)$. The exact element census is the one in M041. Its 49 cyclic subgroups include the trivial subgroup, one subgroup of order 2, ten of order 3, fifteen of order 4, six of order 5, ten of order 6, and six of order 10. There are $48\cdot49/2=1176$ unordered pairs of nontrivial cyclic subgroups, including repetitions.

By Theorem 1 and Section 5 it suffices to reduce their overlap matrices. Simultaneous group conjugation transports the pair of coset partitions by a permutation of states, and reversal transposes the matrix, so reduction once per orbit of unordered pairs gives the complete census. The [audit output](verification/m042_audit_results.json) records every representative, its orbit size, full overlap Smith histogram, and the direct original-word rank checks. The resulting prime supports of the nonunit factors are:

| Torsion prime support | Unordered pairs |
|---|---:|
| none | 76 |
| 2 | 572 |
| 3 | 275 |
| 5 | 57 |
| 2, 3 | 115 |
| 2, 5 | 21 |
| 3, 5 | 60 |
| **Total** | **1176** |

This is an exact finite census, not a universal theorem about arbitrary two-channel systems or other group actions. On this native regular carrier no first-order pair contributes torsion at a prime outside 2, 3, 5. Trivial subgroup factors give the zero word and no torsion.

## 8. Native counterexample: prime 13 emerges at the third stage

Use $SL(2,5)$ matrix labels (all entries modulo five) for the following elements in application order:
$$
 g_1=\begin{pmatrix}3&1\\2&1\end{pmatrix},\quad
 g_2=\begin{pmatrix}4&0\\2&4\end{pmatrix},\quad
 g_3=\begin{pmatrix}4&4\\1&0\end{pmatrix}.
$$

Their orders are 3, 10, 3; their regular-action cycle counts are 40, 12, 40. Thus $C=92$, and the reduced interface is a square $52\times52$ matrix. Both adjacent overlap matrices have the same nonzero Smith factors: eleven units and one factor 3. Over $\mathbb F_{13}$ both still have rank 12.

Exact integer Smith reduction of the interface and a separate exact Smith reduction of the original $120\times120$ product agree:
| Smith factor | Multiplicity in original word |
|---|---:|
| 1 | 66 |
| 3 | 8 |
| 39 | 2 |
| 936 | 4 |
| 0 | 40 |

The word therefore has rational rank 80, but rank 74 modulo 13. Since $39=3\cdot13$ and $936=2^3\cdot3^2\cdot13$, its 13-primary finite cokernel is exactly
$$
 \boxed{(\mathbb Z/13\mathbb Z)^6.}
$$

The transported-interface ranks identify where the loss occurs: $B_{\rm red}$ has rank 52 in characteristic zero and rank 46 modulo 13, hence by Theorem 2
$$
 \operatorname{rank}_{\mathbb Q}\overline Z=28,\qquad
 \operatorname{rank}_{\mathbb F_{13}}\overline Z=22.
$$

Neither adjacent pair loses any rank at 13. Because the adjacent cokernels are locally free there, the six 13-primary factors are genuinely generated by the transported third-stage interface. A consistent measurement modulo $13^k$ has $13^{40k+6}$ compatible states for all $k\ge1$, and 46 linear scalar anchors suffice and are necessary.

The audit also constructs the exact golden-quaternion 600-cell coordinates by M041's Hamilton-product implementation, verifies a group-label isomorphism on all 14,400 ordered pairs of group elements, and transports the exceptional word to that native coordinate carrier. The golden-coordinate interface Smith list agrees, with further direct modular checks of the original golden-coordinate word. This establishes that the arithmetic obstruction is independent of the auxiliary $SL(2,5)$ labeling.

This example shows why a prime support inferred solely from individual channel orders is insufficient for sequential words. In particular the restriction to 2, 3, and 5 in the stacked comparisons of M041 cannot be extended to composition. The appearance of 13 is an integral reconstruction obstruction, not a physical claim or a new group element order.

## 9. Adjacent Smith data do not determine a triple

Two further explicit regular-action words have order sequence $(6,5,4)$:
$$
\begin{array}{c|ccc}
 &g_1&g_2&g_3\\ \hline
 A&
 \begin{pmatrix}4&2\\1&2\end{pmatrix}&
 \begin{pmatrix}3&3\\2&4\end{pmatrix}&
 \begin{pmatrix}3&4\\0&2\end{pmatrix}\\
 B&
 \begin{pmatrix}3&4\\2&3\end{pmatrix}&
 \begin{pmatrix}1&2\\0&1\end{pmatrix}&
 \begin{pmatrix}3&2\\0&2\end{pmatrix}
\end{array}
$$

Both first overlap matrices are $20\times24$ with eleven unit factors, one factor 3 and eight zero entries; both second overlap matrices are $24\times30$ with six unit factors and eighteen zero entries. Yet exact reductions give:
| Word | 1 | 2 | 10 | 0 | Rational rank |
|---|---:|---:|---:|---:|---:|
| A | 64 | 7 | 1 | 48 | 72 |
| B | 64 | 4 | 0 | 52 | 68 |

The ranks of the transported interface are 8 and 4 respectively (the sum of the adjacent ranks is 18, and $N-C=46$). This is a direct demonstration that even complete adjacent Smith data and element orders do not determine the word's invariant factors. The longer-range blocks of Theorem 1 are necessary.

## 10. Reproduction

The companion [verification](verification/m042_audit.py) uses the published M040 and M041 helpers for exact group enumeration, integer Smith form and modular Smith elimination. The interface implementation uses cycle summation, constant extension and root-zero integration; the independent word matrix is formed by successive inverse-permutation row differences. The tests include exact integer Smith comparisons for general finite words, direct modular rank and modular length comparisons on the carrier, changed cycle roots, and forward trajectories with arbitrary injected root defects followed by backward recovery.

Run from the repository root with Python, NumPy and SymPy installed:

    python Specialist_Mathematics/verification/m042_audit.py

NumPy's modular rank operations use integer arithmetic at small moduli, not floating-point ranks. The full recorded results are given in [m042_audit_results.json](verification/m042_audit_results.json). The audit reports the following counted checks:

| Check family | Count |
|---|---:|
| Native two-channel conjugacy representatives: exact overlap Smith | 48 |
| Their direct original-word modular ranks | 288 |
| General words: independent integer Smith comparisons | 150 |
| Changed root choices: invariant lists | 150 |
| Native mixed words: direct modular ranks | 420 |
| Native mixed words: direct modular lengths | 280 |
| Constructive forward/backward trajectory checks | 440 |
| Explicit native examples: direct integer Smith comparisons | 3 |
| Exceptional golden-coordinate interface Smith comparison | 1 |
| Golden-coordinate word modular ranks | 150 |
| Golden-coordinate word modular lengths | 4 |
| **Total counted checks** | **1934** |

All assertions passed. The 1,176 pair classifications follow from the 48 representative reductions and exact orbit enumeration; the 14,400 verified golden-label multiplication identities are separately recorded, not added to this check count.

No random sampling is used to infer the exhaustive pair census; the subgroup orbit reduction and every orbit's exact Smith factors are recorded. Sampled finite words exercise the general theorem, whose proof covers all finite lengths.

## 11. Relation to the research corpus and limitations

M001 addresses stacked cyclic-coset tomography; M007 proves first-order joint reconstruction. M008 and M010 analyze periodic path moments and repeated single-cycle integration; M038 resolves its prime-power layer classification. M039–M041 develop integral higher stacked comparative reconstruction, including the binary antipodal obstruction. M042 instead gives a word-level kernel and cokernel presentation, the exact overlap specialization, the higher transported-interface sequence, and a native third-stage prime obstruction. These are not claims of new single-channel or stacked-channel results.

The theorem does not assume the word factors commute, and it gives an exact construction for every finite word of permutation differences. It does not give an arbitrary-run-length sublinear algorithm, a universal bound on the possible torsion primes of long words, a classification of all higher-length native words by a finite alphabet of obstruction types, or a classification of powers of raw unregistered ordered commutators. The 13 example establishes existence, not uniqueness of that prime or a minimum word length in every action. No literature-wide priority or physical interpretation is asserted.

Classical background: [integer Smith normal form and the classification of finitely generated abelian groups](https://wstein.org/books/ant/ant/node10.html); [binary icosahedral group / SL(2,5)](https://people.maths.bris.ac.uk/~matyd/GroupNames/97/SL%282%2C5%29.html). The cycle-interface identities, kernel/cokernel isomorphisms and exact sequence are proved directly in the text.

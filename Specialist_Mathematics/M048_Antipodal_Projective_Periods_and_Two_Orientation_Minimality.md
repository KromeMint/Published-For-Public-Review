# Antipodal projective periods and the two-orientation minimality theorem

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M048 · 19 December 2026 · Version 1.0  
AI-assisted mathematical development and exact computational audit.

## Abstract

[M047](M047_Three_Prime_Independent_Valence_and_Orientation_Obstructions.md) realizes arbitrary independent uniform nonnegative 11-, 13- and 29-primary valuations with sixteen guard primes clear using two selectable final comparators. We prove that **no single fixed native word of order sequence (3,10,3) can achieve this task**, even if only guard primes 31 and 59 are required clear. This obstruction is global within that word family, not merely an obstruction for the two endpoints selected in M047. Reduction by group automorphism, endpoint inversion, and simultaneous conjugation reduces all possibilities in the 120-state binary icosahedral carrier to twenty representative orientation pairs. An antipodal projective period reduces the complete three-target first-level rank census to 420 residues and the second 29-adic layer to 4060 residues. The resulting four obstruction classes exhaust the twenty representatives. A central-unit lifting argument also gives the exact central-projective period at every prime-power precision for each of the nineteen studied primes. The M047 construction is retained with half the previous selector stride, unchanged input anchors, and verified arbitrary-depth lifting. Thus two selectable word orientations are necessary and sufficient within the stated family and guard task.

## 1. Native carrier and equivalence of orientations

Let $G=2I\cong SL(2,5)$ with regular 120-state left permutation action $P_g$, and $D_g=P_g-I$. Here $I$ in a matrix expression denotes the identity operator. Consider **every** fixed word
$$
 M_{a,b,c}(r)=D_cD_b^rD_a,\qquad r\in\mathbb Z_{\ge1},\qquad
 (\operatorname{ord}a,\operatorname{ord}b,\operatorname{ord}c)=(3,10,3).
$$
As in M045–M047 the integral root-zero transfer $T_{a,b,c}(r)$ is $80\times80$; the original 120-dimensional word has forty baseline free directions. In the desired rational-rank-80 case, a target is active when its finite invariant factors include a nonunit at that prime. A uniform positive exponent means **all** of those nonunits have the specified valuation.

We first reduce the full family to a finite orientation census.

**Middle normalization.** An element $b$ of order ten in $SL(2,5)$ satisfies $b^5=-I_2$. Indeed $SL(2,5)$ has exactly one nonidentity involution: over characteristic five an involution is diagonalizable with eigenvalues $\pm1$, and determinant one excludes eigenvalues of opposite signs. Thus the minimal polynomial of an order-ten matrix is $(x+1)^2$ (not $x+1$). Every such matrix is conjugate under $GL(2,5)$ to
$$
 b_*= \begin{pmatrix}4&0\\2&4\end{pmatrix}.
$$
Conjugation by a general invertible matrix is a group automorphism of $SL(2,5)$; the induced regular-state permutation therefore preserves integer Smith data for the whole word. The audit enumerates all invertible $2\times2$ matrices modulo five and gives explicit normalizing witnesses for all 24 order-ten elements.

**Endpoint inversion.** Since $D_{g^{-1}}=-P_{g^{-1}}D_g=-D_gP_{g^{-1}}$, replacing $a$ by $a^{-1}$ multiplies the entire word on the input side by a signed permutation. Replacing $c$ by $c^{-1}$ similarly multiplies on the output side. These operations preserve each local Smith spectrum at every depth. Hence it suffices to choose each endpoint by its order-three cyclic subgroup, not by its particular generator.

In the lexicographically sorted determinant-one matrix enumeration the ten subgroup representatives, chosen as the lesser of each inverse pair, are
$$
 C=(4,9,14,19,27,31,39,43,53,59).
$$
Fix $b=b_*$, index 97. Simultaneous conjugation by a power of $b_*$ preserves the middle comparator and acts on both endpoint subgroups. Its two input-subgroup orbits, computed exactly by group multiplication, are
$$
 \{4,19,27,43,53\},\qquad
 \{9,14,31,39,59\}.
$$
Choose input generators with sorted indices 77 (the inverse of 43) and 9. For each, allow the output representative $c$ to range over all ten elements of $C$. Every original fixed word is thus equivalent, with all Smith valuations at the same positive depth preserved, to at least one of the twenty listed cases. We do not assert that these representatives are pairwise inequivalent under every possible additional symmetry; exhaustive coverage is sufficient.

## 2. Antipodal projective period

Let $z=b^5$ be the central antipode, of order two. For any prime $q>5$, the full middle action decomposes over $\mathbb Z_q$ into cycle constants and the augmentation of the ten-cycles. The projector onto the augmentation is represented on a ten-cycle by
$$
 E=1-\frac1{10}\sum_{j=0}^9 x^j,\qquad x^{10}=1.
$$
For positive middle powers the cycle constants are killed. On the augmentation, $D_b$ is invertible; the ordinary period $d_q$ in M045 is the order of $(x-1)$ in this ring with identity $E$.

Define the **central-projective period** $\rho_q$ to be the least positive integer $s$ such that
$$
 (x-1)^s=(u+v x^5)E
 \quad\bmod q,\qquad (u+v)(u-v)\ne0\bmod q.
$$
This condition is stronger than a projective rank repetition at an individual endpoint, and independent of either endpoint. The right-hand side is a central invertible operator on the augmentation, because $x^5=P_z$ and the two parity scalars $u+v,u-v$ are units. The set of powers satisfying the condition is a subgroup of the cyclic group generated by the augmentation comparator, so $\rho_q\mid d_q$. It can be found exactly by dividing prime factors from $d_q$ whenever the condition remains true. For the coefficients of $W=(x-1)^s$, take $u=W_0-W_1$, $v=W_5-W_1$ and check the entire polynomial identity. The companion audit verifies the minimality by rejecting division by each prime factor of $\rho_q$.

Because the antipode commutes with both outer comparators, the whole word transforms by the corresponding central unit:
$$
 M_{a,b,c}(r+\rho_q)=(u+vP_z)M_{a,b,c}(r)\pmod q .
$$
It follows that the rank at every orientation repeats with period $\rho_q$. The projective period need not be the least rank period of any particular transfer.

The certified periods for every prime under consideration are:

| Prime | Ordinary $d_q$ | Central-projective $\rho_q$ | Reduction $d_q/\rho_q$ |
|---:|---:|---:|---:|
|7|480|240|2|
|11|10|10|1|
|13|1680|420|4|
|17|2880|360|8|
|19|180|90|2|
|23|5280|2640|2|
|29|280|140|2|
|31|30|30|1|
|37|13680|3420|4|
|41|40|40|1|
|43|18480|3080|6|
|47|7360|3680|2|
|53|28080|7020|4|
|59|580|290|2|
|61|60|60|1|
|67|44880|22440|2|
|71|70|70|1|
|73|53280|6660|8|
|79|780|390|2|

### Exact projective period at higher precision

Fix $q>5$ and choose a lift $C=u+vP_z$ of the central unit from the projective condition. On the augmentation over $\mathbb Z_q$,
$$
 D_b^{\rho_q}=C(I+qH)
$$
for an integral endomorphism $H$ in the cyclic polynomial algebra. Since $C$ is central, the binomial expansion yields
$$
 D_b^{\rho_q q^{k-1}}\equiv C^{q^{k-1}}\pmod {q^k}
$$
on the augmentation. Consequently $\rho_q q^{k-1}$ is a universal period for the truncated local Smith data of every word orientation at precision $q^k$.

For the nineteen primes tabulated here the exact coefficient test proves that $D_b^{\rho_q}$ is **not** a central parity unit modulo $q^2$ on the augmentation. Equivalently $H\bmod q$ lies outside the two-dimensional subalgebra spanned by the augmentation identity and $P_z$. This subalgebra has a saturated lift: the two independent parity projectors $(1\pm P_z)E/2$ are integral over $\mathbb Z_q$ and their distinct parity scalars can be read off separately. For $n=\rho_q q^j t$ with $q\nmid t$, the binomial expansion gives
$$
 C^{-q^jt}D_b^n\equiv I+tq^{j+1}H\pmod {q^{j+2}}.
$$
Thus the first noncentral coefficient survives at precision $q^{j+2}$. Any central-projective exponent must be divisible by $\rho_q$ from the mod-$q$ condition. It is central modulo $q^k$ exactly when its quotient by $\rho_q$ is divisible by $q^{k-1}$. This proves the exact central-projective order
$$
 \boxed{\rho_{q,k}=\rho_q q^{k-1}}
$$
at every precision for all nineteen certified primes. Direct coefficient checks at precision two and three accompany the first-lift noncentrality check. This exact order refers to a power being central on the augmentation; the associated word Smith spectra may have a shorter period.

## 3. Forty-dimensional parity transfers

The rank census uses both native antipodal sectors rather than blindly building the full transfer at each depth. Each order-three cycle is paired with its antipodal cycle: a free antipodal involution cannot preserve a set of three vertices. Choose paired roots $v_0,zv_0$ and paired nonroots. There are twenty cycle pairs, with forty nonroot coordinates in one chosen half. For a nonroot representative $v$, the parity basis vectors are $e_v\pm e_{zv}$; output values are read from the corresponding chosen half of the final comparator's cycles. Each sign yields a $40\times40$ transfer
$$
 T_\pm(r)_{uv}=M(r)_{uv}\pm M(r)_{u,zv}.
$$
This identity follows directly by applying the word to the parity basis vector. Both input quotient and output augmentation are compatible with the central antipode; the paired roots ensure there is no extra root correction in the parity basis. Since two is a unit at every studied prime, the signed coordinate change is invertible over every $\mathbb Z_q$. Hence the rank defects of $T_+$ and $T_-$ add, and their truncated local Smith data form the multiset union for the full 80-dimensional transfer. The central-projective unit acts as separate scalar units in these two sectors.

The implementation evaluates the two sector matrices directly using the cyclic polynomial for $(P_b-I)^r$, not eigenvalue approximations. It additionally checks 240 independently constructed full transfer ranks against the parity calculation at selected depths across all twenty orientation cases.

## 4. Complete first-level obstruction census

For the targets $(11,13,29)$, the joint projective period is
$$
 \operatorname{lcm}(10,420,140)=420.
$$
For each orientation pair, calculate the two sector ranks independently at every representative of each target projective period, then combine the three profiles over the 420 joint representatives. This is 570 pairs of sector rank computations per orientation. The final mode is the indicator of positive defect at each prime.

Eight orientations have no representative in mode 110 at all (11 and 13 active, 29 clear). Since the rank period is exact as an upper bound, no positive integer depth for these words can realize that mode. This generalizes the M047 first-level obstruction beyond one endpoint.

The table in Section 6 identifies these eight rows by type A. The complete per-prime parity defect arrays and all eight mode counts for every orientation are in the exact certificate. In particular, the M047 original $a=77,c=116$ has the same spectra as $c=4$ by endpoint inversion; its count table is reduced by a factor four compared with the original 1680-residue census.

## 5. Second-level normalized digit obstruction

For remaining orientations, use the target constraint that 29 is active and **all** residual 29 factors have valuations at least two. The projective period bound at $29^2$ is
$$
 B_{29,2}=140\cdot29=4060.
$$
Both $\rho_{11}=10$ and $\rho_{59}=290$ divide 4060. Furthermore $\rho_{11}$ divides 140, so the 11 activation state is fixed by the 29 base representative.

Write $r=r_0+140t$ with $1\le r_0\le140$ and $0\le t<29$. For each active parity sector, choose a unit pivot block at $r_0$, form its Schur complement $S_\pm(r)$, and let $\lambda_\pm=u\pm v$ be the two projective scalar residues for 29. Choose their unit lifts as integer representatives. Normalize the sector transfer at $r_0+140t$ by multiplying by $\lambda_\pm^{-t}$. This does not change Smith data and makes the transfer mod 29 fixed. The normalized middle power has form $I+29H_\pm$ modulo $29^2$ in each sector, so the Schur derivative argument of M045 gives
$$
 \frac{\lambda_\pm^{-t}S_\pm(r_0+140t)}{29}
 \equiv \beta_\pm+tJ_\pm\pmod {29}.
$$
Here $\beta_\pm=S_\pm(r_0)/29\bmod29$ and
$$
 J_\pm=\big(\lambda_\pm^{-1}S_\pm(r_0+140)-S_\pm(r_0)\big)/29\bmod29.
$$
The derivatives need not be invertible. Enumerate all 29 digits and require zero normalized obstruction in every active sector; an inactive sector is already full rank. This is a complete test of the requested second-layer condition, because block elimination over the local ring makes the residual Schur complement exactly the nonunit block. Every canceling case is directly rechecked modulo $29^2$, and the rank at guard 59 is checked at its corresponding representative.

There are nine remaining representative orientations for which **no canceling digit has both 11 active and 59 clear**. These are type B in Section 6. Hence a uniform 29 exponent of at least two together with any positive 11 exponent necessarily violates the guard at 59 in those words, regardless of the 13 valuation.

Two other orientations have no canceling digit with **11 clear and 59 clear**, type C. For these, a uniform 29 exponent of at least two with 11 inactive necessarily violates 59.

This calculation has only one representative left, $(a,c)=(9,59)$. The complete first-level profile of that remaining orientation has precisely two representatives of mode 110 modulo 420: 121 and 331. Both have defect eight modulo guard prime 31. Since $\rho_{31}=30$ divides 420, this proves that every depth in mode 110 violates guard 31 for this orientation (type D). No deeper lift can change the rank obstruction at that guard.

## 6. Global classification and minimality

The following is the complete orientation obstruction certificate (sorted group labels):

| Input $a$ | Output $c=4$ | 9 | 14 | 19 | 27 | 31 | 39 | 43 | 53 | 59 |
|---:|---|---|---|---|---|---|---|---|---|---|
|77|A|B|C|A|A|B|B|A|B|B|
|9|B|A|A|B|C|A|A|B|B|D|

- **A (8):** Mode 110 is impossible at the first level.
- **B (9):** 11 active and uniform 29 exponent at least two imply 59 active.
- **C (2):** 11 clear and uniform 29 exponent at least two imply 59 active.
- **D (1):** Mode 110 implies 31 active.

**Global two-orientation minimality theorem.** There is no choice of three fixed elements of $2I$ with orders $(3,10,3)$ such that varying only their positive middle depth realizes every nonnegative uniform exponent triple at $(11,13,29)$ while maintaining clearance at both 31 and 59.

**Proof.** Normalize the middle comparator by a group automorphism and apply the inversion and joint conjugation reductions of Section 1. Its local Smith profiles must be those of some representative in the table. Type A cannot realize exponent triple $(1,1,0)$, since the first-level mode is impossible. Type B cannot realize $(1,0,2)$ with 59 clear. Type C cannot realize $(0,0,2)$ with 59 clear. Type D cannot realize $(1,1,0)$ with 31 clear. This exhausts the representative orientations. The requirement of all arbitrary triples is therefore impossible for any single fixed word in the family. QED.

Since M047 constructs two selectable words of these orders, with a common initial and middle comparator and two final orientations, meeting the stronger sixteen-guard requirement, the minimum number of fixed words needed to cover that task is exactly two. This is a minimality theorem for this **particular word family and task**: it does not forbid a single different order sequence, multiple independently variable middle powers, or a more general comparative polynomial.

## 7. Halved selector stride and unchanged exact recovery

M047 used the common step $L=16624319040$ to preserve all ordinary-period constraints. The target lifting lemma requires full ordinary target periods, but the guard constraints only care whether the guard transfer has full rank. Replace the periods for the guards by their antipodal projective periods:
$$
 L'=\operatorname{lcm}\left(d_{11},d_{13},d_{29},
       \{\operatorname{free}_{11,13,29}(\rho_q):q\text{ a guard}\}\right)
   =8312159520=\frac L2 .
$$
Here $\operatorname{free}_{11,13,29}$ removes all factors 11, 13 and 29. The three ordinary target periods divide $L'$; hence the original (un-normalized) lifting theorem applies. The sixteen guards now depend only on $s$ modulo the projective residual periods $\rho_q/\gcd(\rho_q,L')$, again all either one or a single target prime. The M047 eight bases remain unchanged. Each active first root digit for the new step is twice the corresponding old digit modulo its target prime; this also follows from the rechecked exact Schur derivatives. None is zero. The selected exact stopping residues are combined by CRT as before. The finite guard-prefix tests pass in every base phase, and the common six additional input coordinates still give unit-minor recovery with forty cycle-root readouts.

Thus the proof and the exact valuation coverage hold with the shorter step. This reduction halves the common progression stride, **not necessarily the least selected depth, the required bit complexity, or a physical execution time**; the CRT least representative depends on the step and the requested exponents.

## 8. Audit and reproduction

The exact computation verifies all 24 middle normalizations, the two five-element input subgroup orbits, nineteen central-projective period certificates and thirty-eight higher-precision period/nonperiod certificates, 11,400 target parity rank pairs, 8,400 joint mode classifications, 240 independent full transfer parity cross-checks, 8,729 normalized second-layer digit tests, and 413 exact canceling-digit and guard checks. It rechecks the exceptional guard 31 at both necessary residues.

The shortened-selector audit adds 12 symmetry/derivative/shared-anchor certificates, 144 successive lift steps, 152 guard-prefix checks, 54 direct local Smith or rank checks and 288 direct guard ranks across eighteen scheduled exponent triples, including simultaneous exponent 12. Nine additional full-word Smith comparisons at projective prime-power periods pass. The count across recorded categories is 29,948 operations; counts include classification operations and should not be interpreted as independent proofs or timing benchmarks.

From the repository verification directory:

    OPENBLAS_NUM_THREADS=1 python m048_audit.py > m048_audit_results.json

The previous audit modules are unmodified. [Audit source](verification/m048_audit.py) · [Exact certificates](verification/m048_audit_results.json).


# Native comparative information conservation and the exact H30 recurrence census

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 064 · 16 December 2026 · Publication milestone 100 (64 general and 36 specialist papers)

**Status:** Mathematical synthesis of 061–063 with a new full subperiod census and subgroup lifting obstruction. AI-assisted preparation; not peer reviewed. The IAM Compute implementation branch is unchanged.

## 1. Conservation theorem and scope

Let M be any additive abelian coefficient group. On the native 600-cell let E=M^1440 be the directed nearest-neighbor edge field. Let D be the collection of equal-length shortest-path contrasts. A gradient plus a common increment has form x_ij=h_j-h_i+c. Denote the subgroup of these invisible fields by K and the comparative information space by Q=E/K.

The integral recovery certificate of 061 establishes ker D=K, with 1320 independent coordinates over M. In particular, 1320 original two-step comparisons provide an invertible signed integer recovery in its selected gauge. The transport theorem of 062 establishes that the existing H30 permutation preserves K, so transport descends to an invertible transformation S on Q. If no external writes or faults occur, Q at any later tick determines Q at the initial tick by the complementary forward residue word. This is reversible information retention in the stated additive model, not conservation of energy, entropy production or physical quantum information.

Paper 063 gives the full transport decomposition

$$Q\cong (M^{30})^{43}\oplus(M^{30}/M\mathbf1)\oplus M.$$

The action is cyclic shift on every full string, cyclic shift modulo common constants on the residual string, and identity on the scalar. No new clock or coefficient resource is assumed. All arithmetic in this construction is signed additive.

These statements together establish comparative completeness, division-free recoverability, and information retention under transport. The raw field and the quotient are not independent memory resources. The 120 invisible dimensions are invisible specifically to the given comparative observations.

## 2. Exact fixed spaces of every native subclock

**Theorem.** For each positive divisor d of 30, with L=30/d, the group of classes fixed by S^d is isomorphic as an additive group to

$$\operatorname{Fix}(S^d)\cong M^{44d}\oplus M[L],\qquad M[L]=\{k\in M:Lk=0\}.$$

Proof. Every complete thirty-position string fixed by S^d repeats d independent coefficients. There are 43 such strings. In the residual string modulo constants, a fixed class has a representative z satisfying z(n+d)-z(n)=k, with the same k for every n. After L increments, closure is exactly Lk=0. Conversely any such k and d initial coefficients b_0,...,b_(d-1) generate the representative z(r+jd)=b_r+jk. Quotienting by a common increment removes exactly one of those d coefficients: set b_0=0 by subtraction. This gives M^(d-1) plus M[L]. The invariant scalar supplies one additional M. Summing 43d+d-1+1 gives 44d. All identifications are additive and have explicit inverses. QED.

For M=Z/mZ the exact count is therefore

$$F_m(d)=m^{44d}\gcd(m,30/d).$$

For an integer coefficient field the fixed subgroup instead has free rank 44d, since integers have no nonzero L-torsion. For any finite abelian M the count is |M|^(44d)|M[L]|. The extra torsion factor describes periodic classes, not extra independent dimensions of the total space.

The fixed-space census is:

| Return by d ticks | Subclock order L | Free dimensions | Fixed count for binary coefficients |
|---:|---:|---:|---:|
|1|30|44|2^45|
|2|15|88|2^88|
|3|10|132|2^133|
|5|6|220|2^221|
|6|5|264|2^264|
|10|3|440|2^440|
|15|2|660|2^661|
|30|1|1320|2^1320|

Here "return by d" means fixed by exactly the d-step operator, allowing smaller periods dividing d. It is not a count of least periods.

## 3. Least periods and orbit count

The order of S divides 30. For finite M=Z/mZ, let P_m(d) count classes with least return period d. Every class fixed by S^d has least period e dividing d, and these subsets are disjoint. Thus F_m(d)=sum_(e|d) P_m(e). Subtraction over the divisor ordering, or integer inclusion-exclusion, gives the exact recurrence

$$P_m(d)=F_m(d)-\sum_{e\mid d,\ e<d}P_m(e).$$

The number of distinct d-step closed trajectories, counted without a distinguished starting phase, is P_m(d)/d. These are integer counts of the modeled comparative classes, not newly writable path histories.

In particular the exact number with least period thirty is

$$P_m(30)=F_m(30)-F_m(15)-F_m(10)-F_m(6)+F_m(5)+F_m(3)+F_m(2)-F_m(1).$$

For uniform sampling of binary comparative classes, the fraction with shorter period is bounded above by (2^661+2^440+2^264)/2^1320, which is less than 2^-658. This is a combinatorial proportion under uniform sampling, not an observed stochastic noise rate or a physical distribution of carrier states.

## 4. Subclock winding and the integral lifting obstruction

The proof of 062 extends to every subgroup generated by S^d. On the raw integer field, that subgroup has 48d edge cycles and 4d vertex cycles of length L. If a quotient class is fixed, write S^d x-x=grad a+c. Summing L translates gives a gradient plus Lc equal to zero; the native two/three-step loop contrast forces c=0. The sum of a around each vertex cycle is therefore a single common integer t. Potentials are unique modulo constants, so t mod L is well-defined and unchanged by altering the edge representative by an invisible field.

If t=0 modulo L, adjust a by a common constant and solve the zero-sum cyclic difference equation on each vertex cycle by integer prefix sums. Subtracting the resulting gradient gives an invariant lift. Conversely an invariant lift forces t=0 modulo L. To see surjectivity, choose a phase n on each length-L vertex cycle, and define the winding field w_ij=1 if n(j)<n(i), zero otherwise. The phase advances by one under S^d and wraps at L; its change is the gradient of the last-phase indicator. The indicator has orbit sum one. Thus the winding class realizes the generator of Z/LZ (for L=1 the obstruction is trivial). This proves

$$Q^{S^d}/\operatorname{im}(E^{S^d})\cong\mathbb Z/L\mathbb Z.$$

The result concerns the integral fixed-lift index, not torsion in Q itself. The rank of Q fixed by S^d is 44d. The index of the invariant-edge image in that fixed group is exactly L. A universal integral section commuting with S^d is obstructed for every nontrivial subgroup. Over a finite residue ring, this winding example also obstructs a section when gcd(m,L)>1; when gcd(m,L)=1, average a section over the L translates with the inverse of L. This last averaging argument is a mathematical existence proof, not a proposed native division-free implementation.

## 5. Verification

The companion [exact checker](Quantum_Verification/verify_064.js) audits the recurrence formula conditional on the module certificate of 063; it does not regenerate the full golden geometry. It enumerates all residual strings modulo constants for smaller cycle lengths 2,3,5,6,10 and moduli 2,3,4,5 subject to a 100000-state enumeration limit. It performs 100568 individual fixed-point predicates, comparing 48 complete fixed-count results against the formula. For the actual length thirty it constructs 252 residual representatives across every divisor and nine moduli, using every admissible winding step and one deterministic choice of initial coefficients for each. It checks their fixed points and least-period divisibility. The nine full state-count partitions are checked using exact BigInt arithmetic, including integer trajectory counts for all eight divisors and sum equal to m^1320. All assertions passed on 16 December 2026.

The geometric basis and exact field reconstruction are independently certified in the prior three publications. The winding obstruction for every subgroup and the general recurrence theorem follow analytically above, not from extrapolation of smaller-cycle enumerations.

## 6. Architectural boundary and publication milestone

This is the hundredth numbered public-review paper across the general and specialist series. It consolidates a concrete mathematical interface for the parallel implementation work: native comparative coordinates, their invertible transport law, residual winding classes and exact return structure. No physical quantum measurement, simultaneous edge-payload port, independent hardware capacity, or chronological write eligibility is established. This paper changes only the public-review repository and leaves the IAM Compute quantum branch to its separate implementation stream.

Related: [061 — Integral native diamond-transit quotient](061_Integral_Native_Diamond_Transit_Quotient.md), [062 — Co-moving transit coordinates](062_Comoving_Transit_Coordinates_and_H30_Winding.md), [063 — Native H30 comparative-module decomposition](063_Native_H30_Comparative_Module_Decomposition.md).

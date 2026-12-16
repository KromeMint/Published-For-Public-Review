# Native non-diagonal comparative read with transported phase directions

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 059 · Version 1.0 · 16 December 2026

**Status:** Exact structured logical arithmetic and software certificate. AI-assisted preparation; not peer reviewed.

## 1. Native operators only

The diagonal comparative strings of 057 do not remain in that form after arbitrary non-diagonal gates. Rather than add a different carrier or an assumed amplitude-memory resource, we retain the established signed exchange X, polarity Z, shared phase J (represented by i), controlled exchange CX, and the native Hadamard comparative H=X+Z of 026. Its normalized logical action has denominator sqrt(2); in an observation conjugation the common scale is accounted for exactly. The contact phase numerator of 047 is B_s=4I+i Z^s, with squared norm multiplier 17. The binary masks are logical address comparisons, not new physical station controls. This paper concerns a classical exact observation algorithm for these algebraic operators.

Let Q(u,v)=X^u Z^v for binary masks u,v, with Z applied first. Products satisfy

$$Q(u,v)Q(a,b)=(-1)^{v^Ta}Q(u+a,v+b).$$

The commutation bit is u^Tb+v^Ta (modulo two). The signs and phases are essential and must not be discarded when equal masks merge.

## 2. Transport the relationships, not the amplitude array

Conjugating an observation by the normalized H on bit j exchanges u_j and v_j and adds the sign (-1)^(u_j v_j). Conjugating by CX with control i and target j replaces u_j by u_j+u_i and v_i by v_i+v_j. These are exact signed mask operations derived from the existing exchanges; no new continuous rotation is required. The common phase of the phase-adjusted Hadamard cancels in an observation.

For a forward word of these operations and B_s, let C_j be the product of all Hadamard and controlled exchanges before phase insertion j, ignoring phase insertions in that product. Pull the phase direction to the input frame as P_j=C_j^dagger Z^s C_j. Pull the final observable through the complete Clifford-only word in the same way. Each P_j is a Hermitian signed Pauli product, P_j²=I. By repeatedly moving a Clifford factor to the left of the accumulated word, the original circuit factors as C_all times the chronological product of phase numerators 4I+iP_j, with the same common scalar. This is an algebraic change of coordinates, not a reversal of physical chronology.

## 3. Native noncommuting recurrence

For any signed Pauli observation Q and Hermitian phase direction P,

$$
(4I-iP)Q(4I+iP)=
\begin{cases}
17Q,&PQ=QP,\\
15Q+8iQP,&PQ=-QP.
\end{cases}
$$

Proof: expand as 16Q+4i(QP-PQ)+PQP, then substitute the indicated commutation relation. Division by 17 gives the normalized observation conjugation. QED.

Process the transported phase directions in reverse insertion order. Each current term either retains one mask with multiplier 17, or has two descendants with multipliers 15 and 8i times the signed Pauli product. Equal descendant masks are added as Gaussian integers, with exact cancellation removing zeros. The common denominator is 17 to the number of processed phase insertions. Hadamard and controlled exchanges have already been accounted for by the signed transport. No denominator sqrt(2) is needed in this observation arithmetic.

For the initial signed quadratic string q(x) of 055, with adjacency A and linear mask ell, finish the read with the established comparison of 056:

$$\langle Q(u,v)\rangle_q=
\begin{cases}(-1)^{q(u)+q(0)},&v=Au,\\0,&v\ne Au.\end{cases}$$

Multiply each remaining coefficient by its exact initial expectation and sum. The result divided by the denominator is the normalized observation. This includes non-Hermitian products; a Hermitian Pauli read uses the corresponding initial i phase.

## 4. Rank bound

In the fixed frame let w_j=(a_j,b_j) be the two binary masks of P_j and let w_0 denote the transported observable mask. After any processed set J, every surviving mask is in the affine binary set w_0+span{w_j:j in J}. This follows by induction since a step either leaves a mask unchanged or adds w_j. Thus the table has at most 2^r entries, r the binary rank of the phase directions processed. The number of logical factors or phase insertions alone is not the controlling parameter. This is a support upper bound, not a promise that all entries appear.

The companion paper 060 strengthens the bound using the initial comparative relation. This exact backward read uses no explicit amplitude array, but in the worst case its mask population is exponential. It is a Pauli propagation algorithm specialized to the native phase and comparative inventory, not a claim of new general quantum simulation mathematics, physical quantum memory, or universal efficient computation.

## 5. Verification

The [exact JavaScript checker](Quantum_Verification/verify_059_060.js) uses Gaussian BigInt coefficients and independently evaluates forward amplitude numerators on 48 selected reproducible 18-operation circuits on 2–5 logical factors (12 per size). Sixteen observations per circuit give 768 exact cross-multiplied comparisons. It also compares pruned and unpruned observation propagation for the same 768 cases. The largest pruned table observed in this small battery was 24 entries. The cases are selected, not an exhaustive circuit census.

The 16-, 32-, 64- and 128-factor cases insert 64, 128, 256 and 512 phase operations, respectively, with interleaved native Hadamards and controlled exchanges. The total word lengths are 144, 288, 576 and 1152. All non-diagonal gates and phase directions in this battery act on the first two factors, so their transported direction rank is four. The other factors form a disjoint signed path state. The 128-factor case has a maximum table population of fifteen and agrees exactly with a separately materialized two-factor reference. This is explicitly a localized noncommuting workload, not a general 128-factor entangling circuit benchmark.

No physical coherent carrier operation, native chronological gate access, or arbitrary independently writable quantum amplitude capacity has been demonstrated.

Related: [026](026_Native_Hadamard_from_Signed_Fold_Comparatives.md), [047](047_Contact_Comparative_Invariant_Phase_Gate.md), [055](055_Recursive_Signed_Comparative_Strings_and_Cut_Rank.md), [056](056_Recursive_Quadratic_Read_and_Pauli_Registration.md), [057](057_Infinite_Order_Parity_Phase_Strings.md), [060](060_Comparative_Termination_and_Live_Relation_Rank.md).

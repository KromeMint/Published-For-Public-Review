# Recovering the complementary contact branch: an exact repeat-until-success phase gate

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 048 · Version 1.0 · 16 December 2026

**Status:** Exact conditional coefficient-space protocol. AI-assisted preparation; not peer reviewed. Physical instruments and chronological contact eligibility are not established.

## Abstract

Preprint 047 obtains the invariant logical phase numerator 4I+R from one sparse contact gate and an invariant-subspace measurement, with probability 17/25. We now prove that the complementary outcome preserves the unknown logical information and can be recycled. Alternating the same contact operation and its inverse, with the same binary projective instrument, either returns the original logical state for another attempt or completes the desired gate. The protocol terminates with probability one and uses an expected 42/17 contact operations under ideal quadratic measurement. No new logical gate is required to recover the failure branch. This is not a bounded-time deterministic physical implementation, and intermediate noninvariant states remain vulnerable to unflagged independent carrier slips.

## 1. Existing operations

Retain the two independently writable coefficient banks of 044–047, the uniform encoding C with C^T C=60I, the invariant projector P=CC^T/60, and its complement Q=I-P. Let R=diag(J,-J) on the four real logical coordinates, where J(x,y)=(-y,x). Use the fixed sparse signed contact operation S=S_0 of 046. It is an orthogonal signed permutation; on its active pairs it implements R, and elsewhere identity. Its inverse is its transpose, also expressible as three positive applications of S since S^4=I. Counting a single inverse contact operation presumes the reverse signed pair exchange is available; otherwise that operation costs three applications of the forward exchange.

On the invariant subspace H=im C, define A=P S P restricted to H, F=Q S P, G=Q S^T P. From 047,

$$
A C(v)=C((4I+R)v/5),\qquad A^T A=AA^T=pI_H,\qquad p=17/25.
$$

Write q=1-p=8/25. Orthogonality gives F^T F=G^T G=q I_H. In particular neither complementary map loses logical dimension. Throughout this paper identities with domain H are understood on H, not on its ambient orthogonal complement. The binary measurement {P,Q} is the coherent instrument assumed in 047, not separate classical coefficient reads.

## 2. Exact recycling identities

Let x be any nonzero vector in H. Initially apply S and measure {P,Q}. The successful result is the ray of Ax, with probability p. The failure is the ray of Fx, with probability q.

**Theorem 1.** Following the failure, apply S^T and measure again. The P outcome restores the original ray x with conditional probability q. The Q outcome is the ray of -GAx, with conditional probability p. From this latter outcome, apply S and measure again. The P outcome yields Ax with conditional probability q; the Q outcome returns the ray Fx with conditional probability p.

Proof. On H, S^T F = S^T Q S P = I - S^T A. Its two projections are P S^T F=q I_H and Q S^T F=-GA. Likewise S G=S Q S^T P=I-S A^T. Multiplying by -A yields P S(-GA)=-q A and Q S(-GA)=F A^T A=p F. All scalar probabilities follow by squared norms, using A^T A=pI and F^T F=G^T G=qI. Nonzero scalar signs disappear projectively. The result is independent of x and does not read its unknown logical coefficients. QED.

Thus there are three nonterminal modes: initial/reset x, forward failure Fx, and reverse failure -GAx. Their allowed transitions are exactly

| Mode | Operation | P outcome | Q outcome |
|---|---|---|---|
| Initial/reset | S | desired gate, p | forward failure, q |
| Forward failure | S^T | reset, q | reverse failure, p |
| Reverse failure | S | desired gate, q | forward failure, p |

Every measurement is the same P/Q instrument. The mode is classical control metadata. No measurement outcome is discarded; the logical input survives each branch within this ideal model.

## 3. Termination and exact operation cost

Let x0,y,z denote the expected remaining contact operations from the initial, forward-failure and reverse-failure modes. The transition table gives

$$
x_0=1+qy,\quad y=1+q x_0+p z,\quad z=1+p y.
$$

Substitution yields y=1/(pq), z=1+1/q and

$$
\boxed{x_0=1+1/p=42/17\approx2.470588.}
$$

For rigor of finite expectation, from any nonterminal mode there is a probability at least min(p,q,qp)>0 of termination within the next two operations, so the survival tail is geometrically bounded. The recurrence therefore applies to finite expectations, and termination has probability one. There is no finite worst-case completion time. A bounded implementation must expose its unfinished mode rather than assert completion.

The expected number of inverse operations is q y-related only through visits to the forward-failure mode. Write its expected count from initial as a=q b, b=1+q a+p c, c=p b; then b=1/(2pq), a=1/(2p)=25/34. If an inverse contact operation is realized using three forward applications instead of one, the expected total forward contact applications increases to 42/17+2(25/34)=67/17. These are algebraic operation counts; measurement latency, clock synchronization, mask eligibility and resets of hardware control state are excluded.

## 4. Exact integer representatives

No scalar divisions need be materialized in the forward branch arithmetic. Use P_hat=CC^T=60P and Q_hat=60I-P_hat. The operators S and S^T are integer signed permutations. Every conditional branch numerator is therefore an integer matrix acting on golden-integer coefficients. Norm ratios, when needed, retain numerator and denominator. Repeated unnormalized branch factors may grow, so this is not a fixed-width implementation claim.

For the contact mask H_0 (not the invariant subspace H), define F_0(v)=(5H_0-I)C(v). Then

$$
Q S C(v)=F_0((R-I)v)/5.
$$

The failure branch has exactly the same four real logical degrees of freedom in a known nonuniform pattern. Its recovery in Theorem 1 is conditional on intact coherent records, the specified contact gate and the same invariant projection.

## 5. Verification and boundary

The companion [integer checker](Quantum_Verification/verify_048_049.js) constructs all 240 labels, actual rational-section masks from 044, and the two signed contact operations. It checks the complete reset/retry branch identities on the four real logical basis vectors and one mixed test vector: 25 exact vector identities, including both first outcomes and all subsequent branch maps. Fresh execution on 16 December 2026 passed. The termination and expected-cost results follow from the exact transition table, not a stochastic simulation.

This is an almost-sure deterministic logical output in an ideal measurement model, not a demonstrated deterministic physical gate. Independent bank slips can corrupt the noninvariant intermediate state, as in 046. The next paper studies a restricted common-slip error model for the complementary branch. Coherent projection, chronological physical contact eligibility, and reliable control metadata remain implementation requirements.

Related: [045](045_Independent_Bank_Displacements_and_Invariant_Encoding.md), [046](046_Five_Window_Contact_Gates_and_Protection_Obstruction.md), [047](047_Contact_Comparative_Invariant_Phase_Gate.md), [049](049_Failure_Branch_Common_Slip_Recovery.md).

# Native contextuality: an exact parity certificate on the IAM carrier

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 020 · Version 1.0 · 16 December 2026

**Status:** Exact finite mathematical result; independently reconstructed software certificate. AI-assisted research preparation. Not peer reviewed.

## Abstract

The native 600-cell contains sixty projective rays and seventy-five orthogonal tetrads. We reconstruct a compact Kochen–Specker parity obstruction directly from integer golden coordinate pairs, without importing a ray-index table or floating-point orthogonality threshold. Nineteen native contexts use thirty-six rays, thirty-four occurring twice and two four times. Consequently no context-independent binary assignment can give exactly one registered ray in every context. The result is compatible with the nonuniqueness of normalized positive frame functions proved in public preprint 002. We distinguish the mathematical obstruction, the established 600-cell contextuality literature, and the unproved physical measurement bridge.

## 1. Contexts and registration

Use the carrier Q of preprint 002, with phi²=phi+1. Write doubled coordinates as ordered pairs (a,b) representing a+b phi, and use exact multiplication

(a,b)(c,d)=(ac+bd,ad+bc+bd).

The 120 signed unit vertices give sixty rays under q~-q. A context is an unordered tetrad of mutually orthogonal rays, hence a real orthonormal basis of the quaternion fiber R⁴. Each ray occurs in five tetrads. Each ray is orthogonal to fifteen other rays, and each of the 450 orthogonal unordered pairs occurs in exactly one tetrad. These counts are obtained by exact enumeration below.

For a deterministic context-independent registration f:R→{0,1}, the exclusive and exhaustive registration condition on each tetrad C is sum_{r in C} f(r)=1. This is the hypothesis under test; it is not an assertion that every IAM detector must satisfy it.

## 2. Exact finite parity obstruction

Define the ray index unambiguously: represent every vertex by its tuple of four doubled golden pairs, choose the lexicographically smaller of q and -q, and sort the sixty chosen tuples in ascending lexicographic order. Index starting at zero. No ordering of approximate real values is needed.

**Theorem.** The following nineteen contexts form an uncolorable subset:

```text
 0 46 50 54
 0 48 52 56
 1  4 18 19
 1 31 43 49
 2 24 40 53
 2 32 43 48
 3 23 37 50
 3 31 44 47
 4 32 44 46
 5  8 10 19
 5 31 40 56
 6  7 11 18
 6 31 38 54
 7 26 44 53
 8 25 44 52
 9 24 42 47
 9 25 37 45
10 26 38 45
11 23 42 49
```

**Proof.** The exact coordinate check in Appendix A establishes mutual orthogonality in every row. Rays 31 and 44 occur four times; thirty-four other rays occur twice. Summing the nineteen context equations makes the left side an even integer and the right side 19, an odd integer. Contradiction. Thus no assignment exists even for this subset, and therefore none exists for the full seventy-five contexts. The obstruction also holds for any integer-valued assignment obeying those sums. QED.

This is a certificate of uncolorability, not a claim of minimality or basis-criticality.

## 3. What the result adds to the native clock structure

Every unit left or right quaternion multiplication is an orthogonal bijection of Q; the signed clock and antipodal quotient of preprint 018 therefore permute rays and preserve tetrads. If C is the certificate above, any common native clock shift maps C to another valid certificate. All occurrence multiplicities are preserved, so the parity obstruction cannot be removed by changing the common reference tick. This is covariance of the contextuality certificate, not evidence for a physical measurement's causal scheduling.

In particular the absence of a context-independent deterministic selector and the existence of a finite positive response are logically different. For any unit state s the quadratic response f_s(r)=(s·r)² sums to one in each context by Parseval. The constant assignment 1/4 also does so. Preprint 002 shows that normalized positive assignments on the entire context set are not forced to be quadratic: the affine dimension is eighteen, with a nine-dimensional affine space of quadratic normalized forms. Thus:

- deterministic noncontextual exclusive assignments: impossible;
- normalized quadratic response: possible;
- uniqueness of the quadratic response under the finite context equations alone: false.

Nothing in the parity proof upgrades the finite context equations into a general derivation of quantum probabilities. Noncontextuality here concerns a shared valuation across compatible tetrads, not physical Bell nonlocality.

## 4. Prior literature and IAM provenance

The use of the 600-cell for Bell–Kochen–Specker proofs is established in earlier literature; the present certificate is a reproducible IAM-coordinate reconstruction, not a claim to discover 600-cell contextuality or the nineteen-context proof class. In particular nineteen-basis, thirty-six-ray proofs with two rays of multiplicity four appear in the 2011 literature.

- M. Waegell and P. K. Aravind, *Critical noncolorings of the 600-cell proving the Bell–Kochen–Specker theorem*, J. Phys. A 43, 105304 (2010), https://doi.org/10.1088/1751-8113/43/10/105304.
- M. Waegell, P. K. Aravind, N. Megill and M. Pavičić, *Parity Proofs of the Bell-Kochen-Specker Theorem Based on the 600-Cell*, Foundations of Physics 41, 883–904 (2011), https://doi.org/10.1007/s10701-011-9534-7.

The author's 14 September 2026 quantum-arena research recorded a numerical 4D contextuality search and a separate finite-context Born nonuniqueness analysis. The present work replaces the orthogonality tolerance and backtracking-only result with an exact parity witness generated from the carrier coordinates. The proof does not use physical quantum observations or fitted constants.

## Appendix A. Executable exact certificate

Run with Python 3 (standard library only). The companion [exact verification program](Quantum_Verification/verify_020_021.py) independently enumerates the carrier and the contexts, checks all counts and the explicit nineteen-context witness, and reproduces the composite-state census in preprint 021. Fresh local execution on 16 December 2026 confirmed 120 vertices, 60 rays, 75 contexts, 450 orthogonal pairs, 19 certificate contexts and multiplicities {2:34, 4:2}. The parity argument is independent of the search method and requires no SAT solver.

Public cross-references: [002 — quadratic overlap](002_Native_Quadratic_Overlap_and_Born_Rule_Correspondence.md), [018 — spectral anatomy](018_Native_Quantum_Transport_and_Exact_Spectral_Anatomy.md), [019 — dual adjoint registration](019_Dual_Adjoint_Registration_and_Spinor_Reconstruction.md).

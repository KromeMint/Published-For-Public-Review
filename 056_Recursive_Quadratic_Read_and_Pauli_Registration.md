# Recursive quadratic comparative read without amplitude expansion

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 056 · Version 1.0 · 16 December 2026

**Status:** Exact classical arithmetic algorithm for structured signed logical rays. AI-assisted preparation; not peer reviewed.

## 1. Recursive quadratic read

Use the signed comparative string q(x) of 055 and define its signed sum

$$S(q)=\sum_{x\in\{0,1\}^n}(-1)^{q(x)}.$$

Rather than materializing every endpoint, eliminate a coupled variable pair. If x_i x_j occurs, write q=x_i x_j+x_i a(y)+x_j b(y)+c(y), where a,b are affine binary functions of the remaining variables and c is quadratic.

**Theorem 1.** The exact reduction is

$$\boxed{S(q)=2 S(c+ab).}$$

Proof. For each y the inner sum over x_i,x_j is 2(-1)^{a(y)b(y)}, as verified by summing over x_j first: only x_i=b(y) survives. The product of two affine binary functions is still quadratic using x_k²=x_k. Repeat until no quadratic terms remain. A nonconstant linear polynomial then sums to zero by pairing assignments that differ at a nonzero linear coefficient; a constant c_0 on m variables sums to (-1)^c_0 2^m. QED.

At most floor(n/2) coupled eliminations are required; a straightforward dense binary update costs O(n³) bit operations in the elementary matrix model and O(n²) relation bits. Integer scalar factors need O(n) bits. This is a standard quadratic Boolean Gauss-sum elimination expressed as a recursive comparative read; it is not a general polynomial-time algorithm for arbitrary phase functions. The algorithm consumes a relation description rather than a table of arbitrary amplitudes.

## 2. Exact overlap and signed registration

For two same-size normalized signed strings q,r,

$$\langle q|r\rangle=2^{-n}S(q+r).$$

Thus their exact overlap can be read by the recursion above, retaining an integer numerator and common power-of-two denominator. In particular zero overlap and exact constructive/destructive cancellation can be distinguished without floating-point arithmetic.

For binary masks u,v, define X^u Z^v to act in that order as an operator product (Z first). Then

$$\langle q|X^u Z^v|q\rangle
=2^{-n}\sum_x(-1)^{q(x)+q(x+u)+v^Tx}.$$

Expanding the quadratic comparison gives q(x)+q(x+u)=q(u)+q(0)+(Au)^Tx. The signed character sum proves

$$
\boxed{\langle q|X^u Z^v|q\rangle=
\begin{cases}(-1)^{q(u)+q(0)}&v=Au,\\0&v\ne Au.\end{cases}}
$$

For Hermitian Pauli words including Y, multiply by i to the number of Y factors because Y=iXZ. For nonzero expectations this multiplier is real: u^T A u=0 mod 2. Thus all Hermitian Pauli expectation values are 0 or ±1. Under the specified quadratic observation rule of 033 the two signed spectral weights are (1±expectation)/2, which are exact. No physical measurement law or actual outcome selection is derived. Arbitrary non-Clifford circuits are not closed under this compressed read.

## 3. Exact large cases

For a perfect matching on even n vertices, q=sum_i x_(2i)x_(2i+1), each edge contributes factor 2 to S(q). Therefore S=2^(n/2); the normalized overlap with the all-positive string is 2^(-n/2). Removing one edge and adding a linear term on one newly isolated endpoint produces S=0. These provide known nonzero and cancellation controls at large dimension.

| Logical factors | Exact matching sum | Coupled eliminations | Isolated-linear control |
|---:|---:|---:|---:|
|16|256|8|0|
|32|65536|16|0|
|64|4294967296|32|0|
|128|18446744073709551616|64|0|

The 128-factor description can store a sparse matching of 64 edges, not the 2^128 coefficients. It has vastly fewer independent parameters than an arbitrary 128-qubit state. The earlier invariant-bank bound of 054 applies to arbitrary real linear coefficient-space encodings under its full independent fault group; it is not contradicted by symbolic restricted families. Nor does storing the graph bits establish independently protected quantum amplitude access. Binary relation storage, coherent gate interfaces and their error models must be qualified separately.

## 4. Verification

The [exact checker](Quantum_Verification/verify_055_056.js) compares the elimination algorithm against explicit enumeration for every quadratic edge pattern and every linear mask on one through five variables (33,866 sums). It independently compares the signed Pauli formula with full endpoint summation for all such graphs on one through four variables and every pair of Pauli masks (16,932 checks, with zero linear term in this Pauli battery). All passed in fresh JavaScript BigInt execution on 16 December 2026. The four large matching cases and zero controls also passed; they use elimination, not full endpoint enumeration. The analytical formula covers arbitrary linear terms and constants, which are not all included in the Pauli test battery.

## 5. Research boundary

The exact state description and measurement expectations for this family are useful for the IAM comparative interface because the recursive relation updates and reads have finite algebraic specifications. They do not establish quantum speedup, an exponential universal capacity gain, or new general graph-state mathematics. The next step is to extend the structured representation to non-Clifford signed golden phase weights, measuring the growth of the residual relation rank or decomposition size rather than assuming the quadratic closure survives.

Related: [033](033_Native_Projective_Measurement_and_Signed_Joint_Branches.md), [054](054_Independent_Bank_Logical_Scaleout.md), [055](055_Recursive_Signed_Comparative_Strings_and_Cut_Rank.md).

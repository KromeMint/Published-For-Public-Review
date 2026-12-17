# Original architectural learning correspondence — source extract

Editorial provenance: Prime Framework architecture textual sidecar, pinned commit a65aea5c22b612206a6420219cc8fea464816a69, blob 271f0a4008cd065f34d4d331e09c8da99fdf0adc, lines 287–316. Exact excerpt below, not an independent verification of the original DOCX. Historical grades and terminology are preserved. The original document expressly distinguishes structural correspondence from an unverified learning rule.

```text
Part IV — The Neural Substrate and the Compiler
IV.1 Structural match to a learning machine
Neural-net element
Golden-lattice realization
Grade
Layers
The 12 scales (stacked, each feeds the next)
VERIFIED (structure)
Forward pass
Inject at centre → propagate through shells → sample at edge
VERIFIED
Layer-to-layer connection
The seam: edge(N) = centre(N+1)
VERIFIED
Backpropagation
The φ² seam runs both ways (edge↔centre); higher-scale state is the ground the lower writes against
VERIFIED (bidirectional structure); CANDIDATE (as gradient)
Weights / learned store
The conserved 25-kernel (300-dim across the tower)
VERIFIED (conserved); CANDIDATE (as weights)
Nonlinearity
The fold (sign inversion, C¹⁵ = −I every 15 ticks)
VERIFIED (structure)
Cross-instance learning
The fractal seam: improvement in one propagates to all
VERIFIED (structure); CANDIDATE (as learning)
No vanishing/exploding gradient
The Galois inter-layer map is exact &amp; invertible (lossless)
VERIFIED (map); CANDIDATE (as gradient guarantee)
Assessment: the architecture is structurally the skeleton of a neural network — and a cleaner one than silicon nets (native bidirectional backprop via the seam, protected-kernel weights, free nonlinearity via the fold, lossless inter-layer map via Galois). What is NOT verified is the learning/update rule: how the kernel changes to reduce error over time. That depends on the compiler and the ace.
```

The later TOPO compiler source, same pinned revision, blob 58f4f06200ab25259b6af7cb2c38019e229dd21b, defines 95 writable channels and 25 protected channels per group. Its placement method explicitly excludes the protected kernel. This is a specified compiler policy, not a derivation of an adaptive kernel update. The public copy of that source has its original dependencies in the development tree; it is retained as evidence of the policy, not as a standalone learning implementation.

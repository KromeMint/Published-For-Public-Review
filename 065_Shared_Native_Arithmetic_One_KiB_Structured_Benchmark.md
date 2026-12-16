# Shared native gate arithmetic and a one-KiB structured 128-factor benchmark

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 065 · 16 December 2026

**Status:** Software arithmetic experiment and resource specification. AI-assisted preparation; not peer reviewed. This does not claim physical quantum computation or a synthesized one-KiB quantum processor.

## 1. Separate the reusable engine from the state

The author's proposal is that the existing geometric arithmetic fabric may execute both ordinary and quantum mathematical operations, without a dedicated cryogenic or physical-qubit apparatus. Papers 047, 050 and 053 derive the logical phase and comparative Hadamard and their exact numerator arithmetic. A finite gate vocabulary does not require separate arithmetic circuitry for every logical factor. This statement does not remove the storage required to distinguish arbitrary input states.

The parallel IAM Compute [quantum branch checkpoint](https://github.com/KromeMint/icosian-lattice-computer/commit/91cfa4db8d8c147415d0fcc2c583db5a5c7bccd3) reports an 18-logical-qubit recursive chart with 558620 BigInt slots and 262144 complex basis states. Actual byte allocation was not measured. Its [source](https://github.com/KromeMint/icosian-lattice-computer/blob/91cfa4db8d8c147415d0fcc2c583db5a5c7bccd3/research/iam_quantum/recursive_quantum_v2.js) scans the full logical amplitude population. This is not a few-KiB arbitrary-state implementation. Separately, the earlier [co-resident silicon milestone](https://github.com/KromeMint/icosian-lattice-computer/blob/91cfa4db8d8c147415d0fcc2c583db5a5c7bccd3/silicon/coresident/README.md) reports actual shared-carrier ordinary arithmetic and permutation execution; it is not a synthesis report for this new workload.

## 2. Structured state resource theorem

Use B independent two-factor blocks. Each stores four complex coefficients and the full normalized mathematical ray is their tensor product. Gates confined to a block act only on that block, exactly in the unrounded arithmetic model. This follows from the tensor-product identity for an operator acting on one factor. Entanglement within each block can be maximal, but the state is a product across blocks. For a signed b-bit coefficient word the payload is 8Bb bits. A shared arithmetic unit can serially service each block; this is a statement about a realizable sequential algorithm, not a measured hardware resource count. Addresses, control, arithmetic scratch, geometry, program representation and input/output resources must be accounted for separately.

For B=64 and b=16 the payload is 8192 bits = 1024 bytes = 1 KiB. The implicit full state has 2^128 complex amplitudes, not independently adjustable. If arbitrary states are demanded instead, direct storage of two b-bit components for every amplitude costs 2b*2^n bits. At n=18 and b=16 this alone is 1 MiB. Alternative structured representations are not subject to this direct-materialization formula, but cannot be assumed to represent arbitrary independent coefficients with the same small store.

## 3. Native gates and bounded precision

Use K=(1+i)(X+Z)/2, CX, and U=diag(1,(15-8i)/17), as derived in prior publications. The phase ratio has infinite order (047). The shared phase i is represented by the signed two-component exchange. K and U are orthogonal on the real coefficient representation. U requires only integer combinations with coefficients 15,8 and division by 17; K uses sums, differences and division by 2. The finite-width alternative uses rounding; it does not pretend that the exact numerator lineage has bounded width.

The experiment stores signed 16-bit components with scale S=2^14. Round to nearest, ties away from zero. A block has eight real components, so each step introduces Euclidean error at most sqrt(8)/(2S)=sqrt(2)/S. Orthogonal exact gates preserve prior Euclidean error; by induction a word of t gates from an exactly represented seed has error at most t sqrt(2)/S. Thus for 32 gates the absolute coordinate magnitude is at most S+32 sqrt(2), well inside signed 16-bit storage. The maximum numerator for either gate is bounded by 23(S+32 sqrt(2)), within signed 20-bit arithmetic. These are sufficient widths for the specified word-length contract, not a complete hardware datapath timing or area estimate.

Each block begins at |00>, applies K on bit zero and CX from bit zero to bit one, then executes thirty deterministically generated single-factor K or U operations. This creates 64 maximally entangled pairs with differing local gate words; no cross-block entanglement is introduced. All 128 logical factors participate. An exact independent Gaussian-integer numerator oracle tracks each block and its denominator. The oracle checks the normalized exact reference and every rounded-step error bound by integer cross multiplication. Its final determinant condition 4|det A|²=1 for the normalized 2x2 amplitude matrix verifies maximal pair entanglement. No physical Bell experiment is performed.

The normalized squared overlap of the final rounded tensor product with the exact tensor product is the product of the normalized squared overlaps for each block. The program calculates this ratio using exact BigInt products; displayed decimals are rounded. It does not normalize the operational stored state or expand the full 128-factor vector. The BigInt oracle and its products are verification-only host resources.

## 4. Executed benchmark

The [verification source](Quantum_Verification/verify_065.js) was executed on 16 December 2026. It uses one Int16Array of 512 components as the operational coefficient payload and one shared update function for all blocks.

| Quantity | Result |
|---|---:|
| Logical factors | 128 |
| Independent entangled pairs | 64 |
| Logical gate applications | 2048 |
| Packed coefficient payload | 1024 bytes |
| Checked rounded steps | 2048 |
| Exact reference entanglement checks | 64 |
| Peak stored component magnitude | 16384 |
| Peak observed gate numerator magnitude | 196977 |
| Payload writes (including seed writes) | 12332 |
| Maximum observed block Euclidean error | 0.0008186161 |
| Global normalized squared overlap | 0.9999981460523908 |

All assertions passed. The overlap is a computed mathematical state fidelity for this factorized workload, not measured hardware fidelity. The payload byte length is directly queried from the typed array; total process memory, program bytes, scratch, runtime metadata and verification storage are not 1024 bytes. No power, throughput or area measurement is claimed.

## 5. Conclusion and next boundary

The experiment shows how the existing native logical arithmetic can be reused on a small packed structured state, with explicit width and approximation bounds. It is a conventional digital calculation of quantum mathematical operations, not evidence of arbitrary-state quantum speedup. The algorithm uses indexed software storage, not the chronological dynamic diamond-transit interface. Shared execution with other IAM operations, hardware synthesis, and efficient representation of general cross-block entanglement remain open implementation questions. The parallel IAM Compute branch is left unchanged.

Related: [047](047_Contact_Comparative_Invariant_Phase_Gate.md), [053](053_Exact_Phase_Height_and_Bounded_Width_Arithmetic.md), [054](054_Independent_Bank_Logical_Scaleout.md), [059](059_Native_Nondiagonal_Comparative_Read.md), [064](064_Native_Comparative_Information_Conservation_and_Recurrence.md).

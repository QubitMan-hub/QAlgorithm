# Phase 2: S1, Hermitized Brown-measure spectroscopy. Verdict: **COMBINATION OF KNOWN PRIMITIVES (not a new algorithm)**

## Formulation
- **Input:** a block-encoding of a non-normal operator A on N = 2^n dimensions, with ‖A‖ ≤ α, plus a regularization δ and a point z ∈ ℂ (or a region D).
- **Output:** the regularized Brown density
  μ_δ(z) = (δ²/πN) Tr[(B_zB_z†+δ²)⁻¹(B_z†B_z+δ²)⁻¹], with B_z = A − z,
  to additive error η, or the mass μ_δ(D).
- **Identity:** μ_δ = (1/4π) Δ_z (1/N) log det(B_z†B_z+δ²). This was verified numerically to 6 digits, with total mass ≈ 0.994 (`../checks/check_brown_identity.py`).

## Algorithm
1. Build the Hermitian dilation H_z.
2. Use QSVT to construct the polynomial approximation of (H_z²+δ²)⁻¹, of degree Õ(α/δ). Its diagonal blocks are the two resolvents.
3. Run a Hadamard / DQC1 test on the maximally mixed input (equivalently, half of a maximally entangled pair) for the normalized trace of the block product.
4. Shots: O(1/(δ⁴η²)), because the product is bounded by δ⁻⁴ before the δ² prefactor.
- Qubits: n + O(1) ancillas.

## Novelty analysis
Each step is published:
- the dilation of A − z via QSVT (Yang–Leng–Wu–Lin 2026, arXiv:2603.16214);
- DQC1 normalized traces of functions of Hermitian operators, including log (Ji et al. 2026, arXiv:2604.01519);
- quantum log|det| of a non-normal matrix (Fleming et al. 2024, arXiv:2407.13080);
- Girko's formula (textbook random-matrix theory).

The pipeline is "dilation + QSVT + trace estimation applied to a known formula". **Under the brief's rule, a new combination of primitives is not a new method.**

Possible non-trivial contributions, none of which is an algorithmic mechanism:
- error and δ-scaling analysis;
- a DQC1-hardness proof for the regularized Brown density;
- an application study.

**Decision:** rejected as the dossier's algorithm. It is kept as a possible "application paper" side note.

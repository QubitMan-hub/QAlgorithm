# Phase 1 raw output: Mathematical Researcher (closed-book subagent)

The subagent's output is preserved as written, with no edits after it returned.

---

# Mathematical Researcher: Phase 1 candidate ideas (closed-book, from memory only)

All "closest known work" claims are from memory and must be verified in Phase 2.

**Filter applied to every idea:** LGZ-style "quantum algebraic topology" estimates *normalized* quantities (dim ker / dim C). Advantage requires that ratio ≥ 1/poly and spectral gap ≥ 1/poly. Many attractive targets (graph-complex homology, knot Floer grid complexes, Hilbert functions of 0-dim ideals) fail this; I used it to cull.

## 1. Quantum Brown-Measure Spectroscopy (QBMS)
- **Problem:** Spectral distribution of an exponentially large **non-normal** operator T (non-Hermitian local Hamiltonian, Lindbladian, non-reversible Markov generator, non-backtracking/Hashimoto operator of an implicit graph): Brown-measure mass μ_T(D) of a region D ⊂ ℂ, and the singular-value law of T − z (pseudospectral bulk).
- **Classical best:** Dense Schur/QR O(N³), N = 2ⁿ; pseudospectra via grid SVDs (EigTool-style) O(N³·|grid|); Arnoldi/shift-invert numerically meaningless for highly non-normal T; tensor networks only at low entanglement.
- **Bottleneck:** Exponential dimension plus eigenvalue instability (huge eigenvector condition numbers).
- **Quantum mechanism:** Girko Hermitization. Block-encode A_z = T − z; via QSVT build δ²(A_z†A_z+δ²)⁻¹ and δ²(A_zA_z†+δ²)⁻¹; a DQC1/Hadamard test on the maximally mixed state estimates **μ_δ(z) = (1/π) δ² τ[(A_z†A_z+δ²)⁻¹(A_zA_z†+δ²)⁻¹]**, the regularized Brown density (τ = normalized trace). Monte Carlo over z ∈ D gives mass. Variant: singular-value phase estimation on the maximally mixed input samples ν_z directly, giving the log-potential τ log|T−z|.
- **Why quantum helps:** Additive approximation of normalized traces of poly(1/δ)-degree functions of sparse exponential operators is DQC1-hard in general, so an exponential separation is plausible. Cost ≈ Õ(α/δ) per circuit × O(1/(δ⁴η²)) shots. Honest limits: sees only bulk/density, not single outlier eigenvalues (no Ramanujan/gap certification); at fixed δ it measures a δ-pseudospectral smoothing, and exact eigenvalues need δ below the eigenvalue-condition scale (possibly exponentially small); at constant δ, classical Pauli-path/moment methods may compete.
- **Applications:** Dissipative quantum chaos (complex spacing statistics of Lindbladians), non-Hermitian skin effect, non-reversible MCMC design, transient-growth/stability analysis, Ihara-pole statistics of huge implicit graphs.
- **Originality / closest:** Quantum DOS/KPM, quantum log-det estimators, Low–Su "quantum eigenvalue processing" (individual eigenvalues of non-normal matrices). LGZ is the special case Hermitian T, z = 0, δ → 0. New: targeting the free-probability Brown measure, which is stable under non-normality, through the Hermitized resolvent-product formula. **Risk: medium.**

## 2. Schur–Weyl Immanant Estimator
- **Problem:** Additive-ε approximation of normalized immanants Imm_λ(A)/d_λ (d_λ = χ_λ(e)) for all λ ⊢ n, for a contraction A (‖A‖ ≤ 1).
- **Classical best:** Exact is exponential (n!-type sums or Littlewood–Merris–Watkins expansions) and #P-hard for many λ-families. Additive approximation known only at the ends: Gurvits' O(n²/ε²) for the permanent λ = (n); the determinant is trivial.
- **Bottleneck:** Character-signed sums over S_n; even character evaluation is #P-hard.
- **Quantum mechanism:** Identity (derived here) **Imm_λ(A)/d_λ = ⟨ê_λ|A^{⊗n}|ê_λ⟩**, ê_λ = normalized projection of |1,2,…,n⟩ ∈ (ℂⁿ)^{⊗n} onto the λ-isotypic component. In the Schur basis ê_λ = d_λ^{-1/2} Σ_{T∈SYT(λ)} |T⟩_{GT, weight 1ⁿ}|T⟩_{Young} (maximally entangled SYT pairing; conventions/phases to be checked). Prepare a uniform superposition over SYT(λ) via hook-length-guided sequential rotations, apply the inverse Schur transform (Bacon–Chuang–Harrow, poly(n)), then a Hadamard test with a controlled block-encoding of A^{⊗n}; about n·log n qubits, O(1/ε²) shots.
- **Why quantum helps:** Interpolates between two classically easy endpoints; no classical additive approximation known to me for intermediate λ. Possibly a new BQP-complete algebraic-combinatorics problem (Jones-polynomial analogue). Risks: a Glynn-type classical estimator might generalize; Havlicek–Strelchuk-type results make some Schur-sampling circuits classically simulable; ε·d_λ may be vacuous when |Imm_λ|/d_λ is exponentially small.
- **Applications:** Partially-distinguishable photon interference (photonic validation); numerical exploration of Lieb's permanental-dominance conjecture (per(A) ≥ Imm_λ(A)/d_λ for PSD A, believed still open; the stronger "permanent-on-top" was disproved by Shchesnovich) and Schur's det ≤ Imm/d.
- **Closest:** Aaronson–Arkhipov, Gurvits, Jordan's permutational QC and S_n character approximation, Bravyi et al. Kronecker coefficients, boson-distinguishability immanant literature. **Risk: medium-high.**

## 3. Isotypic-Resolved (Equivariant) Quantum Homology
- **Problem:** Multiplicity m_λ of irreducible S_n-rep S^λ in H_k(X) for S_n-symmetric complexes (matching/chessboard complexes, configuration-space models, poset complexes): representation stability and Frobenius characteristics.
- **Classical best:** Smith normal form or rank on the full complex O(N^ω), or orbit-reduced equivariant chains Hom_{S_n}(S^λ, C_k) via symmetric functions. Euler characteristic easy (Hopf trace), individual multiplicities not.
- **Bottleneck:** Size of chain groups and Specht modules.
- **Quantum mechanism:** From the maximally mixed state on k-cells, (1) generalized phase estimation / weak Fourier sampling of the signed relabeling action of S_n (QFT over S_n via Beals, or Schur transform), measuring λ; (2) phase estimation of the commuting combinatorial Laplacian Δ_k; (3) accept eigenvalue ≈ 0. Then P(λ, 0) = m_λ(H_k)·d_λ / dim C_k and P(0 | λ) = m_λ(H_k)/m_λ(C_k).
- **Why quantum helps:** Resolves homology by irrep, information LGZ discards. Exponential only if conditional fractions and gap ≥ 1/poly. Fails for trivial/sign isotypics such as the Kontsevich graph complex (P(λ) ≈ 1/n!; orbit-state preparation needs index erasure). Viable only where homology sits in large-d_λ irreps, to be checked case by case.
- **Applications:** Algebraic combinatorics (representation stability, FI-modules), symmetry-resolved TDA.
- **Closest:** LGZ, Hayakawa (persistent Betti), Gyurik–Cade–Dunjko (DQC1-hardness), Berry et al. (advantage regimes), classical Monte-Carlo Betti dequantizations. **Risk: medium.**

## 4. Quantum Tensor/Operator Scaling for Null-Cone Membership
- **Problem:** Whether an n-qubit |ψ⟩ is in the SL(2)^{×n} null cone (SLOCC classes; 3 qubits: W in, GHZ out), and the capacity inf_g ‖gψ‖². Exponential analogue of non-commutative rank, Brascamp–Lieb, Paulsen.
- **Classical best:** Garg–Gurvits–Oliveira–Wigderson operator Sinkhorn poly(n, 1/ε); Bürgisser et al. alternating minimization and geodesic second-order methods. For tensors each iteration needs marginals of a 2ⁿ-dimensional object, so exponential.
- **Bottleneck:** Local marginals of g·ψ.
- **Quantum mechanism:** Keep g = ⊗g_i classical; apply local filtering (Kraus g_i/‖g_i‖) to copies of ψ and postselect; single-qubit tomography of filtered marginals ρ_i; update g_i ← det-normalized ρ_i^{−1/2}g_i.
- **Why quantum helps:** Filtered marginals are cheap, but postselection probability ‖gψ‖²/Π‖g_i‖² is generically exp(−Θ(n)); amplitude amplification only takes its square root; telescoping-ratio estimation needs copies of intermediate filtered states, whose costs multiply. Likely heuristic, limited to near-scaled instances. Entanglement polytopes (Walter–Doran–Gross–Christandl) already give one-shot local-spectrum witnesses.
- **Applications:** Entanglement classification, invariant theory, GCT computational side. **Risk: medium; obstacle may be fundamental.**

## 5. Quantum Hodge Decomposition of Flows on Implicit Cube/Cayley Complexes
- **Problem:** Given an oracle edge flow F on {0,1}ⁿ, the fraction of ‖F‖² that is gradient vs curl. Instances: F = log P(x,y)/P(y,x) for a local Markov chain (departure from detailed balance, Kolmogorov criterion); HodgeRank global inconsistency on exponentially many items.
- **Classical best:** Laplacian solvers (Spielman–Teng, nearly linear in the exponential graph size); random-walk Green's-function Monte Carlo.
- **Quantum mechanism:** Amplitude-encode Σ F_i(x)|x⟩|i⟩, Walsh-transform the x register; for each Fourier mode S the gradient subspace is one vector u_S ∝ Σ_{i∈S} ±|i⟩, so measuring the projector onto u_S gives ‖P_grad F‖²/‖F‖² in O(1/ε²). General case: QSVT for δL⁺δᵀ.
- **Why quantum helps:** Probably only polynomially. ‖P_grad F‖² = ⟨div F, L⁺ div F⟩; a walk-based estimator converging within the hypercube's O(n log n) mixing time likely dequantizes bounded F. Entropy production is classically estimable by MCMC.
- **Closest:** Jiang–Lim–Yao–Ye HodgeRank; quantum electrical-flow/effective-resistance work. **Risk: medium; risk the advantage is illusory: high.**

## 6. Quantum Hilbert-Function Estimation via Macaulay Kernel Fraction
- **Problem:** Estimate the affine Hilbert function H_{R/I}(d) (hence dimension and degree) of a sparse polynomial system's variety.
- **Classical best:** Gröbner bases (F4/F5), doubly exponential worst case; homotopy continuation, cost proportional to degree (exponential).
- **Quantum mechanism:** Maximally mixed state over monomials of degree ≤ d (efficiently ranked/indexed); phase estimation of the sparse Gram matrix M_dᵀM_d; P(eigenvalue = 0) = H(d)/N(d), N(d) = number of monomials.
- **Why quantum helps:** Little. Fraction 1/poly only at small codimension, exactly where classical F_q point sampling (Lang–Weil, Pr[x ∈ V] ≈ c·q^{−codim}) dequantizes it. Macaulay matrices are badly conditioned (Ding et al. critique of Chen–Gao HHL Boolean solver). Degree falls complicate truncation. **Risk: medium-high; kept as a negative example.**

## Rejected during brainstorm
- **Khovanov homology via cube-of-resolutions Laplacian:** believed already in recent work (~2024–25: Schmidhuber, Lloyd, Lauda et al.).
- **Knot Floer grid complexes:** n! generators against homology rank 2^{n−1}·rank; exponentially small fraction.
- **Lattice theta series / smoothing parameter via periodized Gaussian + QFT:** circular state preparation; classical discrete-Gaussian samplers give the same estimate.
- **Ihara/Ramanujan tests:** trace methods cannot see single outlier eigenvalues.
- **Tropical "Maslov dequantization ladder":** reduces to Gibbs sampling / Dürr–Høyer minimum finding.
- **S_n spectral analysis of rankings:** the meaningful low-order irreps are classically easy.
- **Operator Sinkhorn on quantum channels:** block-encoding subnormalization grows exponentially with iterations.

## Top 2
1. **QBMS (#1).** Best mix of plausible exponential advantage (DQC1-type traces of high-degree resolvent functions), a concrete formula from standard primitives, and real demand in non-Hermitian physics and Lindbladians. Its value is avoiding eigenvector-condition-number blowups. Risks: sees only bulk/density; classical methods may compete at moderate δ.
2. **Schur–Weyl immanant estimator (#2).** Most mathematically original: an exact amplitude identity plus an efficient SYT-paired state, and a sharp complexity question (is some λ-family BQP-complete?). Risks: dequantization via generalized Glynn or Schur-sampling simulation, prior boson-distinguishability work, limited applications.

Runner-up: equivariant homology (#3), if Phase 2 finds natural complexes whose homology concentrates in large-d_λ irreps.

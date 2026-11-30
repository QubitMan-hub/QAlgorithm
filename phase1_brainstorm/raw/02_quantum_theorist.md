# Phase 1 raw output: Quantum Theorist (closed-book subagent)

The subagent's output is preserved as written, with no edits after it returned.

---

# Quantum Theorist: Phase 1 candidate algorithms (closed-book)

All from memory; no web, literature, or file tools. Citations name remembered work and may be imprecise.

**Self-filter:** Many "new" quantum mechanisms reduce to a classical sampler: superposition, then a classically doable check, then postselection, which yields exactly the acceptance probability of a classical sample-and-check loop. A survivor must rely on at least one of (a) problem-defined *phases* (a sign problem), (b) non-commuting / non-abelian structure, or (c) a normalized trace of an exponentially large operator (DQC1-type evidence of classical hardness).

---

## 1. Permutation-DQI: Decoded Quantum Interferometry over the symmetric group S_n

- **Problem.** Approximate maximization of permutation CSPs: choose an ordering σ of n items to maximize the weighted number of satisfied pairwise constraints [(σ(a), σ(b)) ∈ R_ab]. Examples: max-acyclic-subgraph, cyclic-difference constraints σ(b) − σ(a) ≡ c_ab (mod n), QAP-like layout and scheduling.
- **Best classical.** Random ordering gives 1/2 for max-acyclic-subgraph, optimal under UGC (Guruswami et al.); most ordering CSPs are approximation-resistant under UGC. PTAS only for dense special cases (Kenyon-Mathieu–Schudy for tournaments/Kemeny); in practice local search or ILP.
- **Bottleneck.** n! search space; local moves get stuck; worst-case hardness blocks provable gains.
- **Mechanism.** Centered constraints g_j(σ) = 1[constraint j] − p_j have non-abelian Fourier support only on irreps (n), (n−1,1), (n−2,2), (n−2,1,1). Target state Σ_σ P(f(σ))|σ⟩ for a degree-ℓ polynomial P. (1) Prepare a weighted Dicke-like superposition over constraint subsets S, |S| ≤ ℓ. (2) Coherently build in Fourier space the representation data Σ_λ ⊗_{j∈S} ĝ_j(λ) (needs Clebsch–Gordan structure of products of low-depth S_n irreps). (3) *Decode*: erase S from the Fourier label (λ, Gelfand–Tsetlin row/column). (4) Inverse S_n QFT (Beals), measure σ.
- **Why it might help.** In abelian DQI, structured instances (OPI, Reed–Solomon codes) beat known classical approximations because decoding is easy in the Fourier domain. The S_n analogue would need instance families whose "permutation syndrome" can be decoded: possibly cyclic-difference constraints or constraints from permutation polynomials over F_q.
- **Honest caveats.** Unknown whether any useful family is decodable; decoding may collapse to the abelian case on Young subgroups; worst-case UGC hardness means structured instances only.
- **Applications.** Cyclic/periodic scheduling, genome/contig ordering and seriation, facility layout, rank aggregation.
- **Closest known work.** DQI (Jordan, Babbush et al., 2024) is only over F_q^n; Regev's reduction and Yamakawa–Zhandry use the abelian Fourier transform; non-abelian Fourier sampling for graph isomorphism / S_n HSP (Moore–Russell–Schulman) is a hidden-subgroup *negative* result, not an optimization method.
- **Originality risk: medium.** A non-abelian DQI may have been sketched in 2025–26.

## 2. Hermitized Brown-measure spectroscopy for exponentially large non-normal operators

- **Problem.** Eigenvalue density of a huge non-normal operator A (sum of local terms or sparse block-encoding): n-qubit Lindbladians (relaxation-rate distribution), non-Hermitian many-body Hamiltonians, master-equation generators of large stochastic networks.
- **Best classical.** Arnoldi/shift-invert on dimension 2^n or 4^n, infeasible beyond ~40 qubits; tensor networks give only steady state/gap at low entanglement; Hutchinson + Chebyshev trace estimation needs matrix-vector products in the full exponential space.
- **Bottleneck.** Exponential dimension; non-normal eigenvalues are ill-conditioned (pseudospectra), so Krylov methods and naive phase estimation are unstable.
- **Mechanism.** Girko hermitization: B_z = A − z, H_z = [[0, B_z], [B_z†, 0]]. Derived identity (please re-check): μ_δ(z) = (δ²/πN) · Tr[(B_z B_z† + δ²)⁻¹ (B_z† B_z + δ²)⁻¹], the factors being the diagonal blocks of (H_z² + δ²)⁻¹. The density becomes a normalized trace of a product of two well-conditioned resolvents (condition number ~‖A‖²/δ²): no numerical Laplacian, no eigenvector preparation, no non-normal phase estimation. Estimate with half a Bell pair (or a maximally mixed register) and a Hadamard test, over a grid of z.
- **Why it might help.** Normalized traces of functions of local operators are DQC1-hard in general. δ is physical: μ_δ ≈ spectrum of A under perturbations of size δ, stable even when the exact spectrum is not.
- **Honest caveats.** Coarse density, additive 1/poly error, cost poly(1/δ, 1/ε); unclear whether physically interesting instances are hard.
- **Applications.** Metastability and gaps in noisy quantum hardware; non-Hermitian topology (skin effect); relaxation spectra of epidemic/queueing networks; transient growth in non-normal dynamics.
- **Closest known work.** LGZ / quantum DOS estimation, quantum log-det estimation, Low–Su "eigenvalue processing", quantum pseudospectrum ideas. Combining the hermitized Brown-measure identity with a trace estimator appears unexplored.
- **Originality risk: medium.**

## 3. Antisymmetric-subspace rank certificates for BDD and tensor-network width (formal verification)

- **Problem.** For a Boolean function f given as a circuit, certify lower bounds on BDD width at a cut, or MPS bond dimension, for candidate variable orders; guide variable ordering for equivalence/model checking and tensor-network compression of functions.
- **Best classical.** Optimal ordering is NP-hard (Bollig–Wegener); Rudell sifting needs the BDD built (exponential worst case); width lower bounds otherwise proved by hand via communication complexity.
- **Bottleneck.** Up to 2^{n/2} distinct subfunctions per cut; width is known only after building the diagram.
- **Mechanism.** Phase state |f⟩ = 2^{−n/2} Σ_x (−1)^{f(x)} |x⟩ (one query). Across a cut A|B its Schmidt rank equals rank_ℝ of the ±1 communication matrix, at most the number of distinct subfunctions (quasi-reduced OBDD width). On r+1 copies of the A-subsystem project onto Λ^{r+1} (generalized swap test: S_{r+1} control register, controlled permutations, check for the sign irrep). Acceptance = e_{r+1}(Schmidt spectrum), zero iff rank ≤ r. Robust version: weak Schur sampling / O'Donnell–Wright spectrum testing with O(r²/ε) copies. The score drives a classical ordering search.
- **Why it might help.** Cheap copies; cost independent of n.
- **Honest caveats.** ±1 entries make uniform row sampling = length-squared sampling, so Tang/FKV dequantization estimates top singular values classically with poly(r, 1/ε) queries; speedup likely only polynomial. e_{r+1} may be exponentially small.
- **Applications.** Hardware verification, BDD/ZDD tools, tensor-network compilers.
- **Closest known work.** Entanglement of hypergraph/phase states; quantum spectrum and rank testing (O'Donnell–Wright); communication-complexity OBDD lower bounds.
- **Originality risk:** medium for the idea; **high that the advantage gets dequantized.**

## 4. Q2-model quadratic cryptanalysis by Bell difference sampling

- **Problem.** Find a quadratic approximation q with Pr[E_k(x) = q(x)] ≥ ½ + ε for a keyed component bit E_k (cipher round, ARX permutation), for higher-order linear distinguishers.
- **Best classical.** Full truth table: RM(2,n) list-decoding (Gopalan–Klivans–Zuckerman), poly(2^n). Query access: quadratic Goldreich–Levin (Tulsiani–Wolf), quasi-polynomial or worse in ε via the U³ inverse theorem. Practice: experimental bias search.
- **Bottleneck.** 2^n truth table; poor ε-dependence of the U³ inverse theorem.
- **Mechanism.** Two phase-state copies |f⟩|f⟩, transversal CNOTs, measure the difference a; the remaining register holds the phase state of D_a f. Hadamard-transform it to sample b from D_a f's Fourier spectrum; when f is close to quadratic q, b ≈ B_q·a (B_q = symplectic form of q) with noticeable probability. Recover B_q from samples (a, b) by robust subspace finding; get the linear part by ordinary Goldreich–Levin.
- **Why it might help.** Possibly poly(n, 1/ε) where classical is worse in ε.
- **Honest caveats.** Robust linear-map recovery from noisy pairs is the crux; the Q2 model (superposition queries to keyed oracles) has weak real-world relevance.
- **Closest known work.** Very close to tolerant stabilizer testing and quantum quadratic Goldreich–Levin (Gross–Nezami–Walter; Arunachalam–Dutt; Grewal–Iyer–Kretschmer–Liang; Briët et al.). The cryptanalytic framing beside Simon-based Q2 attacks (Kuwakado–Morii; Kaplan–Leurent–Leverrier–Naya-Plasencia) may be new.
- **Originality risk: high.**

## 5. SDP-signed non-stoquastic catalysts for frustrated optimization

- **Problem.** Max-Cut, correlation clustering, conflict-graph scheduling.
- **Best classical.** Goemans–Williamson rounding (0.878, UGC-optimal worst case); in practice Burer–Monteiro, parallel tempering, local search.
- **Bottleneck.** Rounding discards information in the vector correlations; glassy landscapes trap local search.
- **Mechanism.** Solve the SDP classically, Gram matrix G_ij = v_i·v_j. Anneal with H(s) = (1−s)H_X + s·H_P + s(1−s)·κ Σ_{ij} G_ij (X_iX_j + Y_iY_j). Negative-G pairs give sign-frustrated XX/YY terms that cannot be gauged away on frustrated cycles, so the catalyst is non-stoquastic exactly where the SDP signals frustration. Hope: collective flips along SDP-correlated clusters soften first-order transitions (cf. Seki–Nishimori p-spin results). Read out in the Z basis, optionally with classical rounding.
- **Why it might help.** Purely heuristic, no provable speedup; non-stoquasticity blocks QMC simulation but guarantees nothing, and evidence for non-stoquastic catalysts is mixed (Crosson, Albash, Hen, Young).
- **Applications.** VLSI partitioning, frequency assignment, clustering.
- **Closest known work.** Warm-start QAOA/annealing from SDP solutions (Egger–Mareček–Woerner; Tate et al.) uses the SDP for the initial state, not a catalyst; non-stoquastic XX catalysts exist (Hormozi et al.; Seki–Nishimori).
- **Originality risk: medium-high.**

## 6. Heisenberg-group Bell sampling for delay–Doppler estimation (networking/sensing)

- **Problem.** Estimate (delay, Doppler) of K sparse paths/targets: radar, OTFS channel estimation, GNSS acquisition (code phase × Doppler).
- **Best classical.** FFT cross-ambiguity O(N_D · N log N), up to O(N² log N) for the full grid; sparse-FFT ~O(K N log N).
- **Bottleneck.** 2-D shift-and-modulate search.
- **Mechanism.** Measure |r⟩ ⊗ |s*⟩ in the generalized Bell basis of Weyl–Heisenberg displacements W_{τ,ν} on Z_N (one modular subtraction + one QFT, O(log² N) gates). Outcome (τ, ν) has probability |A_{r,s}(τ,ν)|²/N, the cross-ambiguity function, concentrated on true paths with weight ∝ |α_k|². O(K log K) samples locate peaks; refine classically.
- **Why it might help.** Exponential *only if* |r⟩ is natively quantum (quantum sensor, transduction, quantum memory). Loading N classical samples costs Ω(N), leaving at most a mild polynomial gain over sparse FFT.
- **Closest known work.** Bell / characteristic-function sampling (Gross–Nezami–Walter; Montanaro). The application may be new; the mechanism is not.
- **Originality risk: medium-high**; data loading is a serious practical risk.

---

## Rejected after self-check

- **CFG ambiguity by coherent re-parsing; MinRank purity filter (acceptance ∝ q^{−rank}).** Both reduce exactly to classical sample-and-check rejection sampling with identical acceptance probabilities.
- **Coherent Björklund determinant sieve for Hamiltonicity.** GF(2^k) inclusion–exclusion is parity-like; parity has an Ω(N) quantum query lower bound.
- **Magnetic-flux walks for exact-weight cycles.** Walk amplitudes are powers of an n×n matrix, classically polynomial.
- **PT / exceptional-point degeneracy detection via dilation.** Dilation/postselection cost scales with the non-unitary norm and cancels the √ε sensitivity gain.
- **Zeno-pinned feasible-subspace walks for scheduling.** Already studied: Childs et al. "search by measurement"; Zeno-based constrained optimization (Herman et al.).

---

## Top 2

1. **#1 Permutation-DQI.** Most upside; passes every filter test: problem-defined phases, a truly non-abelian Fourier transform, and a precisely statable decoding step. First research question: *can (n−2,2)/(n−2,1,1) syndromes be decoded for some natural structured family?* Binary risk: either a clean family exists, or it collapses to abelian DQI or classical local search.
2. **#2 Hermitized Brown-measure spectroscopy.** Most likely to be *correct* and to carry complexity evidence (DQC1-type hardness); a stable estimator needing no eigenvector preparation, answering a real need (Lindbladian and non-normal spectra) beyond classical reach at scale. Risk is incremental: the parts are known (trace estimation, resolvents), and originality depends on nobody having combined them with the Girko identity.

Dark horse: **#3**, only if a structured function class appears where FKV-style dequantization provably fails.

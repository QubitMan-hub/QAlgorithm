# Phase 1 Brainstorming Report (FROZEN)

**Status:** Frozen before any internet or literature access. It was produced entirely closed-book.
**Date:** 2026-11-30
**Method:** Five independent subagents, each with a different lens, brainstormed in parallel. None could see another's output, and all were barred from web, literature and file tools. The orchestrator then removed duplicates, merged the lists and shortlisted. This was also done without research.
**Raw agent outputs (unedited):** see `raw/01`–`raw/05`. They hold the full per-idea write-ups with the seven required fields: problem, classical algorithm, bottleneck, quantum mechanism, why quantum helps, applications, originality.

| File | Perspective | Ideas generated |
|---|---|---|
| `raw/01_classical_algorithm_researcher.md` | Classical algorithms and their bottlenecks | 6, plus 8 rejected |
| `raw/02_quantum_theorist.md` | Unconventional quantum mechanisms | 6, plus 5 rejected |
| `raw/03_mathematical_researcher.md` | Mathematical structures | 6, plus 7 rejected |
| `raw/04_applied_researcher.md` | Real-world problem kernels | 8, plus 5 rejected |
| `raw/05_unconventional_thinker.md` | Unconventional framings | 7, plus 6 rejected |
| **Total** | | **33 proposed, 31 rejected in self-critique** |

After merging duplicates (two pairs of agents independently converged on the same idea), there are **30 distinct ideas**.

---

## 1. Cross-agent "kill filters" that emerged independently

The agents arrived at the same no-go tests independently. All later phases use them as standing criteria.

1. **Sign / stoquasticity filter** (agents 1, 2, 4). If the target quantity is a sum of *nonnegative* weights over paths or histories, classical Monte Carlo usually matches the quantum additive precision. Super-quadratic advantage needs cancelling signs or phases, non-commuting or non-abelian structure, or high-degree spectral filters.
2. **Basis-sandwich filter** (agent 5). If a classical reversible map is conjugated only by computational-basis or Pauli-monomial operations, the trace becomes a classically sampleable average. Advantage requires the map to sit between non-commuting basis changes: Fourier, Schur, or QFT over S_n.
3. **Normalization filter** (agents 1, 4). A product of k block-encoded non-unitary steps costs about α^k. Estimating an amplitude against an exponentially large normalization gives useless additive error.
4. **Normalized-fraction filter** (agent 3). LGZ-type trace estimators help only if the target fraction is at least 1/poly and the spectral gap is at least 1/poly.
5. **Input-model honesty** (agent 1). For explicit data, near-linear classical algorithms leave at most a polynomial gain, and only with QRAM. Exponential claims need implicitly defined, exponentially large objects.
6. **"Sample-and-check" filter** (agent 2). Superposition followed by a classically checkable predicate and postselection equals classical rejection sampling.

---

## 2. Consolidated catalogue of distinct ideas

The columns give a condensed form of the required fields; the raw files hold the full text. "Risk" is the proposing agent's self-assessed risk that the idea already exists ("N:" = risk that the idea gives no speedup).

| # | Idea (source agent) | Problem | Classical best / bottleneck | Quantum mechanism | Advantage type (honest) | Applications | Risk |
|---|---|---|---|---|---|---|---|
| 1 | **Hermitized Brown-measure spectroscopy** (agents 2 and 3, independent convergence) | Eigenvalue density / Brown measure of exponentially large non-normal operators | Dense Schur O(N³), Arnoldi unstable under non-normality, pseudospectra grid-SVD | Girko hermitization. QSVT resolvents (B_zB_z†+δ²)⁻¹, (B_z†B_z+δ²)⁻¹. DQC1/Hadamard test of the normalized trace of their product | Plausibly exponential (DQC1-type) at fixed δ; bulk only | Lindbladian spectra, non-Hermitian skin effect, non-reversible MCMC, stability | Medium |
| 2 | **Non-abelian DQI over S_n / coset-decoded interferometry** (agents 1 and 2, independent convergence) | Approximate optimization of permutation CSPs / Max-QAP | Branch-and-bound to n≈30–40; UGC approximation resistance | Constraints are Young-subgroup coset indicators. Superpose constraint subsets; S_n QFT (Beals); *decode* (uncompute subset from the low-irrep footprint); inverse QFT gives Σ_π P(f(π))\|π⟩ | Approximation advantage on structured instances, if decodable | Facility layout, scheduling, seriation, rank aggregation | Medium |
| 3 | **Coherent Occupancy Rotations** (agent 1) | Exact cover / set partitioning | O*(2^\|U\|) DP / inclusion–exclusion; DLX | Occupancy-controlled two-level rotations on \|U\| qubits only. Histories with the same union interfere ("coherent DP without garbage") | Polynomial; success ∝ w(U)² rather than w(U) | Crew pairing, timetabling, tiling | Medium |
| 4 | **Schur–Weyl immanant estimator** (agent 3) | Additive approximation of normalized immanants Imm_λ(A)/d_λ | Exact is #P-hard; additive approximation known only for the permanent (Gurvits) and the determinant | Identity Imm_λ(A)/d_λ = ⟨ê_λ\|A^{⊗n}\|ê_λ⟩, with ê_λ a maximally entangled SYT pairing prepared by inverse Schur transform; Hadamard test | Possibly a new BQP-complete family | Partially distinguishable photons, Lieb permanental-dominance conjecture | Medium-high |
| 5 | **Epistasis-order spectroscopy** (agent 5) | Interaction-order spectrum V_k of fitness/score landscapes for all k | Walsh transform O(L·q^L); Krawtchouk estimator variance exponential in k | Amplitude-encode F, Hadamard/QFT, histogram of Fourier weight \|S\| | Conjectured query separation for mid-level weights | Protein engineering, ML interpretability, reliability | High (mechanism) / medium (framing) |
| 6 | Symmetry-sector spectroscopy of classifiers (agent 5) | Isotypic weights p_λ(f) of a classifier's phase state | Monte Carlo variance ~d_λ² plus #P-hard characters | Generalized phase estimation over S_n on the phase state | Fine high-irrep structure only | Equivariance audits for GNNs and transformers | Medium |
| 7 | Isotypic-resolved equivariant homology (agent 3) | Multiplicities of S_n irreps in H_k of symmetric complexes | Smith normal form / equivariant chains | Weak Fourier sampling plus Laplacian phase estimation | Exponential only if fractions and gap ≥ 1/poly | Representation stability, symmetric TDA | Medium |
| 8 | Quantum Diaconis test (agent 5) | Irrep-resolved mixing profile of implemented shuffles | Low-order statistical tests only | Coherent seed, controlled permutation on Schur-basis probes, swap test | Uncertain; dequantization risk | Mixnets, DP shuffle model, FPE | Medium / N: high |
| 9 | Quantum tensor scaling for null-cone membership (agent 3) | SLOCC null-cone / capacity of n-qubit states | Operator Sinkhorn needs 2ⁿ-dimensional marginals | Local filtering, postselection, tomography of marginals | Likely heuristic; postselection exp(−n) | Entanglement classification, GCT | Medium |
| 10 | Hodge decomposition of flows on implicit cubes (agent 3) | Gradient vs curl fraction of an oracle flow | Laplacian solvers on exponential graphs | Walsh transform, then projection onto the gradient vector per mode | Probably polynomial / dequantizable | Detailed-balance tests, HodgeRank | Medium / N: high |
| 11 | Hilbert-function estimation via Macaulay kernel (agent 3) | Dimension and degree of varieties | Gröbner F4/F5 | Phase estimation of the Macaulay Gram matrix | Little; Lang–Weil dequantizes | Polynomial systems | Medium-high |
| 12 | Quantum Kikuchi fast-correlation attack (agent 4) | LFSR stream-cipher state recovery | FWHT fast-correlation attacks; Kikuchi n^ℓ | Schmidhuber et al. quantum Kikuchi on structured LFSR hypergraphs | Quartic over Kikuchi (known primitive) | Cipher certification | Medium (application of known algorithm) |
| 13 | Q-SPLIT level-set quantum splitting (agent 4) | Rare-event probability, two-terminal unreliability | Generalized splitting | Szegedy walks per level, amplitude estimation, fixed-point repair | Quadratic | Reliability, model checking | Medium-high |
| 14 | Linear-hull sampler / coherent key register (agents 4 and 5) | Key-averaged linear-hull correlations | Matsui / MILP trails; KM queries | H·U_P·H Fourier sampling of the correlation matrix | Polynomial | Cipher design | High |
| 15 | Hartmann–Rudolph interference decoding (agent 4) | Bitwise MAP decoding | BCJR / dual-code sum | Overlap of a product state with a stabilizer dual-code state | Agent's own analysis: no speedup | 5G, deep space | N: high |
| 16 | Grassmann field theory for forests (agent 4) | Forest / reliability polynomials (complex t) | Deletion–contraction; FPRAS for positive weights | Fermionic Gaussian plus quartic gates, Hadamard test | Only complex-t zeros niche | Reliability zeros | N: high |
| 17 | Transfer-matrix eigenvalue for strip reliability (agent 4) | Growth rate λ of R(L) | Catalan(W)-sized transfer matrix | Dyck-word encoding, block-encoded TL-like maps, phase estimation | Heuristic / polynomial | Rail, pipelines, VLSI arrays | Medium |
| 18 | Q-Phylo tempered walks (agent 4) | Bayesian phylogenetic evidence | Stepping-stone MCMC | Coherent tree priors, reversible pruning, annealing | Quadratic | Phylodynamics | Medium |
| 19 | Quantum (min,+) Valiant for RNA folding (agent 4) | MFE RNA / weighted CYK | O(n³), Õ(n^{2.82}) | Quantum minimum finding inside Valiant recursion | Polynomial; QRAM | Long RNAs | Medium-high (Grover extension) |
| 20 | Gauge-walk holonomy estimation (agent 1) | Group synchronization frustration | Singer spectral method | Spin-in-gauge-field walk plus QPE | Equivalent to guided local Hamiltonian | Cryo-EM, SLAM | Medium-high |
| 21 | Pauli-exclusion path filter (agent 1) | k-path detection | Koutis–Williams, extensor coding | Fermionic pair operators, P_v² = 0 | Agent's own analysis: killed by normalization | Motifs, packing | Medium / N: high |
| 22 | Torsion-weighted spanning trees (agent 1) | Torsion log-determinant of clique complexes | O(N^ω) | LGZ block encoding plus QSVT log | LGZ regime only | Torsion-aware TDA | High |
| 23 | Kikuchi planted motif discovery (agent 1) | (l,d)-motif finding | PMS8 / qPMS9, MEME | Kikuchi operator plus phase estimation | ≤ quartic; application only | TF binding sites | High (mechanism) |
| 24 | Antisymmetric-subspace BDD width certificates (agent 2) | BDD / MPS width lower bounds | Build BDD; Rudell sifting | Phase state, Λ^{r+1} projection / weak Schur sampling | Likely dequantized (FKV) | Hardware verification | Medium / N: high |
| 25 | Bell difference sampling for quadratic cryptanalysis (agent 2) | Quadratic approximations of cipher bits | Quadratic Goldreich–Levin | Bell difference sampling | poly(n, 1/ε) vs worse; Q2 model | Cryptanalysis | High |
| 26 | SDP-signed non-stoquastic catalysts (agent 2) | Max-Cut / correlation clustering | Goemans–Williamson | Annealing with SDP-Gram XX+YY catalyst | Heuristic | VLSI, clustering | Medium-high |
| 27 | Heisenberg-group Bell sampling, delay–Doppler (agent 2) | Radar / OTFS / GNSS acquisition | FFT ambiguity | Weyl–Heisenberg Bell measurement | Needs native quantum signal | Sensing | Medium-high |
| 28 | Koopman spectroscopy of reversible integrators (agent 5) | KAM / chaos fraction in symplectic maps | Autocorrelation MC, EDMD | Phase estimation of the permutation unitary | Heuristic | Accelerators, stellarators | Medium-high |
| 29 | Quantum leakage auditor (agent 5) | Quantitative information flow | ApproxMC, entropy estimation | Quantum entropy estimators | Polynomial; known algorithm | Side channels | High |
| 30 | Retrodictive reactive-path sampling (agent 5) | Rare-event bridge sampling | Transition path sampling | Amplitude-amplify onto B, then uncompute back to time t | Quadratic | Chemistry, cascading failures | High |

---

## 3. Orchestrator triage

Each idea was placed in one class against the brief's rules:

- **Rejected as "a new application of an existing algorithm"**, which the brief rules out as not new: #12, #13, #14, #18, #19, #23, #29, #30. Their mechanism is a known primitive (quantum Kikuchi, quantum annealing / Monte Carlo, Fourier sampling, minimum finding, entropy estimation, amplitude amplification) applied to a new domain.
- **Rejected by the proposing agent's own analysis (no speedup):** #15, #16 (outside the complex-parameter niche), #21, #11.
- **Likely dequantized or heuristic only:** #9, #10, #24, #26, #27, #28.
- **Plausible but primarily an extension of a known family**, flagged for possible later revisit: #7, #17, #20, #22, #25.
- **Remaining distinct-mechanism candidates:** #1, #2, #3, #4, #5, #6, #8.

## 4. Shortlist (five candidates) and rationale

Ranking criteria: originality of the *mechanism* (not just the application), importance of the problem, mathematical feasibility, credible route to advantage, and whether a prototype can be implemented.

| Rank | Candidate | Why shortlisted | Main threat to check first |
|---|---|---|---|
| **S1** | **Hermitized Brown-measure spectroscopy (#1)** | Two agents converged on the *same* formula independently. It is mathematically well-founded, carries complexity evidence (DQC1-type), meets a real need (non-normal and Lindbladian spectra), and needs no unstable non-normal phase estimation. A prototype is straightforward. | Convergence can also mean the idea is *natural, hence probably already published*. Search quantum pseudospectra, quantum Brown measure, Girko hermitization in quantum algorithms, and quantum non-Hermitian density of states. Originality may reduce to "QSVT plus trace estimation applied to a known formula". |
| **S2** | **Non-abelian DQI over S_n (#2)** | Two agents converged here too. It has the largest upside: a genuinely new decoding problem ("recover a sparse partial matching from its low-irrep Fourier footprint"). It targets problems where classical relaxations are weak. | DQI generalizations are an active area, so a non-abelian DQI may already exist. The decoding step may also be impossible, given known limits of S_n Fourier sampling. |
| **S3** | **Coherent Occupancy Rotations (#3)** | The simplest new-looking *mechanism* in the set: unitary, garbage-free dynamic programming in which histories interfere. It makes a crisp, quickly falsifiable claim (success ∝ w(U)²), and the prototype is easy. | Related to quantum tree generators, Aharonov–Ta-Shma state generation and quantum backtracking. Signed annihilation branches may destroy the claimed gain. A dedicated check is also needed on whether classical "collision" sampling reproduces it. |
| **S4** | **Schur–Weyl immanant estimator (#4)** | The most mathematically original identity in the set. It raises a sharp complexity question (a new BQP-complete family?) and has a natural link to photonics. | Immanants in partially distinguishable boson sampling, and existing quantum or classical immanant approximations, may already cover it. Schur-sampling simulability results may dequantize it. |
| **S5** | **Epistasis-order spectroscopy (#5)** | Highest real-world relevance (protein landscapes, ML interaction order) with a clean, cheap circuit. The *candidate contribution* is a classical hardness argument for mid-level Fourier weight estimation. | **Weakest on mechanism novelty.** Fourier sampling of level weights is probably folklore (Montanaro–Osborne, junta / low-degree testing). It is shortlisted mainly as a calibration case: if the novelty check confirms it is folklore, it is rejected under the "new application ≠ new algorithm" rule. |

**Alternates**, promoted if a shortlisted idea dies in the quick prior-art check: #6 symmetry-sector spectroscopy, #8 quantum Diaconis test, #7 isotypic homology, #16 Grassmann forests with complex t.

## 5. Freeze statement

This report and `raw/*.md` were written before any internet, arXiv, Scholar or database access in this project. All citations in them are from memory and **unverified**. Later phases must not edit these files. Corrections belong in later-phase documents. A SHA-256 manifest of these files is recorded in `phase1_brainstorm/FREEZE_MANIFEST.txt`, and the freeze is committed to git.

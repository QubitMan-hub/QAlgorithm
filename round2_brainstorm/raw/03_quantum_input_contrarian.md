# Round 2 raw output: Quantum-input contrarian (closed-book subagent)

This is the subagent's output, preserved as it was returned. Nothing was edited afterwards.

---

# Round 2: contrarian and problem-inversion ideas (closed book, no tools used)

**Ranking:** Top 1 is Idea 1, QLDD (certified ground-energy lower bounds from a concave dual with quantum cluster solvers). Top 2 is Idea 2, CNSE (compressed nonlocal syndrome extraction, saving Bell pairs in distributed QEC). Ideas 3–5 are weaker; Idea 4 is mostly killed, with a weak salvage. Six more ideas died during generation and are listed at the end with their killing filter.

Both top ideas carry real F7 risk. Neither is a new oracle-speedup primitive. Each changes *what a quantum resource is used to produce*: a certified bound, or entanglement spent per syndrome bit. Each entry says so.

---

## 1. QLDD: Quantum Lagrangian Dual Decomposition for certified ground-energy lower bounds

**Problem.** A *rigorous lower bound* on E₀ for 2D lattice models (Hubbard, J1–J2, Kitaev–Heisenberg) and local-orbital molecular Hamiltonians. Every quantum ground-state method (VQE, QPE-on-trial-state, adiabatic) and every variational classical method (DMRG, PEPS, VMC) gives an upper bound or an uncertified estimate. Bracketing E₀ from both sides matters for benchmarks, phase diagrams and "chemical accuracy" claims.

**Best classical.** Anderson cluster bounds E₀ ≥ Σₖ λ_min(Hₖ) via exact diagonalization (cluster size c ≲ 40 spins/orbitals, cost 2^c); NPA / v2RDM SDP relaxations (poly(n^{2k}), loose for strongly correlated 2D); RG-based lower bounds (Kull–Schuch–Dive–Navascués). Bottleneck: the bound improves with cluster size, but certified cluster minima stop at the exact-diagonalization limit.

**Mechanism.**
1. **Decompose.** Cover the lattice with overlapping clusters Cₖ. For each overlap O_e between clusters k and k′, add a Hermitian counterterm T_e on O_e: +T_e to Hₖ and −T_e to H_k′, so the sum stays H.
2. **Dual function.** g(T) = Σₖ λ_min(Hₖ(T)) ≤ E₀ for every T; g is concave (λ_min is a minimum of linear functionals).
3. **Supergradient.** ∂g/∂T_e = ρₖ|_{O_e} − ρ_k′|_{O_e}, the difference of cluster ground-state reduced density matrices on the overlap.
4. **Quantum part, per cluster** (c ≈ 50–150 qubits, early fault-tolerant): prepare an approximate ground state; QPE for λ_min to ±ε with known confidence; tomograph the small overlap RDM (|O_e| ≈ 4–10 qubits).
5. **Classical outer loop.** Bundle or supergradient method on T.
6. **Output.** Certificate T* and L = g(T*) − Σεₖ, re-checkable by anyone with an independent cluster solver.
7. **Strong duality.** By Slater's condition, g* equals the cluster-marginal relaxation (minimize over locally consistent exact cluster states), strictly stronger than SDP outer approximations at the same cluster size.

**Why quantum helps (honest).** The only quantum role is exact cluster minima and overlap RDMs for compact 2D or fermionic clusters beyond exact diagonalization. Bound quality is set by cluster size (error ~ boundary/volume × correlation length).

**Filters.** F1 passes (minimum eigenvalue, not a nonnegative sum). F2 passes (non-commuting cluster Hamiltonians). F3 passes (one QPE per cluster, poly(c)/ε; no block-encoding products). F4 not applicable. F5: see the dequantization attempt. F6 passes (convex dual decomposition with quantum oracles for λ_min and RDMs, not identity + QSVT + Hadamard). F7 is the main risk: a referee may call it "QPE inside a classical convex method." Counter-argument: the algorithmic content is the dual certificate plus supergradients from quantum RDMs, which outputs something no current quantum algorithm does, a lower bound.

**Dequantization attempts.**
- (a) DMRG on clusters instead of QPE: λ^DMRG ≥ λ_min, so the sum is *not* a valid bound without rigorous truncation-error bounds, and extrapolation is heuristic. Classical wins for narrow, DMRG-friendly clusters; the quantum regime is compact 2D or fermionic clusters.
- (b) NPA SDP: valid but strictly weaker at the same cluster size.
- (c) Genuine hole: QPE certifies *an* eigenvalue in the prepared state's support, not the minimum. With tiny ground-state overlap, λ_min is overestimated and the bound is invalid. Mitigations: minimum over several independent state-preparation routes; report the bound conditional on overlap ≥ γ (the same assumption all QPE chemistry makes). This cannot be removed in general, since certifying H ⪰ λ is coQMA-hard.

**Applications.** Certified energy brackets for the Hubbard model, frustrated magnets and transition-metal clusters; benchmarking classical heuristics; gap and phase claims when combined with upper bounds.

**Closest work and delta.** Anderson 1951 and Kull et al. RG lower bounds (classical, exact-diagonalization-sized clusters). DMET and bootstrap embedding on quantum hardware (e.g. Liu et al. quantum bootstrap embedding) match fragment RDMs with multipliers but are non-variational, with no bound. Delta: an exact concave Lagrangian dual with operator counterterms, giving a rigorous lower bound plus a verifiable certificate. **Originality risk: medium.**

---

## 2. CNSE: Compressed Nonlocal Syndrome Extraction for modular or networked QEC

**Problem.** In modular architectures (ion or neutral-atom modules with photonic links, superconducting chiplets), stabilizers crossing module boundaries need inter-module Bell pairs. Link rates are ~10²–10⁴ ebits/s against local gate rates ~10⁵–10⁶ /s, so links are the bottleneck. A surface-code cut of length L costs ~L ebits per round; qLDPC codes (e.g. bivariate bicycle) split across chips have Θ(n) cut-crossing checks.

**Known approach.** One Bell pair or GHZ state per cut-crossing stabilizer (Nickerson–Li–Benjamin; de Bone et al.), ~m_cut ebits per round. Syndrome *compression* in decoder hardware happens *after* every stabilizer is measured.

**Mechanism.**
1. **One ebit per nonlocal Pauli.** Any P_A ⊗ P_B is measurable with one ebit: the shared Bell pair acts as a 2-qubit cat; each side fans out controlled-P_A (or P_B) from its half (locally expanded cat for fault tolerance); measure both halves in X and multiply outcomes. Cost independent of weight.
2. **Measure products, not checks.** Measure products ∏_{i∈R_j} g_i of cut-crossing stabilizers, rows R_j from the parity-check matrix M of a classical code. Under (twirled) Pauli noise the outcomes are M·s, s the cut syndrome or, better, the sparse detection-event vector.
3. **Recover the syndrome.** Decode a t-sparse s from M·s: O(t·log(m/t)) ebits instead of m.
4. **Robustness.** Give M extra distance so faulty parity outcomes are corrected (the data-syndrome-code idea used for *compression*).
5. **Adaptive variant.** A 1–2 ebit "all-zero?" test each round; full extraction only after a detection.
6. **Numbers.** Surface code d = 25, p = 10⁻³: pL ≈ 0.025, so most rounds cost ~1–2 ebits instead of 25, roughly 10× fewer; more for qLDPC cuts.

**Why quantum helps (honest).** *Not* a computational speedup. It reduces entanglement and communication per round toward roughly the syndrome entropy. Conjectured lower bound: with LOCC plus e ebits you cannot learn more than e bits about cut-stabilizer eigenvalues without disturbing logical information. If proved, CNSE is near-optimal.

**Filters.** F2: the logical content is classical linear algebra over Pauli measurements, classically simulable as F2 predicts; the claimed advantage is in entanglement consumption (a quantum-only resource), not speed. F1, F3, F4 not applicable. F5: dequantization does not apply (not estimation). F7: compressed sensing / group testing in a new physical layer; the new part is compressing *inside the quantum measurement* (saving ebits), whereas after-the-fact compression only saves classical bandwidth.

**Attacks.**
- *Coherent errors:* without individual check measurements the state is only partially digitized, a superposition over syndromes consistent with M·s; could hurt under coherent noise. Mitigations: Pauli frame randomization; occasional full rounds.
- *Local overhead:* each product touches O(L) data qubits, so the local error load grows ~p·(#parities); fine while pL·log L ≲ 1, which is the working window.
- *Latency* from adaptivity.
- *Hook errors* from large fan-outs; use Shor-style verified cat states.

**Applications.** Distributed surface and qLDPC memories, inter-module lattice surgery, photonic networked FTQC where the Bell-pair budget dominates.

**Closest work and delta.** Distributed surface codes with GHZ states (one stabilizer per GHZ); Fujiwara and Ashikhmin–Lai–Brun data-syndrome codes (redundancy for robustness, not fewer measurements); Ramette et al. (noisy inter-module links). Delta: sparse-recovery compression at the nonlocal-measurement layer. **Originality risk: medium.** A "measure random stabilizer products" trick may exist in the single-shot or flag literature, probably not tied to ebit cost.

---

## 3. Quantum-learned sign certificates for fixed-node QMC

**Problem.** Fermionic and frustrated QMC has a sign problem; the fixed-node / constrained-path bias is set entirely by the trial sign structure. QPE-level energies at scale are expensive.

**Known.** Fixed-node DMC/AFQMC with Slater–Jastrow-backflow nodes, optimized variationally. Huggins et al. 2022: AFQMC with quantum trial-state overlaps via shadows (per-walker overlap estimates, poor scaling).

**Mechanism.**
1. Prepare approximate ground-state copies |ψ⟩ on the quantum computer (short-depth or filtered).
2. **Conditional sign sampling.** Measure qubits outside a small region R in Z (giving x_{R^c}) and R in random local bases; the single-shot data (x_{R^c}, basis, outcome) carry relative signs of the conditional amplitudes ψ(x_{R^c}, ·).
3. Fit a *succinct* sign model σ_θ(x) (determinant-sign, F₂-polynomial phase, or a small network) by maximum likelihood.
4. **Output** the classical certificate σ_θ. Classical fixed-node QMC on the sign-cured, stoquastized effective Hamiltonian then gives a variational bound, exact if the nodes are exact.

**Why quantum helps.** The quantum computer supplies only sign labels; precision energy averaging is left to polynomial classical QMC; the labels come from a state classical methods cannot sample.

**Filters.** F1 used constructively (the quantum certificate turns a signed sum into a nonnegative one); F3 passes (no deep non-unitary products); F5 see attack.

**Attack.** The classical rival optimizes σ_θ directly by minimizing the fixed-node energy, already standard nodal optimization. Quantum labels help only if that landscape is glassy and the labels break it (unproven). If the true sign structure is not succinct, no certificate exists. **Verdict: alive but weak.**

**Applications.** Hubbard-model pairing, transition-metal chemistry, frustrated magnets.

**Closest work.** Huggins et al. 2022; ML sign-structure learning (Westerhout et al.). Delta: a reusable, succinct, classically evaluable certificate instead of per-walker overlaps. **Originality risk: medium-high.**

---

## 4. Syndrome-conditioned coherent-noise decoding (killed; weak salvage)

**Problem.** ML decoding under coherent or crosstalk errors (e.g. residual ZZ). After syndrome s, the logical residual is the unitary V_s = Σ_ℓ A_ℓ(s)·L_ℓ, A_ℓ(s) = Σ_{S∈stab} c_{E_s L_ℓ S} a *complex* coset sum, so F1 is genuinely passed.

**Classical.** Bravyi–Englbrecht–König–Peard is efficient for single-qubit Z rotations on the planar surface code (free fermions); general or correlated coherent noise is #P-hard-ish.

**Quantum attempts.**
- (i) Hadamard test on ⟨ψ_L|L_ℓ†E_s†U|ψ_L⟩: amplitude ~√P(s), exponentially small, and only the ratio matters (F3 additive error vs exponential normalization). **Killed.**
- (ii) Error-register state Σ c_E|E⟩, then merge stabilizer cosets by Fourier postselection: exactly F4 index erasure; exponentially small postselection. **Killed.**
- (iii) Inversion: a *physical* code merges cosets free (S|ψ_L⟩ = |ψ_L⟩), but targeting a specific s costs 1/P(s). **Killed** for per-syndrome decoding.

**Weak salvage.** A replica device with a logical-Bell reference produces random (s′, V_{s′}) pairs with coherent logical labels via logical tomography, to train a learned local decoder outputting non-Pauli recoveries. Classically hard to generate, but essentially simulation as training data (F7) plus generalization assumptions; residual logical angle ~θ^d, so payoff only near threshold. **Originality risk:** low novelty, low value. **Discard**, except as a note on why coherent-noise ML decoding resists quantum help.

---

## 5. Single-query certification of antiunitary (time-reversal) symmetry of black-box dynamics

**Problem.** Verify that an analog simulator's U = e^{−iHt} respects time-reversal symmetry: class AI (T = K) means H real, i.e. Uᵀ = U; class AII (T = iσ_y K) has a twisted condition. Stray T-breaking fields destroy symmetry-protected phases and Kramers pairs.

**Known.** Full process tomography, or Hamiltonian learning then checking that H is real; cost grows with n and precision.

**Mechanism.** (1) Choi state |U⟩⟩ = (U⊗I)|Φ⟩ with a reference register. (2) SWAP|U⟩⟩ = |Uᵀ⟩⟩, so ⟨SWAP⟩ = Re tr(U†Uᵀ)/d, measured by transversal pairwise Bell measurements: **one copy, one query.** (3) For AII insert σ_y^{⊗n} on one side; Kramers-symmetric dynamics give the twisted eigenvalue. (4) Average over random t to test the generator.

**Why quantum.** SWAP across the 2n-qubit Choi state has exponential shadow norm, so memoryless randomized measurements need exponentially many shots; quantum memory (the reference register) gives O(1/ε²).

**Filters.** F1, F3 pass (O(1) quantity); F5 passes (shadow-norm argument). F7 / known work is the problem: very close to LaBorde–Wilde symmetry testing (already rejected as "symmetry-sector spectroscopy"); delta only the antiunitary case via SWAP on the Choi state. **Originality risk: high.** Small, clean, probably known in some form.

---

## Killed during generation

- **Euler characteristic / Witten index of a succinct complex:** alternating sum normalized by 2^n; F3 kills it; with a spectral gap it becomes LGZ-like (excluded).
- **Hellinger affinity between circuit-sampled distributions:** F4 garbage (no clean |√p⟩ states); SZK-hard.
- **Coherent information / capacity lower bounds of succinct channels:** needs exponentially small Rényi purities (F3).
- **Discovering noiseless subsystems via Bell sampling of Choi states:** twirled Choi states are Bell-diagonal, so the data are classical samples; exact version is Gaussian elimination, approximate version LPN-hard both ways.
- **Compiled-circuit equivalence via mirror / DQC1 tests:** non-identity check is QMA-complete; Hilbert–Schmidt tests are blind to subspace-localized bugs.
- **Measurement-based "phase-fixup" merging of histories:** reduces to Fourier sampling (Simon-like), excluded.

**Cross-cutting lesson for Round 3.** Under this lens the survivors produce something the quantum computer is uniquely positioned to emit and that is otherwise classical: a dual certificate (QLDD), a resource-saving measurement schedule (CNSE), a sign certificate. They do not try to speed up estimating one number. Candidates for "new algorithm" status should probably be sought in quantum-computed certificates that a classical verifier can check.

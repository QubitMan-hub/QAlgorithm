# Phase 1 raw output: Applied Researcher (closed-book subagent)

The subagent's output is preserved as written, with no edits after it returned.

---

# Applied Researcher: Phase 1 candidates (closed-book, no tools used)

## Pattern across the ideas (read first)
Working backwards from real problems, most hard steps are **sums of non-negative weights**: network reliability, Bayesian evidence, Boltzmann sums, minimum-cost dynamic programs. These are "stoquastic" (no sign problem), so classical Monte Carlo, MCMC and splitting already work, and quantum help is usually limited to a **quadratic** speedup from amplitude estimation or quantum walks.

Larger-than-quadratic speedups need a hard step with **built-in signs or phases**: Walsh correlations, dual-code (MacWilliams-type) sums, noisy parity structure, wave dynamics. These are rarer in applications. Each idea is tagged with its kind.

A second recurring problem is **additive error**: estimating a weighted count as an amplitude gives error relative to an exponentially large normalisation, usually making the estimate useless.

---

## 1. QK-FCA: quantum Kikuchi fast-correlation attack on LFSR-based stream ciphers *(signed kernel)*
- **Problem:** Recover a stream cipher's internal LFSR state from its keystream. Targets: combiner generators (E0, A5/1-type) and the SNOW family, whose FSM linear approximations yield biased linear equations. These attacks set security margins for deployed ciphers.
- **Best classical:** Fast correlation attacks (Meier–Staffelbach, Canteaut–Trabbia, Chose–Joux–Mitton; FWHT-based decoding, Zhang–Xiao–Meier for SNOW 2.0). Wagner-style parity-check generation gives sparse noisy equations, then decoding. Spectral (Kikuchi level-ℓ) decoding costs ~n^ℓ.
- **Bottleneck:** Decoding a *planted noisy k-XOR* instance (hidden assignment from noisy k-variable parity equations) with bias δ = (2ε)^w, m below the n^{k/2} threshold. Cost is the top-eigenvector computation on a Kikuchi matrix of size C(n,ℓ).
- **Quantum mechanism:** Store ℓ-subsets of variables in a Dicke-type register; treat the sparse Kikuchi matrix as a Hamiltonian with entries signed by equation parity; build a "guiding state" from the equations; run phase estimation to project onto the top eigenspace; measure subset marginals and round to an assignment.
- **Why quantum might help:** Schmidhuber, O'Donnell, Kothari and Babbush (2024) report a quartic speedup over the classical Kikuchi power method on *random* planted k-XOR. New algorithmic work would be: (1) spectral analysis for *structured* hypergraphs (LFSR parity checks are time-shifts of one low-weight polynomial, giving a cyclic symmetry a QFT could exploit, though classical FFTs could too); (2) a Kikuchi construction over GF(2^m) for word-oriented ciphers (SNOW works over GF(2^32)); (3) a realistic resource count.
- **Applications:** Stream-cipher certification, LPN/LWE-style parameter setting, noisy sparse linear inference generally.
- **Closest work:** Schmidhuber et al. 2024 (quantum Kikuchi); Hastings' tensor-PCA quantum algorithms; quantum ISD for codes and LPN (Bernstein; Kachigar–Tillich); Kaplan et al. (quantum symmetric cryptanalysis).
- **Skepticism:** The speedup is against one classical method; practical attacks use BP or ISD-style decoding that may beat Kikuchi on these instances; structured hypergraphs may break the random-instance gap guarantees.
- **Originality risk: MEDIUM.** The algorithmic core exists; the mapping to correlation attacks and the structured/finite-field analysis may be new.

## 2. Q-SPLIT: level-set quantum splitting for rare events (two-terminal reliability, probabilistic model checking) *(stoquastic)*
- **Problem:** Estimate failure probabilities ~10⁻⁹ to 10⁻¹⁵: two-terminal network unreliability (no known FPRAS) and PCTL bounded reachability (rare bugs in probabilistic protocols).
- **Best classical:** Crude Monte Carlo O(1/(pε²)); adaptive multilevel / generalised splitting (Botev–Kroese) ~O(L²·τ_mix/ε²), L ≈ log(1/p) levels, τ_mix the mixing time; Karger-type estimators for the *all-terminal* case.
- **Bottleneck:** Slow MCMC mixing inside each level set, plus 1/ε² samples per conditional probability. Trajectory cloning is splitting's classical engine, and quantum states cannot be cloned.
- **Quantum mechanism:** Choose an importance score S (e.g. failed capacity on the current s–t min-cut, or distance to a bad state). For each level γⱼ build a Szegedy walk Wⱼ on the chain restricted to {S ≥ γⱼ}; move |πⱼ⟩ to |πⱼ₊₁⟩ by projecting onto the next level (success pⱼ ≈ ½, estimated by amplitude estimation); repair the state with walk-based phase estimation or fixed-point amplification, replacing cloning (as in Wocjan–Abeyesinghe annealing); pick levels adaptively by quantum quantile estimation. Output p̂ = ∏ p̂ⱼ.
- **Why quantum might help:** ~√τ_mix per level and 1/ε instead of 1/ε²: **quadratic only**.
- **Applications:** Reliability certification for telecom and power grids, avionics fault trees, statistical model checking.
- **Closest work:** Montanaro 2015 (Monte Carlo, partition functions); Harrow–Wei 2020 (adaptive quantum simulated annealing); Arunachalam et al. 2022; quantum multilevel Monte Carlo (An et al.); possibly quantum nested sampling. Difference: hard level-set constraints and adaptive quantile levels instead of a temperature schedule.
- **Originality risk: MEDIUM-HIGH.** Essentially a re-parameterised annealing schedule.

## 3. Linear-hull "spectroscopy" with a coherent key register *(signed kernel)*
- **Problem:** Cipher designers must bound full-round linear-hull correlations *including key-schedule effects*; MILP/SAT trail search assumes independent round keys and misses cancellation within the hull.
- **Best classical:** Matsui branch-and-bound or MILP/SAT trail search; experimental estimation needs ~1/c² samples per key and mask pair; Goldreich–Levin / Kushilevitz–Mansour finds heavy Walsh coefficients for a *fixed* output mask in poly(n, 1/c) queries.
- **Bottleneck:** Unknown which of 2^{2n} mask pairs (a, b) to test; key-averaged E_k[c_k(a,b)²] unknown for real key schedules.
- **Quantum mechanism:** Prepare |ψ_b⟩ = Σ_k √π(k)|k⟩ ⊗ 2^{-n/2} Σ_x (−1)^{b·E_k(x)}|x⟩ via phase kickback through a full-round cipher circuit; apply H^{⊗n} to x; measuring gives mask a with probability E_k c_k(a,b)². Amplify within a mask class (e.g. low-weight masks); amplitude estimation gives relative precision at O(1/c) cost.
- **Structural observation:** Chabaud–Vaudenay duality: the difference table is the Walsh transform of the squared linear-approximation table. Classical sampling gives difference-table rows free (pick x, output E(x) ⊕ E(x⊕α)); quantum Fourier sampling gives squared linear-table rows. Complementary.
- **Why quantum might help:** Only polynomially (Goldreich–Levin / Kushilevitz–Mansour exist); key-schedule-aware hull values with quadratically less data.
- **Closest work:** Kaplan–Leurent–Leverrier–Naya-Plasencia 2016; Adcock–Cleve (quantum Goldreich–Levin); Li–Yang (Bernstein–Vazirani linear structures).
- **Originality risk: HIGH.**

## 4. Hartmann–Rudolph interference: bitwise-MAP decoding as stabilizer-state overlaps *(signed kernel)*
- **Problem:** Soft-output (bitwise MAP) decoding of short block codes: 5G control channels, low-latency links, deep space.
- **Best classical:** BCJR on a trellis O(n·2^{min(k, n−k)}); Hartmann–Rudolph dual-code sum O(n·2^{n−k}); ordered-statistics and list-decoding heuristics.
- **Bottleneck:** An exponential sum over codewords or dual codewords.
- **Quantum mechanism:** Hartmann–Rudolph writes each bit's LLR as a ratio of two *signed* dual-code sums, exactly the overlaps ⟨ψ_ρ|C⊥⟩ and ⟨ψ_ρ|X_l|C⊥⟩. |C⊥⟩ (uniform over the dual code) is a stabilizer state prepared by a Clifford circuit; |ψ_ρ⟩ = ⊗ⱼ(|0⟩ + ρⱼ|1⟩)/√(1+ρⱼ²), ρⱼ the channel reliability of bit j. Hadamard tests with amplitude estimation give both overlaps, signs handled natively.
- **Honest analysis (own Poisson-summation estimate):** Overlap ≈ 2^{−n[R/2 + H(X|Y) − H₂(X|Y)/2]} (R = rate; H, H₂ = conditional Shannon and Rényi-2 entropies), so cost ≥ 2^{nR/2}: no better than Grover over codewords, worse than classical ISD. Only salvage: a *correlated* reference state instead of product |ψ_ρ⟩ (e.g. from a partial BP pass); open.
- **Closest work:** Decoded Quantum Interferometry (Jordan et al. 2024; reverse direction, a decoder inside a quantum algorithm); BPQM (Renes 2017).
- **Originality risk: LOW-MEDIUM** that it exists; **HIGH** that it gives no speedup.

## 5. Fermionic (Grassmann) field theory for spanning forests and reliability polynomials *(new mechanism)*
- **Problem:** Forest/connectivity generating functions, related to all-terminal reliability (via planar duality) and the q→0 random-cluster model; exact spanning-forest counting T(G; 2, 1) is #P-hard.
- **Best classical:** Deletion–contraction or transfer matrices, exponential in treewidth. Approximation schemes exist: Karger (unreliability), Guo–Jerrum 2018 (reliability), log-concave polynomial methods (Anari et al.) for forests as independent sets of the graphic matroid. **Positive weights are classically approximable.**
- **Quantum mechanism:** Caracciolo–Jacobsen–Saleur–Sokal–Sportiello (2004): forest generating function as a Grassmann integral (Laplacian quadratic term plus quartic term, OSP(1|2) symmetry). Gaussian part maps to fermionic linear optics / Slater-determinant preparation; quartic vertices become non-Gaussian density–density gates via block encodings; a Hadamard test outputs the integral as an amplitude.
- **Why quantum might help:** Interacting fermions are native to a quantum computer and beyond classical Wick-contraction methods. But the normalisation ∏(1 + t·wₑ) is exponentially large, so additive error makes this useless for positive weights. Only possible niche: **complex t**, locating zeros of reliability/forest polynomials (Brown–Colbourn-type, Lee–Yang zeros), where classical sampling fails.
- **Closest work:** Aharonov–Jones–Landau (Jones polynomial); Arad–Landau (tensor-network evaluation); fermionic magic-state simulation (Bravyi–Gosset, Dias–Koenig); Valiant's matchgates.
- **Originality risk: LOW** that it exists; **HIGH** that it gives no useful advantage.

## 6. Reading out transfer-matrix eigenvalues for ladder and strip network reliability *(stoquastic)*
- **Problem:** Long redundant linear infrastructure (multi-track rail signalling, pipeline/power corridors, ladder/mesh on-chip networks, fault-tolerant VLSI arrays) with R(L) ≈ A·λ^L; designers need the per-length exponent λ as a function of width W and topology.
- **Best classical:** Exact transfer matrices on boundary-connectivity states (count ~Catalan(W) or Bell numbers), feasible to W ≈ 12–15; beyond that, transfer-matrix Monte Carlo / population dynamics heuristics.
- **Bottleneck:** Exponentially many connectivity partitions.
- **Quantum mechanism:** Encode non-crossing partitions as Dyck words on 2W qubits; implement the per-column transfer step as block-encoded local maps merging blocks when an edge is added (Temperley–Lieb-like); symmetrise via strip reflection; QSVT singular-value or phase estimation from an embedded small-W eigenvector. **Reading out λ gives relative precision on the growth rate, avoiding the additive-error problem.**
- **Why quantum might help:** poly(W) qubits vs Catalan(W) memory. Risks: (1) normalisation loss if the product of local norms ≫ λ; (2) gap shrinks like 1/W at criticality; (3) positive matrices make classical population Monte Carlo a strong competitor. Likely heuristic or polynomial.
- **Closest work:** Temperley–Lieb representations in Aharonov–Jones–Landau; 2D-classical / 1D-quantum correspondence; sequential and PEPS state generation.
- **Originality risk: MEDIUM.**

## 7. Q-Phylo: coherent tree-prior states with tempered quantum walks for Bayesian phylogenetic evidence *(stoquastic)*
- **Problem:** Marginal likelihoods and Bayes factors for substitution/clock model choice, plus mixing over tree topologies (known pain point in MrBayes/BEAST); phylodynamics for epidemic tracking.
- **Best classical:** MCMC with stepping-stone or path sampling, ~(#temperatures)·τ_mix/ε², times Felsenstein pruning O(n·L·s²).
- **Bottleneck:** Mixing time over SPR/NNI topology moves; many tempered chains.
- **Quantum mechanism:** Tree priors (Yule, coalescent) are *sequential processes*, so a coherent ranked-history register of O(n log n) qubits prepares |prior⟩ cheaply; reversible Felsenstein pruning writes the log-likelihood to a register; anneal β = 0 → 1 with Szegedy walks of the SPR chain; amplitude estimation on ratios Z(βᵢ₊₁)/Z(βᵢ) gives log evidence.
- **Why quantum might help:** Quadratic in mixing time and precision; large constants (reversible pruning over L ≈ 10⁴–10⁶ sites is heavy).
- **Closest work:** Montanaro 2015; Harrow–Wei 2020; quantum MCMC; QUBO formulations of maximum parsimony.
- **Originality risk: MEDIUM.** Application new-looking; mechanism known.

## 8. Quantum (min,+) Valiant recursion for RNA folding and weighted CYK parsing *(baseline)*
- **Problem:** Minimum-free-energy RNA secondary structure (Nussinov/Zuker) and weighted CFG parsing, O(n³); long RNAs (~30 kb viral genomes) are folded in windows.
- **Best classical:** O(n³), or Õ(n^{2.82}) via bounded-difference (min,+) products (Bringmann–Grandoni–Saha–Vassilevska Williams 2016).
- **Bottleneck:** (min,+) products of DP sub-blocks.
- **Quantum mechanism:** Valiant-style recursion with quantum minimum finding per (min,+) product (~Õ(n^{2.5})); DP tables in a QRAM rewritten between stages.
- **Why quantum might help:** Polynomial only; needs an n²-entry QRAM; fine-grained conditional lower bounds limit further gains.
- **Closest work:** Quantum APSP and (min,+) products (Dürr–Heiligman–Høyer–Mhalla); quantum Dyck, LCS and edit-distance results (Ambainis et al., Akmal–Jin, Boroujeni et al.).
- **Originality risk: MEDIUM-HIGH.** Essentially a Grover extension; included only as a baseline.

**Rejected quickly:**
- Genome assembly: Eulerian paths and the BEST theorem are classically polynomial.
- Max-flow: classical almost-linear-time algorithms exist.
- Quantum-walk graph kernels for malware call graphs: classically simulable at real sizes.
- Planted motif finding via QAOA: heuristic, already done.
- Narrow-passage motion planning via glued-trees-style walks: real configuration spaces lack the needed symmetry.

---

## Top 2 ranking
1. **QK-FCA (idea 1).** The only candidate where a real, economically relevant problem reduces to a *signed* planted-inference kernel with a known super-quadratic quantum speedup (quartic over classical Kikuchi), leaving genuine algorithmic work: structured LFSR hypergraphs, Kikuchi over GF(2^m), shift-symmetry exploitation, resource counting. Main doubt: classical BP and ISD-style decoders may dominate Kikuchi on these instances, so the advantage must be measured against the best attack, not the spectral one.
2. **Q-SPLIT (idea 2).** Broadest applicability (reliability, verification, fault trees), with a credible path to a *provable* quadratic advantage on a problem with no classical FPRAS (two-terminal unreliability). New element: walk-based level-set state transfer replacing trajectory cloning. Main doubt: it may just be quantum annealing with a different schedule.

**Dark horses for Phase 2 stress-testing:** ideas 4 and 5, the most original mechanisms (signed dual-code and Grassmann interference), though the agent's own estimates say they are dead as stated. Worth revisiting only with a correlated reference state (idea 4) or a complex-parameter use case (idea 5).

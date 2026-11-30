# Phase 1 raw output: Classical Algorithm Researcher (closed-book subagent)

The subagent's output is preserved as written, with no edits after it returned.

---

# Classical Algorithm Researcher: Phase 1 candidates (closed-book)

No tools used, no files read; everything from memory. All citations are from memory and need checking in Phase 2.

## Self-filters
1. **No "Grover the inner loop."** The quantum part must change the structure of the computation, not just speed up a search.
2. **Sign-problem test.** A sum over paths/histories with nonnegative weights is usually estimable by classical Monte Carlo to the same additive precision as a quantum circuit, ruling out exponential advantage. Interference matters only when weights carry cancelling signs/phases, or when high-degree spectral filters are needed.
3. **Normalization test.** Block-encoding a product of k non-unitary steps costs ~α^k; many "elegant" mappings fail here.
4. **Input-model honesty.** For explicit n-item data, near-linear classical methods leave at best polynomial speedup (and need QRAM). Exponential claims need implicitly defined, exponentially large objects.

---

## 1. Coset-Decoded Interferometry over S_n (non-abelian DQI for permutation problems)
- **Problem:** Approximate optimization over permutations: Max-QAP (facility layout, scheduling with interaction costs), Max-TSP-type objectives, permutation flow-shop surrogates.
- **Best classical:** Exact QAP by branch-and-bound with Gilmore–Lawler or SDP bounds, practical to n≈30–40; Max-QAP ~Õ(√n)-approximation (Nagarajan–Sviridenko, from memory); tabu search / simulated annealing in practice; Kondor (~2010) classical S_n-Fourier branch-and-bound for QAP.
- **Bottleneck:** Huge S_n; weak convex relaxations of QAP.
- **Quantum mechanism:** f(π) = Σ_j w_j·1_j(π) with constraints 1_j = "π(i)=a and π(i′)=a′". Key observation: each 1_j is the indicator of a coset σS_{n−2}τ, and a product of ℓ such indicators is the indicator of extensions of a partial matching M_J, again a Young-subgroup coset (or empty). Following DQI (Jordan et al. 2024), prepare Σ_ℓ c_ℓ Σ_{|J|=ℓ} w_J |J⟩ ⊗ |F(Coset(M_J))⟩ (F = S_n Fourier transform, Beals); the coset's Fourier image lives only on irreps with λ₁ ≥ n−2ℓ. "Decode" by uncomputing J from the Fourier register; inverse QFT gives Σ_π P(f(π))|π⟩ for chosen polynomial P; measure.
- **Why quantum might help:** DQI-type guarantees (semicircle-law tradeoff between decoding radius ℓ and m) give approximation ratios with no known classical analogue. If decoding works for structured instances (A, B Cayley-graph or association-scheme matrices), advantage in approximation quality could be superpolynomial.
- **Open core problem:** In abelian DQI the syndrome map y ↦ Bᵀy sends distinct small-weight y to orthogonal Fourier basis states. Here Fourier images of different cosets are not orthogonal, so decoding becomes: "coherently recover a sparse partial matching from its low-degree S_n-Fourier footprint."
- **Applications:** Facility layout, VLSI placement, keyboard/hospital layout, assignment with interactions, possibly sequence alignment with reordering.
- **Originality:** New DQI "code" class: permutations and coset constraints instead of characters. Must be distinguished from DQI/OPI, Regev-style reductions, Yamakawa–Zhandry, S_n hidden-subgroup Fourier sampling (Moore–Russell–Schulman negative results are a warning sign), and Kondor's classical S_n QAP work. QFT is only a subroutine.
- **Risk of already existing:** **Medium.** DQI generalizations are active; non-abelian variants may have been tried.

## 2. Coherent Occupancy Rotations (garbage-free set partitioning)
- **Problem:** Exact cover / set partitioning: crew pairing, timetabling, exact-cover puzzles, k-set packing.
- **Best classical:** O*(2^{|U|}) DP or inclusion–exclusion (Björklund–Husfeldt–Koivisto); Knuth's DLX backtracking; ILP with column generation in practice.
- **Bottleneck:** DP memoization over 2^{|U|} unions; random/Grover search over subcollections ignores that different collections reach the same union.
- **Quantum mechanism:** Only |U| "element covered" qubits; no record of chosen sets. For each set S in a fixed order, apply the two-level Givens rotation R_S(θ) between |0_S⟩ and |1_S⟩, identity on partially occupied S. Unitary, and it erases history. Packings with the same union land on the same basis state and interfere, so the amplitude vector is the DP table held coherently in |U| qubits. Measure or amplify |1^U⟩. Ignoring signed annihilation branches (higher order in sin θ): Pr_q ≈ w(U)² / Σ_T w(T)² vs Pr_classical-sampling ≈ w(U) / Σ_T w(T). Toy check: U={1,2}, sets {1},{2},{1,2}, θ=π/4: quantum 1/2 vs classical 1/4.
- **Why quantum might help:** Success probability quadratic in the weighted solution count: beats Grover by ~√(#solutions) in general, more on "collision-concentrated" instances where the target union is reached by unusually many histories. Polynomial in general; bounded by unitarity.
- **Applications:** Airline crew pairing, school timetabling, chemical isomer enumeration, tiling.
- **Originality:** Witness erasure via occupancy-controlled rotations. Distinguish from Aharonov–Ta-Shma garbage-free state generation, quantum counting, Montanaro backtracking, Ambainis et al. subset-DP speedups (SODA 2019).
- **Risk of already existing:** **Medium.** Main analytic risk: annihilation (sign) branches.

## 3. Gauge-Walk Holonomy Estimation (quantum group synchronization)
- **Problem:** Group synchronization / cocycle-triviality testing. Edge labels g_uv ∈ Z_2, U(1) or SO(3); find node values with g_uv ≈ h_u h_v⁻¹, or estimate frustration. Examples: cryo-EM orientations, SLAM, clock sync, haplotype phasing (Z_2; HapCUT is max-cut based), HodgeRank consistency (flows exponentiated into U(1)).
- **Best classical:** Spectral method (Singer 2011) with Lanczos Õ(m/√gap); SDP or Burer–Monteiro. Exact optimization is MaxCut/Unique-Games-hard.
- **Bottleneck:** Implicit graphs (2^n nodes) cannot store vectors; path-sampling estimates of 1/poly-resolution spectral filters blow up (Chebyshev cancellations plus complex holonomy phases).
- **Quantum mechanism:** State |v⟩⊗|fiber⟩, H_g = Σ |u⟩⟨v|⊗ρ(g_uv) + h.c. SO(3) lifted to SU(2) becomes a spin-½ particle hopping through SU(2) link variables (the ±1 lift ambiguity is itself a Z_2 gauge field; avoid via spin-1). Qubitized walk plus QPE/QSVT eigenvalue thresholding; guiding state from spanning-tree gauge fixing Σ_v |v⟩⊗ρ(h_v^tree)|χ⟩. Outputs: λ_min(L_g) (frustration certificate) and samples of low-energy synchronizations. Flatness ⇔ L_g unitarily equivalent to L_0, so spectral differences certify holonomy.
- **Why quantum might help:** Honestly, any sparse Hamiltonian is a particle in a U(1) gauge field on its sparsity graph, so the implicit version is exactly guided sparse-Hamiltonian ground energy (BQP-complete at 1/poly precision, Gharibian–Le Gall). Explicit cryo-EM-scale data: no meaningful speedup. Low-degree Wilson-loop moments are classically estimable by closed-walk sampling. By-product: Z_2 sign-frustration of an operator's off-diagonal entries is the obstruction to curing its sign problem with a diagonal gauge, a diagnostic for where filter 2 bites.
- **Originality:** Mostly a problem mapping. Distinguish from LGZ, DQC1 trace estimation, magnetic/lattice-gauge quantum walks, curing non-stoquasticity (Marvian–Lidar–Hen; Klassen–Terhal).
- **Risk of already existing:** **Medium-high.**

## 4. Pauli-Exclusion Path Filter (fermionic extensor coding)
- **Problem:** k-path detection and approximate counting; k-tree, k-packing.
- **Best classical:** Color coding 2^{O(k)}; Koutis–Williams O*(2^k) via characteristic-2 group algebras; narrow sieves O*(1.66^k) (undirected); Brand–Dell–Husfeldt exterior-algebra extensor coding 4^k·poly for approximate counting.
- **Bottleneck:** Need a nilpotent algebra (squares vanish) without destructive cancellation; classical cost is the algebra dimension, 2^k to 4^k.
- **Quantum mechanism:** The exterior algebra is a fermionic Fock space. Random φ_v ∈ C^k; pair operator P_v = a†(φ_v) b†(φ̄_v) over two species. P_v² = 0, so vertex-repeating walks vanish exactly; P_v is even, so pairs commute and each simple path contributes |det Φ_S|² ≥ 0 (Cauchy–Binet-style squaring, no sign cancellation; one-sided test, zero amplitude with no k-path). Transfer operator T = Σ_{(u,v)} |v⟩⟨u| ⊗ P_v, applied k−1 times via LCU.
- **Why quantum might help:** Probably doesn't. Normalization kills the naive version: success ~|det|⁴/α^{2k} ≈ (eΔ)^{-2k}. A unitary version hits injectivity (walker's predecessor unrecorded), pushing back to Montanaro-style backtracking.
- **Value:** A clean new mechanism (Pauli exclusion as an algebraic self-avoidance filter); might combine with #2.
- **Closest work:** Brand–Dell–Husfeldt; matchgates / fermionic linear optics; Ambainis DP speedups.
- **Risk:** **Medium** of already existing; **high** of no speedup.

## 5. Torsion-weighted high-dimensional spanning trees
- **Problem:** Estimate normalized log τ_d(X) = Σ_T |H_{d−1}(T;Z)|² (Kalai; Duval–Klivans–Martin) for clique/Rips complexes; captures homological torsion invisible to field persistent homology; relates to torsion growth / L²-torsion (Bergeron–Venkatesh).
- **Best classical:** O(N^ω) determinant or stochastic Lanczos log-det; N ~ n^{d+1}.
- **Bottleneck:** Signed up-Laplacian is non-stoquastic, so random-walk estimators fail (for the ordinary graph Laplacian, log det/N is classically easy via return probabilities).
- **Quantum mechanism:** LGZ-style block encoding of L_up, QSVT log polynomial on [δ,1], Hadamard test on the maximally mixed state over d-cliques; kernel fraction gives Betti numbers as a by-product.
- **Why quantum might help:** Only in the LGZ regime (dense clique complexes, moderate gap δ); inherits LGZ caveats including Apers–Gribling–Sen–Szabó dequantization.
- **Originality:** New target in the LGZ family; an extension, flagged as such.
- **Risk:** **High.**

## 6. Kikuchi-spectral planted motif discovery
- **Problem:** Planted (l,d)-motif finding in DNA (transcription factor binding sites), e.g. Pevzner–Sze (15,4) "subtle motif" regime.
- **Best classical:** PMS8/qPMS9 neighborhood enumeration ~t·L²·C(l,d)·3^d; MEME/EM, Gibbs sampling, Buhler–Tompa random projection.
- **Bottleneck:** Low signal-to-noise in pairwise statistics; planted structure is a t-partite near-clique of l-mers.
- **Quantum mechanism:** Level-r Kikuchi operator over r-subsets of windows with entries = q-wise consensus statistic minus background; Hastings-style phase estimation from a data-derived guiding state samples planted windows.
- **Why quantum might help:** At most quartic speedup in Kikuchi dimension (Hastings 2020; Schmidhuber et al. 2024); thresholds must be re-derived for discrete mutation noise.
- **Originality:** Application only; mechanism known.
- **Risk:** **Medium** for the application; **high** for the mechanism.

---

## Ranking
**#1: Coset-Decoded Interferometry over S_n.** Most substantive open algorithmic core (decoding partial matchings from their low-irrep Fourier footprint); credible route to superpolynomial approximation advantage; targets problems (QAP) with weak classical relaxations. If decoding fails, it fails informatively, connecting to known S_n Fourier-sampling limits.

**#2: Coherent Occupancy Rotations.** New, simple mechanism (unitary, garbage-free DP where solutions interfere) with a precisely characterized gain (Pr_q ≈ w(U)²/Σw(T)²) that can be proven or refuted quickly. Likely a polynomial "super-Grover" gain with an honest bound; may combine with #4's exclusion filter.

#3 (Gauge-Walk Holonomy) is the most immediately useful but least original: a strong mapping onto a known primitive.

## Rejected (with reasons)
- **Inclusion–exclusion / narrow sieves via interference:** exact signed sums hit the parity lower bound (~N/2 queries).
- **Tropical problems (alignment, max cycle mean, Viterbi) via Maslov dequantization:** reduce to Perron roots of nonnegative matrices (stoquastic); Monte Carlo already works.
- **Non-backtracking / Ihara-zeta walks, Kirchhoff log-det, Markov-chain lumping:** nonnegative path sums, classically sampleable.
- **Graph-state cut-rank for rank-width:** GF(2) rank is classically cheap.
- **Genus-g perfect-matching counting via superposition over spin structures:** normalization kills it; classical is already 4^g·poly.
- **MacWilliams / weight-enumerator filtering:** covered by filtering and DQI work (Chen–Liu–Zhandry; De las Cuevas et al.).
- **Jaccard similarity via swap test:** MinHash already matches it.
- **k-XOR via Hadamard convolution:** reduces to Grover over tuples.

# Round 2 raw output: Structure-first theorist (closed-book subagent)

The subagent's output is preserved as written, with no edits after it returned.

---

# Round 2, structure-first lens: six ideas, each attacked

**Summary.** Six ideas, each attacked: four die outright, one survives only as a narrow primitive, one survives with medium originality risk. The deaths produced three new filters, F8–F10, for the shared checklist. Closed-book: no search, browsing or files.

---

## Idea 1: Gross-point Hecke spectroscopy (sampling eigenforms weighted by L-values) — DIES (new filter F8)

- **Structure.** The ℓ-isogeny graph of supersingular curves over F_{p²} has ~p/12 vertices; its adjacency operator is the Brandt matrix, i.e. Hecke T_ℓ on weight-2 forms of level p. The Gross-point state |CM_D⟩ is a uniform superposition over the h(D) supersingular reductions of curves with CM by O_D. By Gross–Waldspurger, |⟨f|CM_D⟩|² ∝ L(f,½)·L(f⊗χ_D,½).
- **Mechanism.** Neighbours are computable via modular polynomials, so phase estimation on the Hecke walk is efficient; on |CM_D⟩ it samples eigenforms f (as a_ℓ(f)) weighted by central L-values.
- **Classical baseline.** Modular symbols / Brandt matrices cost poly(p), exponential in log p. Chebyshev moments at walk length k count cyclic ℓ^k-isogenies between Gross points; classical quaternion lattice enumeration costs ~ℓ^k/p, exponential once k ≫ log p.
- **Filters.** Passes F1 (signed Chebyshev / non-backtracking moments), F2 (not a basis-sandwiched permutation), F3 (walk has norm 1).
- **Self-attack (fatal).** Phase estimation reaches only 1/poly resolution while eigenvalue gaps are ~1/p. In a Ramanujan graph, the local spectral measure of any efficiently preparable state at resolution δ is Kesten–McKay, plus computable short-CM-cycle corrections, plus fluctuations ~√(δ/p) (arithmetic quantum ergodicity; Duke / Michel–Venkatesh equidistribution). The whole quantum output is classically predictable.
- **Large D does not rescue it.** Preparing |CM_D⟩ then needs index erasure over the class-group orbit, which is CSIDH-hard (F4); equidistribution holds anyway.
- **F8 "equidistribution filter."** In arithmetic/expander settings, any 1/poly-resolution spectral statistic of a natural state is fixed by local tree structure plus an equidistribution theorem. A quantum speedup must target a quantity not equidistributed at 1/poly scale.

## Idea 2: Gauss-sum phase oracle plus QFT over the character group, a Kloosterman-weighted sampler — survives only as a primitive; useful applications die (new filter F9)

- **Problem.** Kloosterman sums K(a,b;p) mod a large prime p, also the F_p linear spectrum of the inversion S-box in ZK-friendly hash/cipher designs (Griffin, Anemoi-style). Classical cost O(p); no known poly(log p) algorithm for prime fields. In binary/ternary fields K is an elliptic-curve Frobenius trace, so SEA/Satoh solve it classically (dead case).
- **Mechanism.** K(t) = (1/(p−1))·Σ_χ χ̄(t)·G(χ)². Run van Dam–Seroussi Gauss-sum phase estimation coherently over χ_j (discrete logs via Shor), giving a unit-modulus phase oracle j ↦ G(χ_j)²/p. A QFT over Z_{p−1} gives amplitude K(t)/p at index t; measuring samples t ∈ F_p* with probability ≈ |K(t)|²/p² (density 4cos²θ_t relative to uniform).
- **Filters.** F1 phases; F2 QFT does not commute with the computational basis; F4 clean uncompute; F5 classical sampling would need G(χ) or K(t), each O(p).
- **Self-attack.** (1) Each amplitude is ~2/√p, so any single K(t) needs ~√p repetitions: only quadratic, i.e. amplitude estimation. (2) Every 1/poly-precision statistic of the sampled t is an algebraic trace sum (e.g. Σ_{t≤H}|K(t)|², correlations with other trace functions), given by Deligne/Katz as main term + O(p^{-1/2}), so classically predictable. (3) The mechanism is van Dam–Seroussi plus Fourier sampling (F6/F7 territory).
- **F9 "Deligne barrier."** For quantities built from algebraic exponential sums over F_q, quantum additive-error access sees only the predictable main term. A quantum algorithm would need an operator whose eigenvalue *is* the normalized Frobenius angle; nothing efficient realizes that rank-2 cohomology.
- **Status.** Only salvage: a statistic mixing Kloosterman angles with non-algebraic sets (primes, cipher outputs), where equidistribution is only conjectural. No compelling use found.

## Idea 3: Spin-structure (GSO) superposition for counting perfect matchings in non-bipartite / high-genus graphs — DIES

- **Problem.** Count perfect matchings in non-bipartite graphs: no FPRAS known (Štefankovič–Vigoda–Wilmes: canonical chain fails). Galluccio–Loebl: #PM is a signed sum of 4^g Pfaffians over spin structures.
- **Mechanism.** 2g holonomy qubits in |+⟩; controlled fermionic-Gaussian (matchgate) circuits with twisted boundary conditions; read the spin-structure sum (GSO projection) as one amplitude.
- **Self-attack.** Each Pfaffian is classically poly-time; classical Monte Carlo over spin structures has variance ≤ max|Pf|², and the quantum amplitude carries the same 2^g normalization (F3), so at best quadratic. In the useful regime g ~ n both scale like 2^g·max|Pf|/#PM. **Dead** (classical MC over the sign index plus F3).

## Idea 4: Fourier sampling of a periodic lattice Gaussian for the smoothing parameter (GapSPP) — DIES

- **Problem.** Estimate η_ε(L), central to lattice cryptography; only poly-factor approximations known classically.
- **Mechanism.** Prepare the periodic Gaussian on R^n/L; QFT samples w ∈ L* with probability ∝ ρ_{1/s}(w)²; the nonzero-w fraction estimates ε.
- **Self-attack.** The *coherent* periodic Gaussian requires erasing the continuous sample e from (e mod L): BDD on overlapping bumps, exactly the obstacle in Regev's reduction (F4). Without erasure the register is a classical mixture and the QFT outputs garbage; where erasure is possible (s ≪ λ₁), ε is trivially large. **Dead (F4).**

## Idea 5: Complex weight enumerators of stabilizer codes under coherent (over-rotation) noise — DIES or already known

- **Quantity.** ⟨C|u^{⊗n}|C⟩ for a CSS state.
- **Single-axis case.** With an X rotation, ⟨C|e^{iθΣX}|C⟩ = e^{inθ}·E_{d∈C⊥}[e^{−2iθ|d|}] by MacWilliams: a Monte Carlo average over dual codewords, classical (F2: Hadamard maps C to C⊥ and X to Z).
- **Mixed-axis case.** With an (X+Z)/√2 axis it becomes a joint enumerator over disjoint-support codeword pairs; classical MC pays the Pauli 1-norm (|cos θ|+|sin θ|)^n, so it survives F1–F5.
- **Why it still fails.** This is the Clifford–product–Clifford amplitude class already covered by Knill–Laflamme quadratically signed weight enumerators and Shepherd's binary-matroid / IQP work. **Dead (F7).**
- **Related check: Bell sampling of a cipher's Choi state.** For Σ|x⟩|P(x)⟩, the (a,b) marginal is exactly DP(a,b)/N, reproducible classically (random a, random x); only the Walsh part is quantum, and that is plain Fourier sampling. Dead.
- **F10 "marginal dequantization."** Always compute the marginals of a Bell/Fourier sampler on graph/Choi states of classical maps: they are often classically samplable, and the quantum-only part is usually known Fourier sampling.

## Idea 6: Agnostic cubic Goldreich–Levin (list-decoding RM(3), the algorithmic U⁴-inverse step) by derivative-wise stabilizer bootstrapping plus integration — SURVIVES, medium-high risk

- **Problem.** Given oracle access to f: F₂ⁿ → F₂ with correlation ε to an unknown cubic c, find a cubic with correlation ≥ poly(ε). Applications: higher-order (cubic) approximation attacks on stream ciphers and S-boxes; third-order nonlinearity profiles; list-decoding RM(3) beyond the unique radius; testing PRGs against degree-3 tests.
- **Classical baseline.** Cubic Goldreich–Levin (Kim–Li–Tidor, from memory) runs in poly(n) time but its ε-dependence inherits the U⁴-inverse bounds (at least exponential, possibly tower-type). Even the quadratic case (Tulsiani–Wolf) is exp(poly(1/ε)). In the cryptographic regime ε = 1/poly(n) these become exponential.
- **Quantum mechanism.**
  1. For random a, two oracle calls prepare |D_a f⟩ = 2^{-n/2}·Σ(−1)^{f(x)+f(x+a)}|x⟩. If f correlates ε with c, then E_a[corr(D_a f, D_a c)²] ≥ ε^{O(1)} (Cauchy–Schwarz / U⁴ ≥ U³ link).
  2. Quantum agnostic stabilizer learning (Bell difference sampling / stabilizer bootstrapping, quasi-poly in 1/τ) on |D_a f⟩ gives a short list of quadratics q_a ≈ D_a c.
  3. Integrate: find a cubic c with D_a c ≈ q_a on many a. Linear over F₂ in c's coefficients once one consistent list element per a is chosen; the selection is a constraint problem on the cocycle condition q_{a+b} = q_a + D_a q_b + q_b (+ lower order), solved by random restriction to a small subspace of a's and extension by linearity.
- **Why quantum helps.** Step 2 needs Bell difference sampling, interference across the full 2ⁿ-amplitude phase state, which classical query algorithms cannot reproduce; classical methods reach quadratic structure only via U³-inverse combinatorics, exponential in 1/ε. Likely gain: exp-or-tower(1/ε) down to quasi-poly(1/ε), a superpolynomial separation at ε = 1/poly(n), not in n.
- **Filters.** F1 ±1 phases; F2 Bell basis entangling, non-commuting with computational basis; F3 no non-unitary products; F4 clean derivative-state preparation, integration is classical post-processing (no coherent history merge); F5 per-a Weyl-operator distribution not band-limited or classically sequentially samplable from queries; F6/F7 the risk (below); F8–F10 output is a specific polynomial, not a spectral statistic, and under F10 the a-register marginal of Bell difference sampling is uniform, so classical sampling matches only that trivial part.
- **Best dequantization attempt.** Classical quadratic GL on each D_a f costs exp(1/ε) per a (that is the gap, so no dequantization). Classical "sample then fit" with random restrictions to low-dimensional V loses ε per restriction and does not find global cubics. It fails *unless* a classical poly(1/ε) quadratic GL exists: an open combinatorial question tied to the polynomial Freiman–Ruzsa conjecture over F₂ⁿ, proved by Gowers–Green–Manners–Tao in 2023. **Most serious threat:** PFR gives polynomial U³-inverse bounds, and an algorithmic version could make classical quadratic GL poly(1/ε), cutting the advantage to polynomial.
- **Closest known work.** Gross–Nezami–Walter (Bell difference sampling); Grewal–Iyer–Kretschmer–Liang (stabilizer estimation); Chen–Gong–Ye–Zhang (agnostic stabilizer tomography / bootstrapping); Arunachalam–Bravyi–Dutt–Yoder (exact learning of degree-d phase states); Kim–Li–Tidor (classical cubic GL). **Delta:** agnostic degree-3 decoding from oracle access via derivative states, quantum quadratic agnostic learning, and cocycle-tolerant integration; none of the above does agnostic cubic, and the exact learners need noiseless phase states.
- **Originality risk:** medium-high. The mechanism is a composition (F7-adjacent), and an algorithmic PFR could shrink the gap.

---

## Ranking

1. **Idea 6 (quantum agnostic cubic Goldreich–Levin).** The only idea passing F1–F10, with a concrete object as output rather than a statistic. Next: check whether algorithmic PFR gives poly(1/ε) classical *quadratic* GL (if yes, demote); check Kim–Li–Tidor's exact ε-dependence; check that integration needs only poly(n, 1/ε) list elements.
2. **Idea 2 (Gauss-sum phase oracle → Kloosterman-weighted sampler).** A real quantum-only primitive for F_p inversion S-boxes and Kloosterman statistics, useful only if a non-algebraic, non-equidistributed target statistic exists. Ranked second mainly for its sharp open question: find a task where samples t ∼ |K(t)|² beat F9.

## New filters for the shared checklist

- **F8 equidistribution:** 1/poly-resolution spectral statistics on arithmetic or expander objects are classically predictable from local structure plus equidistribution.
- **F9 Deligne barrier:** additive-error access to algebraic exponential sums sees only the main term; amplitudes are ~q^{-1/2}.
- **F10 marginal dequantization:** Bell/Fourier sampling on graph/Choi states of classical maps often has classically samplable marginals; check them before claiming a gain.

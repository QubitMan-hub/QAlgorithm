# Round 2 raw output: Classical-algorithm reformulator (closed-book subagent)

The subagent's output is preserved as returned, with no edits afterwards.

---

# Round 2: classical algorithms with sign/phase certificates, rebuilt for quantum

**Bottom line:** 7 ideas examined. 5 did not survive self-dequantization attacks; the 2 that remain hold only under stated conditions. The most useful output is the kills: four general filters (F8–F11) for screening future ideas.

---

## 1. Isometric Holographic Transformations (IHT), rank 1 (conditional)

**Problem.** Complex-weighted Holant / #CSP instances on arbitrary non-planar graphs: partition functions at complex parameters (Fisher and Lee–Yang regions), complex-weighted constraint counting, signed matching polynomials.

**Classical algorithm and boundary.** Valiant's holographic algorithms seek a basis change T∈GL(2) on every edge that turns all signatures into matchgates, after which Pfaffian/FKT gives an exact answer. The Cai–Lu basis-collapse theorem and complex Holant dichotomies say this, plus the affine and product types, is everything classically tractable; outside, the problem is #P-hard.

**Quantum mechanism.** Keep Valiant's search but target *isometries* instead of matchgates.
- For a fixed in/out split and orientation at each vertex, find a gauge G_e = g_e†g_e with T_v†(⊗_out G)T_v = c_v²(⊗_in G).
- For symmetric signatures with a single 2×2 T, this is a small polynomial system in ~3 real parameters per signature class; arities fix the in/out splits up to a counting constraint.
- The gauged network is then an isometric circuit: sources prepare states, internal vertices are isometries, sinks are partial isometries of norm 1.
- Run it and estimate Z/C with a Hadamard test, where C = ∏c_v is an explicit, classically computed normalization certificate.

**Why quantum helps.** Once isometric, Z/C is a general circuit amplitude, BQP-hard to estimate. The best classical additive window known to the agent is F8 below, worse by a factor ∏√(in-dim).

**Filters.** F1: complex signatures give genuine cancellation. F2: T non-diagonal, so basis changes do not commute. F3: the central point; normalization is certified before any quantum run, so you know in advance whether the answer is meaningful. F5: output not low-rank or sequentially samplable. F6/F7: the new part is the classical certificate search and the resulting tractability class, not the Hadamard test.

**Dequantization attempts.** Classical overlap sampling (CT-overlap, F8) reaches only ε·C·2^{Ω(|E|)}. If isometrizable signatures fall into the affine or matchgate classes, the problem is classically exact, so the interesting region is IHT minus Cai's tractable classes. That region is not empty: Ising at non-Clifford imaginary temperatures belongs to it.

**Main risk.** Useful only when |Z|/C ≥ 1/poly; natural instances may often fail this (see idea 2, where the matching signature fails exponentially).

**Concrete test.** The monomer–dimer signature [λ,1,0,…] seems to admit a non-diagonal G for complex λ (arity-3 case worked through but not finished). Barvinok and Patel–Regts give classical FPTASes off the negative real axis, so only the #P-hard negative-axis region matters. Check whether C/|Z| is polynomial there.

**Closest work.** Valiant 2004/08; Cai–Lu (basis collapse); Backens 2017 (SLOCC entanglement classes for Holant dichotomies, used for classical hardness, not quantum algorithms); Arad–Landau 2010 and De las Cuevas et al. 2011 (quantum additive approximation, gauge taken as given); isoTNS (Zaletel–Pollmann 2020).

**Delta.** A dichotomy-style classification of isometrizable signature sets, plus the normalization certificate. **Originality risk: medium.** It is a framework; no separation yet.

---

## 2. Anyonic Kasteleyn: crossing-phase matching sums S_θ, rank 2 (conditional)

**Problem.** For a fixed drawing D of G, compute S_θ(G,D) = Σ_M w(M)·e^{iθ·cr_D(M)} over perfect matchings M, where cr_D(M) counts crossing pairs of edges in M.
- θ = π gives the Pfaffian, classical in polynomial time for any drawing (Norine's drawing–Pfaffian identity).
- θ = 0 gives #PM.
- On a convex drawing of K_2n with q = e^{iθ}, this is the Touchard–Riordan q-hafnian.
- For real q in (0,1), the sum is a pseudoknot-penalized RNA pairing partition function.

**Classical algorithm and boundary.** FKT is exact because a planar drawing needs only fermionic swaps (fSWAP), which are matchgates. Each crossing needs a non-Gaussian gate; expansion or Gaussian-extent methods cost 2^{O(c)} for c crossings.

**Quantum mechanism.** Matchgrid on edge-qubits; each crossing becomes an anyonic swap fSWAP·CPhase(θ−π) on the two crossing edges' occupations; a Hadamard test estimates S_θ divided by the network normalization. The crossing number c can be polynomial.

**Filters.** F1: phases for θ ≠ 0, π; for real q > 0 the weights are nonnegative, so the RNA application is classically Monte-Carlo estimable and killed. F2: passes. F3: **fails** for the EXACT-ONE signature. With the natural isometric gauge (g = 1/√(d−1), c_v = √(d−1)), Bregman/Kahn–Lovász give #PM/C ≤ (6^{1/6}/√2)^n ≈ 0.953^n for cubic graphs; since |S_θ| ≤ #PM, the output is exponentially useless at every θ.

**Dequantization.** Not needed; dies on F3 unless the signature is replaced by an isometrizable one (e.g. complex monomer activity; see idea 1's test).

**Closest work.** Jozsa–Miyake 2008; Brod–Galvão 2011 (matchgates + SWAP universal); Gaussian-extent simulation (Dias–König; Reardon-Smith et al.).

**Delta.** Identifying a drawing's crossing number with its count of non-Gaussian gates, giving a combinatorial family interpolating Pfaffian and hafnian. **Originality risk: medium-low. Viability risk: high.**

---

## 3. Kempf–Ness / operator-scaling gauge for quantum contraction (killed)

**Idea.** Minimize ∏‖T_v‖_F over GL gauges on each edge (geodesically convex, solvable by Gurvits / Garg–Gurvits–Oliveira–Wigderson scaling), then contract quantumly with error ε·cap.

**Kill (new filter F8).** For any network whose vertices split into two induced forests (every max-degree-3 graph, many planar graphs), Z = ⟨A|B⟩ is an overlap of two classically tractable states. Sampling x from |B(x)|² and averaging A(x)*/B(x)* gives Z ± ε∏‖T_v‖_F classically (Van den Nest). Any quantum claim normalized by the product of Frobenius norms is therefore dequantized. Advantage needs α = ∏‖T_v‖_op ≪ ∏‖T_v‖_F, i.e. near-isometric tensors, which motivates idea 1. Operator-norm gauge optimization is not convex.

## 4. Spin-structure superposition for genus-g Pfaffians, and Godsil–Gutman signings (killed)

**Idea.** On a genus-g surface, #PM = 2^{−g} Σ_s (−1)^{Arf(s)} Pf(K_s); put s in superposition by controlling Gaussian unitaries on it (physically a dynamical Z₂ gauge field coupled to free fermions). Similarly μ(G,x) is the average of det(xI − A_s) over random edge signings s.

**Kill (new filter F9).** Every term Pf(K_s) or det(xI − A_s) is classically computable exactly. The quantum amplitude is (1/N)Σ σ_s a_s with |a_s| ≤ 1, and classical Monte Carlo over s reaches the same additive window. If each term of a coherent sum is efficiently classically computable, quantum gains at most a quadratic speedup.

## 5. BP-gauged loop-series contraction with complex messages (killed)

**Idea.** Gauge at a complex BP fixed point and estimate Z/Z_BP (the loop series) quantumly.

**Kill (F10).** Two regimes. Weak loops (gauged tensors near the vacuum): a Kotecký–Preiss / Barvinok cluster expansion converges classically under much weaker conditions than the quantum algorithm needs. Strong loops: BP adds nothing beyond idea 1's isometric-gauge requirement. Subsumed.

## 6. Local Schur sampling at the tensor-scaling boundary (killed)

**Idea.** Operator scaling decides the noncommutative-rank null cone in polynomial time; tensor scaling (≥3 parties) has no known polynomial algorithm. For a circuit-prepared |ψ⟩, take k copies, measure each qubit's k-copy total spin, postselect on all spin-0: projects onto the SL-invariant subspace and tests null-cone membership (SLOCC semistability).

**Kill (F11).** Even a perfectly critical state is accepted with probability exponentially small in the number of parties n (GHZ at k = 2: 2^{−n}; larger k does not fix it). "Zero vs exponentially small" is also not robust. Close to entanglement polytopes (Walter–Doran–Gross–Christandl).

## 7. Riemann/lattice theta functions via the metaplectic representation (killed)

**Idea.** θ(z|Ω) as the overlap of a Gaussian-enveloped integer comb with a quadratic-phased comb; Siegel reduction is the classical boundary.

**Kill.** The phase is diagonal (fails F2): the quantity is E_{m∼w}[e^{iφ(m)}], classically Monte-Carlo estimable to the same additive window. Gaussian state preparation is exactly as hard as discrete-Gaussian sampling (Regev's reduction ties both to lattice problems). Modular invariance is already used by the classical reduction.

---

## New filters for Round 3

| # | Filter | Rule |
|---|---|---|
| F8 | Frobenius normalization | Normalization ∏‖T‖_F is classical via overlap sampling (vertex arboricity ≤ 2); an idea needs operator-norm (isometric) structure |
| F9 | Computable terms | A coherent sum over an index set whose terms are each classically computable is at most quadratically faster |
| F10 | Weak-loop regime | Near-vacuum / weak-loop regimes are covered by classical cluster expansion |
| F11 | Invariant projection | Projecting onto an invariant subspace succeeds with probability exponentially small in the number of parties |

**Ranking.** 1st: IHT (a framework that certifies normalization; no proven separation yet). 2nd: anyonic Kasteleyn S_θ (revives only if a signature passes the IHT normalization test).

**Next step for either:** check whether the isometrized monomer–dimer network at negative activity λ < −1/(4(Δ−1)) satisfies |Z|/C ≥ 1/poly on any natural graph family. If not, this lens is exhausted.

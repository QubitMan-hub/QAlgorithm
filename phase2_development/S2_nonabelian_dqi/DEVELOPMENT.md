# S2 — Decoded Quantum Interferometry on S_n: Phase 2 development

Status: **DEQUANTIZED for constant degree ℓ; BROKEN (no decoding primitive exists) for growing ℓ.** Overall verdict: **not viable**.
Code: `s2_lib.py`, `exp1_gram.py`, `exp2_dequantize.py`, `exp3_performance.py`, `exp4_sparse_regime.py`. Raw outputs: `exp*_out.txt`.
All numbers below come from those scripts (brute force over S_n, n ≤ 8).

---

## 1. Problem formulation and state representation

**Input.** n; m constraints g_j(π) = 1[π(i_j)=a_j ∧ π(i'_j)=a'_j] (or single-point 1[π(i)=a]); weights w_j (take w_j = 1 below); degree ℓ.
The objective f(π) = Σ_j g_j(π) counts satisfied constraints (a sparse max-QAP / partial-matching-consistency problem). Family 2: cyclic-difference constraints 1[σ(b)−σ(a) ≡ c mod n], each a sum of n two-point indicators.

**Output.** A sample π from Pr[π] ∝ P(f(π))², where P has degree ℓ; aim: E[f] above what classical algorithms reach.

**Encoding.** |π⟩ = |π(1),…,π(n)⟩ in n⌈log n⌉ qubits (or Lehmer code). Fourier basis |λ, i, j⟩ with λ ⊢ n, 1 ≤ i,j ≤ d_λ (Young–Yamanouchi / GZ basis); Beals' QFT over S_n: poly(n) gates. Σ_λ d_λ² = n!.

## 2. What must be prepared in the Fourier domain; is "decoding" an isometry?

Since g_j are 0/1 and idempotent, any degree-ℓ polynomial in f is a combination of elementary symmetric polynomials: e_k(g)(π) = C(f(π), k), so
  P(f(π)) = Σ_{|J|≤ℓ} α_{|J|} g_J(π),  g_J := Π_{j∈J} g_j.
g_J is the indicator of the set of permutations extending the partial matching M_J = ∪_{j∈J} {(i_j→a_j),(i'_j→a'_j)}: either empty (inconsistent) or a two-sided coset σ S_{n−|M_J|} τ with ‖g_J‖² = (n−|M_J|)!.
Fourier side: F(g_J)(λ) = ρ_λ(σ) (n−k)! Π_λ^{(k)} ρ_λ(τ), with Π^{(k)} the projector onto S_{n−k}-invariants; nonzero only for λ_1 ≥ n−k, k = |M_J| ≤ 2|J|. So the target Fourier vector is Σ_J α_{|J|} F(g_J) ∈ V_{2ℓ} := ⊕_{λ_1 ≥ n−2ℓ} (End V_λ).

The DQI recipe would be: prepare Σ_J α_{|J|}‖g_J‖ |J⟩ ⊗ |ĝ_J⟩ (easy: ĝ_J is a uniform superposition over extensions of a partial matching — no QFT needed at all), then **erase |J⟩**. Erasure J ↦ nothing is a unitary on that subspace iff the {ĝ_J} are orthonormal. In abelian DQI the analogous vectors |B^T y⟩ are distinct computational basis states (orthogonal) for |y| ≤ ℓ below half the distance. Here:

- ⟨g_J, g_J'⟩ = (n − |M_J ∪ M_J'|)! whenever M_J ∪ M_J' is consistent — **never zero for compatible J, J'**. Orthogonality fails structurally (cos(∅, J) = ((n−2|J|)!/n!)^{1/2} > 0 always).
- Numerics (exp1, m=6 random constraints, normalized Gram over nonzero g_J):

| n | kind | ℓ | max cos (uncentered) | max cos (centered g̃) | cond(G) |
|---|------|---|---|---|---|
| 4 | pair | 2 | 0.71 | 0.71 | 14 |
| 5 | pair | 3 | 0.41 | **0.99** | 4.5 / 13 |
| 6 | pair | 3 | 0.50 | **0.997** | 8.5 / 12 |
| 6 | single | 3 | 0.50 | 0.90 | 78 / 9 |

  Many g_J are identically zero (inconsistent constraint pairs: 13/22 at n=4, ℓ=2) — the DQI analog of "y in the kernel". Nonzero uncentered g_J were linearly independent in all tested cases (rank = #nonzero), so a (non-unitary) inverse exists, but centering makes things worse (near-collinear products, cos → 0.99), unlike the abelian case where centering produces orthogonality.

- **Replacement for decoding: LCU / projection.** Project the J register onto the uniform state |u⟩ = N^{-1/2} Σ_J |J⟩. Success probability p_LCU = ‖Σ_J α_J g_J‖² / (N Σ_J α_J² ‖g_J‖²). For the optimal α (exp1, m=2n):

| n | ℓ | p_LCU | classical rejection acceptance E[P²]/max P² |
|---|---|---|---|
| 5 | 1/2/3 | 0.10 / 0.030 / 0.0057 | 0.071 / 0.022 / 0.017 |
| 6 | 1/2/3 | 0.10 / 0.022 / 0.0031 | 0.035 / 0.0060 / 0.0020 |
| 7 | 1/2/3 | 0.082 / 0.0125 / 0.0022 | 0.027 / 0.0026 / 0.0005 |

  p_LCU ≳ 1/N_J ~ m^{-ℓ}: decays exponentially in ℓ, same scaling class as naïve classical rejection sampling (uniform π, accept w.p. P(f)²/max P²). With amplitude amplification the quantum route is at best a quadratic (Grover-type) improvement on rejection sampling — a generic, not DQI-specific, effect.

- **"Decoding" = recovering J from π.** Given π ∼ uniform on coset(J), J ⊆ S(π) := {j : g_j(π)=1}, computable directly. If S(π) = J always, erasure is trivial — and the resulting state is Σ_π α_{f(π)}|π⟩, a trivial function of f. Ambiguity Pr[S(π) ≠ J] (exp4): 0.05–0.16 at m=n, 0.28–0.31 at m=2n, 0.46–0.48 at m=5n (n=7,8). So: **in the regime where decoding is easy it is trivial; where it is nontrivial the vectors are non-orthogonal and no decoder can exist.** There is no analog of a syndrome that hides J behind a hard-but-tractable decoding problem (the role played by Reed–Solomon / LDPC decoding in abelian DQI).

## 3. Structural question: low-irrep subspace, and dequantization

dim V_k = Σ_{λ_1 ≥ n−k} d_λ² (= #perms with longest increasing subsequence ≥ n−k, ≤ C(n,k)² k!):

| n | k=2 | k=4 | k=8 | n! |
|---|---|---|---|---|
| 20 | 5.9e4 | 3.5e8 | 1.8e14 | 2.4e18 |
| 50 | 2.8e6 | 1.1e12 | 8.0e21 | 3.0e64 |
| 100 | 4.7e7 | 3.4e14 | 1.2e27 | 9.3e157 |

So for constant ℓ, F(P∘f) lives in a poly(n)^{2ℓ}-dimensional space and one could prepare Σ_π P(f(π))|π⟩ without any decoding: compute the Fourier vector classically (Kondor-style low-irrep arithmetic, or simply Σ_J α_J F(g_J)), load it (poly-dim state preparation), apply inverse Beals QFT. Classical cost poly(n^{4ℓ}, m^ℓ).

**But the output is classically samplable exactly, so this dequantizes.** P(f)² = Σ_{|K|≤2ℓ} β_K g_K with β_K = Σ_{J∪J'=K} α_{|J|}α_{|J'|}. The weight of a prefix (π(1..t) = a_1..a_t) is
  W(prefix) = Σ_K β_K · ext(M_K ∪ prefix),  ext = (n − #fixed points)! if consistent else 0,
an O(1) closed form per term. Sequential sampling of π(1), π(2), … from exact conditionals costs O(n² · #K) per sample, #K ≤ Σ_{k≤2ℓ} C(m,k) = O(m^{2ℓ}) — polynomial for constant ℓ. (Representation-theoretic version: the k-point marginal of h depends only on its Fourier coefficients with λ_1 ≥ n−k, and conditioning on a prefix restricts to a coset of S_{n−t}, where by the branching rule the band-limit λ_1 ≥ (n−t) − 4ℓ is preserved; so the recursion never leaves a poly-dim space.)

Verification (exp2; random α, 4000 samples, compared with the exact brute-force target over S_n):

| n | m | ℓ | #terms K | TV(sampler, target) | TV of 4000 iid exact draws (noise floor) | E_target f / E_sampler f |
|---|---|---|---|---|---|---|
| 5 | 8 | 2 | 163 | 0.022 | 0.028 | 1.928 / 1.923 |
| 6 | 9 | 2 | 256 | 0.159 | 0.163 | 0.080 / 0.090 |
| 6 | 7 | 3 | 127 | 0.083 | 0.089 | 2.152 / 2.172 |

TV equals the sampling-noise floor in every case, consistent with exact sampling (it is exact by construction). Scaling: n=25, m=30, ℓ=2 (31,931 terms, no brute force possible) runs at 74 s/sample in unoptimized pure Python; the cost is polynomial, O(n²·m^{2ℓ}), and trivially vectorizable.

The abelian DQI analog has the same property at constant ℓ (expand P(f)² into ≤ m^{2ℓ} character products, each with closed-form prefix marginals); DQI's claimed advantage lives at ℓ = Θ(m), where the expansion is exponential and the decoder is what makes the quantum side efficient. **For S_n there is no decoder at ℓ = Θ(n)** (Section 2), and V_{2ℓ} is then essentially all of C[S_n] (dim V_8 = n! already at n = 8), so the low-dimensionality argument disappears exactly where it would be needed.

## 4. Measurement, resources, performance

Measurement: computational basis on the π register after inverse QFT (or directly, since the |ĝ_J⟩ are prepared in the π basis). Qubits: n⌈log₂ n⌉ for π + O(ℓ log m) for J + ancillas; gates: poly(n) QFT (Beals) + O(ℓ·n log n) for coset preparation; overall success p_LCU per shot (above), ~ m^{-ℓ}.

**Performance (exp3)** — best possible degree-ℓ P (optimized exactly over the value histogram of f, i.e. an upper bound for any DQI-like scheme of degree ℓ), vs. uniform, vs. 2-swap steepest-ascent local search (single run from random start, 200 starts averaged), and the abelian semicircle formula with ρ = Pr_unif[g_j=1]:

| family | n | m | max f | E_unif | ℓ=1 | ℓ=2 | ℓ=3 | ℓ=4 | semicircle ℓ=1..4 | local search avg (frac at best) |
|---|---|---|---|---|---|---|---|---|---|---|
| pair | 7 | 21 | 4 | 0.50 | 1.82 | 2.95 | 3.67 | 4.00 | 2.82 4.28 5.60 6.82 | 2.96 (0.27) |
| cyclic | 7 | 14 | 8 | 2.33 | 4.20 | 5.76 | 6.85 | 7.50 | 5.69 7.32 8.62 9.71 | 7.12 (0.39) |
| pair | 8 | 24 | 4 | 0.43 | 1.64 | 2.59 | 3.49 | 4.00 | 2.66 4.11 5.42 6.65 | 2.92 (0.26) |
| cyclic | 8 | 16 | 7 | 2.29 | 4.12 | 5.40 | 6.15 | 6.61 | 5.71 7.42 8.80 9.99 | 6.79 (0.80) |

Observations: (i) the semicircle law does **not** hold (it exceeds max f even at ℓ=2–3; at ℓ=1 it overshoots the true optimum by ~1 because constraints are correlated, e.g. mutually exclusive pairs, so Var f ≠ mρ(1−ρ)); (ii) ℓ ≤ 2 is beaten by one run of trivial local search; (iii) ℓ = 3–4 reaching the max is a tiny-n artifact (f takes ≤ 9 distinct values, so a degree-4 polynomial can concentrate on the top value) — and at these ℓ the exact classical sampler of Section 3 produces the same distribution anyway.

## 5. Originality and verdict

Known primitives: DQI (Jordan et al. 2024), Beals' S_n QFT, Young-subgroup coset Fourier structure / band-limited permutation inference (Kondor; Huang–Guestrin–Guibas), LCU. Genuinely new here is only the negative analysis: (a) the coset-product vectors g_J are structurally non-orthogonal (⟨g_J,g_J'⟩ = (n−|M_J∪M_J'|)! for all compatible pairs), so the DQI "erase J by decoding" step has no unitary analog; (b) when J is recoverable from π, the produced state is trivial; (c) for constant ℓ the target distribution has an exact poly-time classical sequential sampler via closed-form coset-extension counts.

**Verdict: DEQUANTIZED (constant ℓ) / BROKEN (ℓ growing: no decoder, LCU success ~m^{-ℓ}, at best Grover-quadratic over rejection sampling).** Not recommended for Phase 3. A non-abelian DQI would need a family of constraints whose Fourier-side "syndromes" are orthogonal (e.g. distinct GZ basis vectors) with a nontrivial efficient decoder — the coset-indicator constraints of permutation CSPs do not provide this.

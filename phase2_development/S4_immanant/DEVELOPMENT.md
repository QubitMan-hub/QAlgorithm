# S4 — Quantum additive-error estimator for normalized immanants

All numerics in this folder were run offline (numpy/scipy). Scripts and raw outputs:

| script | output | purpose |
|---|---|---|
| `snlib.py` | – | partitions, Murnaghan–Nakayama characters, d_λ, D_λ(n)=dim GL_n-irrep, brute-force immanants, Ryser permanent |
| `t1_identity.py` | `t1_output.txt` | identity + normalization (n=3,4,5, all λ); Haar second moments (n=3..6) |
| `t2_dilation.py` | `t2_output.txt` | block-encoding via n Halmos dilations, Hadamard-test amplitude, character-state orthonormality |
| `t3_dequant.py` | `t3_output.txt`, `t3_output_n11.txt` | LP-optimal classical overhead F_λ over all "mixed Young-character" expansions, n ≤ 10(11) |
| `t3b_estimator.py` | `t3b_output.txt` | runs the classical estimator vs exact immanants; F for shape families |
| (inline) | `t3c_families.txt` | F_JT for squares, staircases, two-/four-row, hooks up to n=320 |
| `t5_misc.py` | `t5_output.txt` | Kostant torus formula, Plancherel probabilities, permanent-on-top search, |Imm/d| for e^{itH} |

---

## 1. Identity and normalization (verified)

Let x=(1,…,n) (distinct letters), V_σ permute tensor factors of (C^n)^{⊗n}, P_λ=(d_λ/n!)Σ_σ χ_λ(σ)V_σ.

* The vectors V_σ|x⟩ are n! **distinct orthonormal** basis states, so
  ‖P_λ|x⟩‖² = ⟨x|P_λ|x⟩ = (d_λ/n!)χ_λ(e) = **d_λ²/n!** (the Plancherel probability). Confirmed to machine precision for every λ ⊢ 3,4,5.
* Hence |ê_λ⟩ = (1/√n!) Σ_σ χ_λ(σ)|σ·x⟩ (real, unit norm since Σχ²=n!).
* Since A^{⊗n} commutes with V_σ and P_λ²=P_λ:
  ⟨x|P_λ A^{⊗n} P_λ|x⟩ = (d_λ/n!)Σ_σ χ_λ(σ)Π_iA_{i,σ(i)} = (d_λ/n!)Imm_λ(A) (χ real class function, χ(σ)=χ(σ⁻¹)).
  Dividing by d_λ²/n!: **⟨ê_λ|A^{⊗n}|ê_λ⟩ = Imm_λ(A)/d_λ.** Verified (error ≤ 3e-17) for random complex contractions, n=3,4,5, all λ. This is Kostant's zero-weight formula (see §3e); not new.
* Corollary: |Imm_λ(A)| ≤ d_λ‖A‖^n (Schur-type bound).

**What the quantum algorithm outputs.** Hadamard test ⇒ Re/Im of Imm_λ(A)/d_λ to ±ε with O(1/ε²) repetitions, i.e. **Imm_λ(A) to ±ε·d_λ**.

**Is this vacuous on typical instances?** ê_λ lies in the λ-isotypic block V_λ⊗W_λ and (because span{V_σ|x⟩} ≅ regular rep with |x⟩↔e) it is *maximally entangled* across the d_λ-dimensional zero-weight subspace of W_λ. Schur orthogonality then gives the exact Haar moment

  **E_U |Imm_λ(U)/d_λ|² = 1/(d_λ D_λ)**, D_λ = dim of the U(n) irrep λ = s_λ(1^n).

Checked by Monte Carlo n=3..6, all λ (ratios 0.97–1.08). Sanity: λ=(1^n) gives |det|²=1; λ=(n) gives 1/C(2n−1,n) = known E|per U|². Since d_λD_λ is exponential for every λ ≠ (1^n) with ≥2 boxes outside column 1 (e.g. (n): ~4^n; Plancherel-typical shapes: e^{Θ(n log n)}), **for Haar-random U the additive estimate is uninformative** (output 0 is ε-correct w.h.p.), exactly as for Gurvits/permanents. Non-trivial instances need structure: near-identity / near-diagonal A, short-time U=e^{itH}, PSD Gram matrices with large overlaps (photonics). See §5 for e^{itH} values.

## 2. Circuit

**Registers.** n position registers of ⌈log₂n⌉ qubits (+1 dilation flag each), one Hadamard-test control, plus a permutation register of ⌈log₂ n!⌉ ≈ n log₂ n qubits for state prep. Total ≈ 2n⌈log₂n⌉ + n + 1 + O(work).

**Preparing |ê_λ⟩ — postselection is NOT viable.** Weak Schur sampling / projecting |x⟩ with P_λ succeeds w.p. d_λ²/n!. For λ=(n),(1^n) this is 1/n!; and **max_λ d_λ²/n! decays like e^{−Θ(√n)}** (Vershik–Kerov). Computed: 0.30 (n=5), 0.16 (10), 2.6e-2 (20), 1.3e-2 (30), 4.3e-3 (40), 6.5e-4 (n=60, at a near-staircase shape). So the decay is superpolynomial but mild for the most likely shapes and catastrophic (≤1/n!·poly) for near-row/column shapes. Even with amplitude amplification, postselection is not a polynomial-time route in general.

**Deterministic route (poly-size).** |ê_λ⟩ = Σ_σ (χ_λ(σ)/√n!)|σ·x⟩. Define the character state |χ_λ⟩ = n!^{-1/2}Σ_σ χ_λ(σ)|σ⟩ on a permutation register (orthonormal over λ, checked). Under the S_n Fourier transform with Young–Yamanouchi (adapted, real orthogonal) bases, F|χ_λ⟩ = d_λ^{-1/2} Σ_{T∈SYT(λ)} |λ,T,T⟩ (column orthogonality). So:
1. Prepare d_λ^{-1/2}Σ_T|T⟩ — uniform superposition over standard Young tableaux by sequential corner removal with amplitudes √(d_{λ−□}/d_λ) (hook-length formula; classical arithmetic on O(n log n)-bit numbers, n controlled rotations); CNOT-copy T. Cost poly(n).
2. Apply inverse QFT over S_n (Beals 1997; poly(n) gates, O(n⁴)-ish naive) → |χ_λ⟩ on the permutation register (Lehmer-code encoding).
3. Controlled on σ, write |σ·x⟩ into the n position registers (O(n² log n) controlled swaps / table lookups).
4. Uncompute σ from the string σ·x (letters distinct ⇒ σ is a reversible function of the string, e.g. reversible sorting network O(n log² n) comparators × O(log n)).
Result: |ê_λ⟩ exactly (up to QFT gate-synthesis error), poly(n) gates, **no postselection**. (Alternative via inverse Schur transform needs the zero-weight GT↔Yamanouchi change of basis, which I did not make explicit — the Fourier route avoids it.)

**Block-encoding A^{⊗n}.** For ‖A‖≤1 take the Halmos dilation U_A=[[A,√(I−AA†)],[√(I−A†A),−A†]] on C^{2n} (one flag qubit). Then ⟨ê,0^n|U_A^{⊗n}|ê,0^n⟩ = ⟨ê|A^{⊗n}|ê⟩ exactly, **subnormalization 1, no postselection on flags needed inside a Hadamard test** (the test measures the full-register overlap). Verified numerically (n=3). Cost: n controlled copies of a (log n +1)-qubit unitary; with A given as a circuit/oracle this is n uses of controlled-U_A.

Total: poly(n)·(cost of U_A) per shot, O(ε⁻² log δ⁻¹) shots.

## 3. Dequantization attempts (main section)

### 3a. Gurvits generalization via mixed Young characters — WORKS for many λ
Let ψ_{α|β} = Ind_{S_α×S_β}^{S_n}(triv⊗sgn). Counting fixed cosets gives

  Σ_σ ψ_{α|β}(σ)Π_iA_{iσ(i)} = Σ_{ordered set partitions B} Π_k per(A[B_k]) · Π_l det(A[B'_l]).

Principal submatrices of a contraction are contractions, so |det| ≤ 1 (exact, poly time) and per has Gurvits' unbiased estimator Π_i(A_By)_i Π y_i with |·| ≤ 1. Any expansion χ_λ = Σ_j c_j ψ_j gives an unbiased classical estimator of Imm_λ(A)/d_λ with every sample bounded by

  **F_λ = Σ_j |c_j| ψ_j(e) / d_λ**  ⇒ O(F_λ² ε⁻² log δ⁻¹) samples, O(n²) work each.

Choices: Jacobi–Trudi (h, products of permanents), dual Jacobi–Trudi (e, products of determinants), or the **LP optimum over all mixed types** (computed exactly, n ≤ 10). Validated against exact immanants (n=7, five λ, 2·10⁵ samples, estimates within error bars; `t3b_output.txt`).

Results (F = overhead factor; quantum has F=1):
* λ=(n), (1^n): F=1 (Gurvits / exact det).
* **two-row λ=(n−k,k): F=(n+1)/(n−2k+1) ≤ n+1** (also two-column by duality) — e.g. (160,160): F=321.
* **hooks**: F = O(√n) (choose the h- or e-alternating expansion; n=320 worst 21.4).
* **any λ with ≤ ℓ rows (or ≤ ℓ columns), ℓ constant: F ≤ ℓ!·n^{O(ℓ²)}** (term-wise bound ℓ_i!/(μ_i!·Δ(ℓ))); e.g. four equal rows n=320: 5.6·10¹¹ ~ n^{5.8}.
* **Balanced shapes are NOT covered:** squares m×m: F_JT = 5, 145, 2.5e4, 2.5e7, 1.4e11, 5.0e15, 1.0e21 for n=4,9,…,64 (ln F/n rising 0.40→0.76); staircases ln F/n 0.33→0.53. The LP improves JT only slightly (e.g. (3,3,2): 35.3 vs 37; (3,3,3): 145 = JT). LP worst-case over all λ ⊢ n: see table below.

LP-optimal worst case over all λ ⊢ n (`t3_output.txt`, `t3_output_n11.txt`):

| n | #mixed types | worst λ | F_LP | max_λ min(F_JT(h),F_JT(e)) |
|---|---|---|---|---|
| 4 | 10 | (2,2) | 5 | 5 |
| 5 | 16 | (3,2) | 3 | 6 |
| 6 | 29 | (3,3)/(2,2,2) | 7 | 7.25 |
| 7 | 45 | (3,3,1)/(3,2,2) | 14.3 | 26.3 |
| 8 | 75 | (3,3,2) | 35.3 | 37 |
| 9 | 115 | (3,3,3) | 145 | 152 |
| 10 | 181 | (4,3,3) | 63 | 139 |
| 11 | 271 | (4,3,3,1) | 92 | 1099 |

The LP helps most on hook-like/mixed shapes (e.g. (4,1,1,1): 3.2 vs 26.3; (3,2,1): 5.06 vs 7.25), and not at all on squares/near-squares. Worst cases are always near-square shapes. (An n=12 run was too slow and was stopped; n=11 may be appended to `t3_output_n11.txt`.)

So the classical method is **efficient iff λ is within poly-distance of a few-row or few-column shape**; it is exponential for shapes in the Plancherel bulk (√n×√n-like), which are exactly the shapes where exact immanant computation is #P-hard and where Gurvits-style tricks run out.

### 3b. Character-weighted importance sampling over σ
Imm/d = (n!/d)E_σ[χ(σ)ΠA_{iσ(i)}]. For a worst-case contraction (e.g. a permutation matrix) a single term can have |ΠA|=1, so the sample bound is n!·max|χ|/d. Sampling σ ∝ |χ(σ)| gives a bound of Σ_σ|χ(σ)|/d, which is exponential for generic λ. This approach is hopeless.

### 3c. Unnormalized quantity is trivial
⟨x|P_λA^{⊗n}P_λ|x⟩ = (d_λ/n!)Imm_λ(A) has modulus ≤ d_λ²/n! ≤ e^{−Θ(√n)}; outputting 0 is an ε-additive estimate. Only the normalized Imm/d_λ is a meaningful target, and that is what the deterministic state prep (§2) gives at no postselection cost.

### 3d. Kostant torus formula (classical MC, works but weak)
Imm_λ(A) = E_θ[e^{−iΣθ_j} s_λ(eig(A·diag e^{iθ}))] (projector onto weight (1,…,1) by torus averaging). Verified exactly (n=3,4, all λ). Each sample is poly-time (Newton + Jacobi–Trudi) and bounded by D_λ, so the overhead is **D_λ/d_λ** — exponential except near (1^n); strictly worse than 3a in all cases checked.

### 3e. Product-state (quasi)decompositions / Havlíček–Strelchuk
3a is a special case of writing a twirl-equivalent of |ê⟩⟨ê| as Σc_k|a_k⟩⟨b_k| with product a_k,b_k (cost (Σ|c_k|)²). I only optimized over the mixed-Young family (an LP); a general product-nuclear-norm optimization over all product decompositions was not attempted (non-convex in the vectors; for n ≤ 4 the n^n-dimensional space is small but I did not have a convincing parametrization). Havlíček–Strelchuk-type simulation targets Schur-transform circuits whose middle layer is *permutational*; here the non-trivial layer is a generic product unitary A^{⊗n}, and their techniques do not directly apply (I see no reduction).

**Status:** dequantized (poly overhead) for bounded-row/column, two-row, hook shapes; **not dequantized** for Plancherel-bulk shapes, where my best classical sample bound is e^{Θ(n)}.

## 4. Hardness evidence — none established
* Exact Imm_λ is #P-hard for many families (Hartmann; Bürgisser; I recall a full dichotomy by Curticapean, STOC'21 — not re-checked offline). Additive ±ε·d_λ is a much weaker task; for (n) it is classically easy despite exact #P-hardness, so exact hardness is no evidence.
* Typical-case values are e^{−Θ(n log n)} (§1), so hardness must come from structured A with |Imm/d| ≥ 1/poly.
* Physical reading: A^{⊗n}=U^{⊗n} with U=e^{iH} is non-interacting evolution of n distinguishable particles; ê_λ is an entangled n-particle state ≅ n bosons with internal ("colour") state of Schur–Weyl type λ (the partial-distinguishability setting). The estimator is an amplitude ⟨ψ|U^{⊗n}|ψ⟩ for a fixed ψ. KLM-style encodings of BQP circuits into linear optics need postselection and yield exponentially small amplitudes, so they do not give ±1/poly hardness. **I cannot sketch a BQP-hardness reduction.** I would not claim BQP-completeness.

## 5. Applications sanity
* Partial distinguishability: in the literature (Shchesnovich; Tichy; Khalique–de Guise–Sanders; from memory, exact formulas not re-derived here), output probabilities of partially distinguishable photons decompose into λ-sectors involving immanants of matrices built from U and the internal-state Gram matrix. The estimator gives one λ-component to ±ε, which a photonic experiment cannot isolate directly. The error is still additive, and the relevant matrices typically have exponentially small immanants (§1).
* Lieb / permanent-on-top (Imm_λ(A)/d_λ ≤ per(A), A ⪰ 0): known false in general (Shchesnovich 2016 counterexample, from memory). Additive ±ε quantum estimates can't certify violations whose gaps are below ε; for PSD A small gaps are typical. Random+Nelder–Mead search results: see `t5_output.txt` / below.

Numerics (`t5_output.txt`):
* Permanent-on-top search, n=5, Gram matrices of rank 2, 3, 5, all λ≠(n), 30 random starts + Nelder–Mead: the largest Imm_λ/d − per found was **negative** (−0.33 at full rank, λ=(4,1)). No violation found; a crude search should not be expected to reproduce a known counterexample. Inconclusive. Not a selling point for a ±ε estimator in any case.
* **Non-trivial regime exists:** U=e^{itH}, H Hermitian with ‖H‖=1, n=7: |Imm_λ/d| = 0.80–0.91 at t=0.3 and 0.14–0.32 at t=1 for λ=(7),(4,3),(3,3,1),(3,2,1,1), dropping to 10⁻²–10⁻³ by t=3. So short-time single-particle evolutions give Θ(1) values for which ±ε is meaningful. Whether the bulk-λ case is classically hard *in that regime* is open; small t also invites a classical cluster/Taylor expansion in t (not tried).

## 6. Verdict

**UNCLEAR, leaning "known identity + Hadamard test" with a narrow residual window.**
* Identity: known (Kostant 1995 zero-weight formula; normalization d_λ²/n! = Plancherel). Not original.
* Quantum algorithm: correct, poly-time, **deterministic state preparation via Fourier/character state (no postselection)** — this small construction is the only piece I'd call possibly new; error ±ε on Imm/d_λ (= ±εd_λ on Imm).
* Classical: **DEQUANTIZED for λ with O(1) rows or O(1) columns, two-row, hooks** (new-looking Gurvits generalization via mixed Young characters, overhead ≤ n^{O(ℓ²)}). For Plancherel-bulk shapes the best classical overhead found is exponential (ln F/n ≈ 0.75 at n=64 for squares).
* But: for Haar/typical A the target is exponentially small, no hardness reduction exists, and no application needs a single bulk-λ immanant to ±1/poly. Residual "advantage" = structured contractions × bulk λ, with no evidence of hardness. Recommend: do not pursue as a headline algorithm; the dequantization (mixed-Young-character Gurvits estimator) is the more solid, reportable outcome.

# Phase 1 raw output: Unconventional Thinker (closed-book subagent)

The subagent's output is preserved as written, with no edits after it returned.

---

# Unconventional Thinker: Phase 1 ideas (closed-book, no tools used)

## A principle found while testing ideas against each other
**The "basis-sandwich" rule.** When the input is a *classical reversible circuit* C, any quantity built only from computational-basis states or Pauli monomials conjugated by C is a monomial (a permutation times a phase). Its trace is then an average over x of something classically computable, so classical Monte Carlo estimates it to additive error. This covers fixed-point counts, Pauli out-of-time-order correlators, differential probabilities and twirled mixtures. Quantum advantage can only appear when C sits between **non-commuting basis changes**: Hadamard/QFT (Fourier), Schur transforms, or QFT over S_n. Most rejected ideas failed this test; every survivor uses such a sandwich.

---

## Idea 1: Epistasis-Order Spectroscopy (EOS)
- **Problem.** For a fitness or score model F: Σ^L → ℝ (e.g. a protein-fitness ML predictor or a biophysical model compiled to a circuit), estimate the *interaction-order spectrum* V_k, the fraction of variance explained by k-th order site interactions, for **all** k up to L; also sample the dominant high-order interacting site sets.
- **Best classical.** Full Walsh/Hamming-scheme transform O(L·q^L), practical only for L ≲ 20; regression covers k ≤ 3; sampling estimator V_k = E_{x,z}[F(x)F(x+z)·K_k(|z|)] with Krawtchouk weights.
- **Bottleneck.** Krawtchouk weights reach about √binom(L,k)·(q−1)^{k/2}, so the estimator's variance is exponential for mid and high k; higher orders are effectively out of reach.
- **Quantum mechanism.** (1) Amplitude-encode |F⟩ = Σ_x F̃(x)|x⟩ (centred, normalised) via controlled rotation plus amplitude amplification, costing ~‖F‖_∞/‖F‖₂; for ±1 Boolean F, a single phase query. (2) Apply H^{⊗L} (or QFT over Z_q^L). (3) Measure the frequency vector S and record its weight |S| (number of non-identity sites). (4) The histogram of |S| *is* V_k; O(1/ε²) shots give every V_k to additive error ε. (5) The measured S also reveals which sites interact (contact-map-like inference).
- **Why quantum might help.** Sample cost is independent of L and k, while classical estimators blow up exponentially. In the query model this plausibly gives an exponential separation (Forrelation-like), but it is a conjecture needing a lower-bound proof. Caveats: white-box structure in F may allow classical shortcuts; state-preparation cost depends on how peaked F is.
- **Applications.** Protein engineering (landscape ruggedness and navigability), drug-resistance evolution, interaction order in tabular ML (beyond SHAP pairwise interactions), failure-interaction order in network reliability and schedule robustness (f = feasible or not over 2^m failure patterns).
- **Originality and closest work.** The mechanism is Fourier sampling (Bernstein–Vazirani; Bshouty–Jackson; Montanaro–Osborne "Quantum Boolean functions"; quantum low-degree and junta testing). New-looking part: level-weight spectroscopy framed as an epistasis/interaction-order spectrum, plus a claimed classical hardness for mid-level weights.
- **Originality risk.** High for the mechanism; medium for the problem framing and separation claim.

## Idea 2: Symmetry-Sector Spectroscopy (S³) for auditing equivariance
- **Problem.** A classifier f takes n "slots" (graph vertices, tokens, particles) acted on by S_n or a group G. Compute p_λ(f) = ⟨f|Π_λ|f⟩, the weight of f's phase state in each isotypic component: *how* f breaks permutation symmetry, not just whether.
- **Best classical.** Monte Carlo p_λ = d_λ·E_{g,x}[χ_λ(g)·(−1)^{f(x)⊕f(g⁻¹x)}].
- **Bottleneck.** Estimator variance ~d_λ², exponential for "deep" λ; each sample needs χ_λ(g) (Murnaghan–Nakayama, #P-hard in general). Trivial and low-dimensional irreps (d_λ ≤ n^k) are classically fine.
- **Quantum mechanism.** (1) Phase state |f⟩ with one query. (2) Ancilla in uniform superposition over G (Lehmer code). (3) Controlled permutation of slot registers (controlled-SWAP network). (4) QFT over S_n on the ancilla (Beals) and measure λ: generalised phase estimation. For token slots (qudits), weak Schur sampling (Bacon–Chuang–Harrow) is simpler.
- **Why quantum might help.** Samples λ directly; O(1/ε²) shots resolve high-irrep structure. Honest caveat: total mass outside the low irreps is classically computable as a complement, so the quantum edge is only in the *fine structure* of the high-irrep part, whose practical use is uncertain.
- **Applications.** Equivariance audits for graph neural networks, transformers and point-cloud networks; word-order sensitivity profiles of NLP classifiers (S_n on token positions); checking that a circuit computes a graph invariant; exchange symmetry of learned wavefunctions.
- **Originality and closest work.** LaBorde & Wilde, "testing symmetry on quantum computers" (acceptance on the trivial isotypic component); Harrow's generalised phase estimation; spectrum estimation (Childs–Harrow–Wocjan, O'Donnell–Wright); classical Fourier analysis on S_n (Ellis–Friedgut–Pilpel).
- **Originality risk.** Medium.

## Idea 3: Quantum Diaconis Test, an irrep-resolved mixing profile of implemented shuffles
- **Problem.** A real implementation (code plus RNG) outputs π_s ∈ S_m: mixnets for voting or anonymity, the shuffle model of differential privacy, online card shuffles, random-permutation routing networks, small-domain format-preserving encryption. Estimate Fourier blocks P̂(λ) = E_s ρ_λ(π_s), e.g. normalised purity ‖P̂(λ)‖²_F/d_λ: the mixing rate per irrep.
- **Best classical.** Analytic Diaconis–Shahshahani bounds only for idealised shuffles; real implementations get low-order statistical tests (position marginals ≈ irrep (m−1,1); pairs ≈ (m−2,2)); uniformity testing over m! needs ~√(m!) samples.
- **Bottleneck.** High-order correlations are invisible to these tests; character-weighted estimators need intractable characters.
- **Quantum mechanism.** (1) Seed register s in superposition; compute π_s reversibly. (2) Controlled permutation on m probe qudits in a Schur-basis state |λ,q,p⟩ (via inverse Schur transform). (3) Schur transform, then measure return probability to p, or swap-test two copies on the S_m factor. (4) Result: E_{s,s'}|⟨ρ_λ(π_s⁻¹π_{s'})⟩_p|², without computing characters.
- **Why quantum might help.** Coherent representation action gives normalised irrep matrix elements of exponentially large dimension. It **cannot** certify total-variation closeness to uniform (known lower bounds); it gives a spectral profile instead. Serious dequantisation risk: additive-error estimates of normalised S_n characters (Jordan 2008) may be classically simulable.
- **Originality and closest work.** Diaconis's upper bound lemma; Jordan's quantum algorithm for S_n characters; Bravyi–Harrow–Hassidim quantum distribution testing; generalised phase estimation.
- **Originality risk.** Medium for novelty; high that the advantage disappears.

## Idea 4: Quantum Linear-Hull Sampler for public permutations
- **Problem.** For a public permutation P (Keccak-f, Ascon, Xoodoo, or a reduced-round cipher with fixed key), find mask pairs (v,u) with large correlation c(u,v) = E_x(−1)^{v·x⊕u·P(x)}, including the *entire* linear hull with interference between trails; for keyed families, estimate expected linear potential (ELP) over keys.
- **Best classical.** Matsui branch-and-bound or MILP/SAT trail search (dominant trails, assumed independent); hull-exact alternative: Kushilevitz–Mansour / Goldreich–Levin on (−1)^{v·P⁻¹(y)}, needing ~n/θ⁴ to n/θ⁶ queries.
- **Bottleneck.** Summing the hull over exponentially many signed trails; the KM route is polynomial with a high exponent.
- **Quantum mechanism.** H^{⊗n} · U_P (in place, using P and P⁻¹) · H^{⊗n} on |v⟩ gives Σ_u c(u,v)|u⟩ exactly, the hull summed coherently. Measuring returns u with probability c² (or ELP(u,v) if the key is randomised); amplitude estimation gives |c| in O(1/|c|) queries.
- **Why quantum might help.** Heavy-mask finding in O(1/θ²) queries vs ~θ⁻⁴ to θ⁻⁶ classically: polynomial but large in practice (θ = 2⁻²⁰: ~2⁴⁰ vs 2⁸⁰ or more). For full-round targets θ ≈ 2^{−n/2}, so both sides are exponential.
- **Applications.** Validating permutation/cipher designs; diagnosing hull clustering; empirical ELP bounds.
- **Originality and closest work.** Quantum Goldreich–Levin (Adcock–Cleve); Kaplan–Leurent–Leverrier–Naya-Plasencia quantum differential/linear cryptanalysis; Bernstein–Vazirani-based linear-structure searches (Li–Yang, Xie–Yang).
- **Originality risk.** High.

## Idea 5: Koopman spectroscopy of bit-reversible integrators
- **Problem.** For exactly reversible integer integrators (Levesque–Verlet leapfrog, lattice-gas automata), measure the regular vs chaotic fraction of phase space, find KAM islands and resonances, and sample from Koopman eigenfunctions.
- **Best classical.** Autocorrelation Monte Carlo; DMD/EDMD (exponential in dimension); per-point Lyapunov maps.
- **Quantum mechanism.** The integrator is a permutation of lattice points, so U_π *is* the Koopman operator exactly (no non-unitary discretisation error). (1) Prepare observable state |g⟩. (2) Phase estimation with T steps samples θ from the spectral measure μ_g. (3) Measure position on the post-measurement state to sample x ∝ |P_θ g(x)|², mapping tori and resonance zones.
- **Why quantum might help, honestly.** μ_g is classically available from autocorrelations at the same cost T; eigenfunction values are classically computable pointwise from ergodic averages. The only quantum edge is coherent sampling from spectrally projected densities, where classical rejection sampling can be exponentially costly. Heuristic or polynomial at best.
- **Applications.** Accelerator dynamic aperture, stellarator field-line maps, celestial mechanics.
- **Closest work.** Joseph 2020; Giannakis et al. 2022; Lin et al. (Koopman–von Neumann); Engel–Smith–Parker.
- **Originality risk.** Medium-high.

## Idea 6: Quantum leakage auditor (quantitative information flow)
- **Problem.** For a program P(secret, public) → observable output, compute Shannon, Rényi-2 and min-entropy leakage; for deterministic P with uniform secret, min-entropy leakage = log|image|.
- **Best classical.** Projected model counting (ApproxMC: hashing plus NP oracle); entropy estimation from samples (~N/log N, Valiant–Valiant).
- **Quantum mechanism.** Coherent sampler Σ_h|h⟩|P(h)⟩ plus quantum entropy/Rényi estimators (Li–Wu, Gilyén–Li, Subramanian–Hsieh); Rényi-2 via swap test on purified outputs.
- **Why quantum might help.** Polynomial only (e.g. ~√N vs N/log N for Shannon). The algorithms are known; only the application is new.
- **Applications.** Side-channel audits of crypto implementations; leakage from ML inference APIs.
- **Originality risk.** High (the algorithm already exists).

## Idea 7: Retrodictive reactive-path sampling ("two-boundary" amplitude amplification)
- **Problem.** For reversible or stochastic dynamics with initial set A and rare final set B, sample intermediate states x_t from the conditioned bridge ensemble (transition path theory for rare events).
- **Best classical.** Transition path sampling (shooting moves, MCMC over paths), forward-flux sampling, rejection sampling at cost 1/p.
- **Quantum mechanism.** (1) Superposition over A ⊗ noise seeds. (2) Apply U^T and amplitude-amplify onto B (cost 1/√p). (3) Uncompute *back* to time t with U^{−(T−t)}. (4) Measure; Born weights equal the exact conditional path measure.
- **Why quantum might help.** Quadratic speedup over rejection sampling, no MCMC mixing-time issues; gain over good classical path samplers unclear.
- **Applications.** Chemical reaction mechanisms; cascading failures in power grids.
- **Closest work.** Quantum rejection sampling (Ozols–Roetteler–Roland); Montanaro's quantum Monte Carlo.
- **Originality risk.** High.

---

## Ideas rejected during self-critique
- **Cycle-structure / maximal-period certification of nonlinear feedback shift registers by phase estimation.** Shor-style period finding needs fast powering π^t, which generic reversible circuits lack; eigenvalue-1 weight is #cycles/2^n, too small to detect; parity and cycle-type properties of a permutation have strong query lower bounds.
- **Detecting races by putting the schedule in superposition.** The program register's purity equals the collision probability over schedules, which classical sampling of schedule pairs estimates equally well.
- **Twirl or decoherence-based orbit/isomorphism tests.** Twirled states are classical mixtures, so the swap test reduces to a birthday collision; a coherent orbit state needs index erasure, already known to be hard.
- **Out-of-time-order correlators of permutation circuits with Pauli observables.** Monomials, so classical Monte Carlo handles them (basis-sandwich rule).
- **Signed-sum interference (Euler characteristics, independence polynomial at −1).** The sign problem does not go away; the required amplitude is no larger than the classical signal.
- **Garden-of-Eden (non-injectivity) search in 2D cellular automata.** Plain Ambainis element distinctness; only the application is new.

## Top 2 ranking
1. **Epistasis-Order Spectroscopy (Idea 1).** Cleanest separation story: the classical Krawtchouk estimator's variance grows exponentially in k, while the quantum version costs O(1/ε²) shots with one query per shot and a shallow circuit. Strong, concrete applications across biology, ML interpretability and reliability engineering. Risk: level-weight estimation by Fourier sampling is folklore in quantum property testing; the contribution would be the interaction-order framing plus a proven classical lower bound for mid-level weights. **Phase 2 checks:** quantum estimation of Fourier level weights; classical query lower bounds for level-k weight; any quantum work on epistasis.
2. **Symmetry-Sector Spectroscopy (Idea 2), with Idea 3 as a sibling.** More algorithmically unusual: generalised phase estimation over S_n on phase states of *classical* classifiers. All parts known to be efficient (Beals QFT, controlled permutations, Schur transform); equivariance auditing is a timely ML need; the classical baseline fails through a d_λ² variance blowup. Weakness: the advantage only shows in high-irrep structure of unproven practical meaning, while the coarse invariance score is classically easy. **Phase 2 checks:** LaBorde–Wilde symmetry testing and extensions; any "irrep-resolved"/"isotypic" spectroscopy of Boolean functions; dequantisation of S_n character estimation (which also decides Idea 3).

**Overall skepticism.** None of these is an obviously new *primitive*. Their novelty lies in which basis-sandwich is applied to which practically meaningful classical object, together with a classical-hardness argument. Expect at most one or two to survive Phase 2 as genuinely original.

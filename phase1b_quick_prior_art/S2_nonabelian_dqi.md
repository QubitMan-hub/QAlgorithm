# Quick prior-art check: S2, non-abelian DQI over S_n

The subagent returned this report after about 18 searches and fetches. It also scanned all 45 arXiv abstracts that mention "decoded quantum interferometry" (export API). Citations are as reported; the orchestrator re-verifies them in Phase 3.

## Verdict: SURVIVES QUICK CHECK (framing weakened)

No DQI construction was found over S_n, over any group with high-dimensional irreps, or for permutation problems (QAP, ordering CSPs). "First non-abelian DQI" is already claimed by Hamiltonian DQI, over the Pauli group, which is only mildly non-abelian.

The remaining delta is DQI-style interference over Young-subgroup coset indicators via the S_n QFT, plus coherent decoding of partial matchings from their low-irrep footprint (λ₁ ≥ n−2ℓ).

The field is moving toward this space:
- association-scheme DQI (Krajenbrink et al. 2026);
- S_n-QFT approaches to scheduling (Dixit 2026).

## Closest papers

| Authors, year | Title | Link | Closeness |
|---|---|---|---|
| Jordan, Shutty, Wootters, Zalcman, Schmidhuber, King, Isakov, Babbush et al., 2024 | Optimization by Decoded Quantum Interferometry | https://arxiv.org/abs/2408.08292 | Base method |
| Schmidhuber, Lu, Shutty, Jordan, Poremba, Quek, 2025 | Hamiltonian Decoded Quantum Interferometry | https://arxiv.org/abs/2510.07913 | High on the "non-abelian" framing (Pauli group) |
| Bu et al., 2026 | Hamiltonian DQI for General Pauli Hamiltonians | https://arxiv.org/abs/2601.18773 | Low to medium |
| Krajenbrink, Krawchuk, Rosmanis, Rosenkranz, 2026 | DQI Beyond Hamming: Rank-Metric and Translation Association Schemes | https://arxiv.org/abs/2606.04843 | Medium. Natural template; stops at translation schemes |
| Cohen Hillel, 2025 | Optimization of Quadratic Constraints by DQI | https://arxiv.org/abs/2510.08061 | Low |
| Mazumder, Niroula, 2026 | Discovering New Problems for DQI | https://arxiv.org/abs/2610.06753 | Low |
| Wang, 2025 | Kernelized DQI | https://arxiv.org/abs/2511.20016 | Low |
| Ljubas, Byrnes, 2026 | Quantum Decoding Algorithms (review) | https://arxiv.org/abs/2605.00312 | Low. Does not list any S_n DQI |
| Kondor, Charikar, 2010 | A Fourier space algorithm for solving quadratic assignment problems | SODA 2010; https://authors.library.caltech.edu/19613 | Medium. Classical source of "QAP is band-limited on S_n" |
| Belis, Crognaletti, Argenton, Grossi, Schuld, 2026 | Probabilistic modeling over permutations using quantum computers | https://arxiv.org/abs/2603.22401 | Medium on technique (S_n QFT loading) |
| Dixit, 2026 | Quantum Speedup for Network Coordination via Fourier Sparsity | https://arxiv.org/abs/2603.07485 | Medium. S_k Fourier methods for scheduling, class functions only, no decoding |
| Moore, Russell, Schulman, 2005 | The Symmetric Group Defies Strong Fourier Sampling | https://arxiv.org/abs/quant-ph/0501056 | Possible no-go analogue, but in the opposite regime (small subgroups) |
| Moore, Russell, 2005 | (Part II) | https://arxiv.org/abs/quant-ph/0501066 | Same |

## Key technical caveat (agent's analysis, unverified)
In abelian DQI, a product of constraints maps to one Fourier character, a syndrome. Over S_n, a product of coset indicators spreads over many irreps with matrix coefficients. It is therefore not a single "codeword", and the semicircle-law analysis does not transfer automatically.

## Still to cover in Phase 3
- Full texts of HDQI, association-scheme DQI, the DQI review and Dixit.
- Citation graphs.
- Permutation-code decoding literature (the decoding problem may already be studied).
- Classical S_n Fourier optimization (Kondor thesis; Huang–Guestrin–Guibas) as dequantization baselines.

# Quick prior-art check: S4, Schur–Weyl immanant estimator

This is the subagent's report as returned (about 17 searches and fetches). Citations are as reported; the orchestrator re-verifies them in Phase 3.

## Verdict: WEAKENED (not killed)

- **The core identity is known.** Kostant (JAMS 1995) gives immanants as traces of GL_n irreps restricted to the 0-weight space, which is in effect ⟨ê_λ|A^{⊗n}|ê_λ⟩. Jing–Liu–Zhang (2025) generalize it.
- **The Gram/PSD special case already appears in quantum information.** Rico–Grinko–Krebs–Zaw (2025, Prop. 5) use weak Schur sampling to derive immanant inequalities.
- **A photonic scheme exists.** Khalique–de Guise–Sanders (2020) estimate quadratic forms in immanants of unitary submatrices interferometrically.
- **No additive-error estimator for general λ was found**, quantum or classical.

**Remaining delta:** a poly(n, 1/ε) quantum additive estimator of Imm_λ(A)/d_λ for arbitrary λ and arbitrary contractions A. It survives only if two things hold. First, it must not be classically achievable; Havlíček–Strelchuk-type dequantization is a real risk. Second, there must be hardness or usefulness evidence. Without both, it is "known identity plus standard Hadamard test", a combination of primitives.

## Closest papers

| Authors, year | Title | Link | Closeness |
|---|---|---|---|
| Khalique, de Guise, Sanders, 2020 | Interferometrically estimating a quadratic form for any immanant of a matrix and its permutations (PRA 101, 052314) | https://arxiv.org/abs/2005.04819 | High (physical scheme, quadratic forms) |
| Kostant, 1995 | Immanant inequalities and 0-weight spaces (JAMS 8) | https://www.ams.org/journals/jams/1995-08-01/S0894-0347-1995-1261291-7/home.html | High for the identity |
| Jing, Liu, Zhang, 2025 | Immanant inequalities and weight spaces | https://arxiv.org/abs/2508.20382 | High for the identity |
| Rico, Grinko, Krebs, Zaw, 2025 | Detection of many-body entanglement partitions in a quantum computer | https://arxiv.org/abs/2511.13822 | Medium-high |
| Bravyi, Chowdhury, Gosset, Havlíček, Zhu, 2023 | Quantum complexity of the Kronecker coefficients | https://arxiv.org/abs/2302.11454 | Medium (toolkit) |
| Havlíček, Strelchuk, 2018 | Quantum Schur Sampling Circuits can be Strongly Simulated | https://arxiv.org/abs/1801.04795 | Medium (dequantization risk) |
| Jordan, 2009 | Permutational Quantum Computing | https://arxiv.org/abs/0906.2508 | Low-medium |
| Aaronson, Hance, 2012 | Generalizing and Derandomizing Gurvits's Approximation Algorithm for the Permanent | https://arxiv.org/abs/1212.0025 | Medium (permanent endpoint) |
| Tillmann et al., 2014 | (partially distinguishable boson sampling; immanants) | https://arxiv.org/abs/1403.3433 | Low-medium (search snippet) |
| Amaro-Alcalá, 2025 | Kostant relation in filtered randomized benchmarking for passive bosonic devices | https://arxiv.org/abs/2511.00842 | Low-medium |
| Daigle, de Guise, Welsh, 2025 | Mixed symmetries of S_n: immanants in the sampling of U(d) submatrices | https://arxiv.org/abs/2508.21108 | Low |
| Dong, Wu, Gao, 2026 | Solution to an open problem on the computational complexity of immanant | https://arxiv.org/abs/2608.24045 | Low (exact complexity) |
| Curticapean, 2021 | A full complexity dichotomy for immanant families | https://arxiv.org/abs/2102.04340 | Low (search snippet) |
| Geller, 2024 | Characterization of Noninteracting Bosons, with Applications (thesis) | https://arxiv.org/abs/2410.10593 | Low |

## Still to cover in Phase 3
- Full text of the de Guise group's papers.
- Appendix E of Rico et al.
- Classical immanant approximations (Barvinok, PSD-permanent methods).
- Dequantization via Monte Carlo over Young's orthogonal form.
- Hardness of normalized-immanant estimation.
- The photonic generalized-bunching literature.

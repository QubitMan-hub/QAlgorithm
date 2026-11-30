# Quick prior-art check: S1, Hermitized Brown-measure spectroscopy

The subagent returned this report after about 18 searches and fetches, reading abstract or HTML pages only. Citations are as reported; the orchestrator re-verifies them in Phase 3.

## Verdict: SURVIVES QUICK CHECK, with clear WEAKENED risk

No quantum algorithm for the Brown measure, a δ-regularized pseudospectral density, or log|det(A−z)| scanned over z was found, and the Girko formula appears in no quantum paper. However, **every ingredient exists**:

- QSVT on the dilation of A−z for pseudospectra (Yang–Leng–Wu–Lin 2026)
- DQC1 normalized-trace estimation of f(A), including log (Ji–Li–Shao–Wang–Zhang 2026)
- Quantum log|det| of a non-Hermitian matrix at a single shift (Fleming et al. 2024)
- Hermitian resolvent-trace density estimation (Futamura et al. 2021)

A referee would likely see S1 as "Yang dilation + Ji DQC1 trace + textbook Girko". **As an algorithm, the delta is thin.** It is a new *combination of primitives*, which the brief explicitly says is not a new algorithm.

## Closest papers

| Authors, year | Title | Link | Closeness |
|---|---|---|---|
| Yang, Leng, Wu, Lin, 2026 | Quantum Estimation of Non-Hermitian Pseudospectra | https://arxiv.org/abs/2603.16214 | **Closest.** Same A−z dilation via QSVT, but used for σ_min and membership, with QMA and PSPACE hardness results. |
| Ji, Li, Shao, Wang, Zhang, 2026 | DQC1-completeness of normalized trace estimation for functions of log-local Hamiltonians | https://arxiv.org/abs/2604.01519 | Supplies the trace-estimation and hardness ingredient almost directly. |
| Fleming, Shyamsundar, Unmuth-Yockey, 2024 | Fermion determinants on a quantum computer | https://arxiv.org/abs/2407.13080 | Already computes log\|det\| of a non-normal matrix at one shift. |
| Futamura, Ye, Sakurai, 2021 | Contour Integral-based Quantum Algorithm for Estimating Matrix Eigenvalue Density | https://arxiv.org/abs/2112.05395 | Resolvent-trace density estimation, Hermitian case only. |
| Pavliuk, Iliasov, Bergholtz, Bzdušek, 2026 | Universal aspects of bulk density of states in non-Hermitian lattices | https://arxiv.org/abs/2608.14508 | Classical physics identifying the Brown measure as the bulk DOS. |
| Alase, Karuvade, 2024 | Resolvent-based quantum phase estimation | https://arxiv.org/abs/2410.04837 | Resolvents of non-normal A on z-curves, for individual eigenvalues. |
| Zhang, Zhang, He, Yuan, 2024 | Exponential quantum advantages for practical non-Hermitian eigenproblems | https://arxiv.org/abs/2401.12091 | z-scan with singular-value threshold, for eigenvalues. |
| Low, Su, 2024 | Quantum eigenvalue processing | https://arxiv.org/abs/2401.06240 | Baseline for non-normal eigenvalue processing. |
| Gutiérrez, Laneve, Sanz, 2026 | Quantum Eigenvalue Transformations for Arbitrary Matrices | https://arxiv.org/abs/2604.19688 | Low. |
| Xie, Xue, Zhang, 2023 | Variational quantum algorithms for scanning the complex spectrum of non-Hermitian systems | https://arxiv.org/abs/2305.19807 | Low. |

## Orchestrator assessment
S1 fails the brief's "not a mere combination of primitives" bar. **Status: demoted.** It is kept as a fallback only if a genuinely new estimator or hardness mechanism can be identified. The identity was verified numerically offline (`phase2_development/checks/check_brown_identity.py`).

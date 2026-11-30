# Quick prior-art check: summary and shortlist adjustment

The user added this step between the Phase 1 freeze and Phase 2. Five web-enabled subagents each made about 15–20 targeted searches. **This is not the full Phase 3 investigation.** Any idea that "survives" here has only escaped the obvious hits.

| Candidate | Quick verdict | Closest prior art | Remaining delta | Decision |
|---|---|---|---|---|
| S1 Brown-measure spectroscopy | Survives but thin | Yang–Leng–Wu–Lin 2026 (pseudospectra via QSVT dilation); Ji et al. 2026 (DQC1 trace of f(A)); Fleming et al. 2024 (quantum log\|det\| of a non-normal matrix) | Girko identity combined with trace estimation, giving a z-resolved density | **Demoted.** This is a combination of known primitives. Phase 2 continues only to look for a genuinely new estimator. |
| S2 Non-abelian DQI over S_n | Survives (framing weakened) | DQI (2024); Hamiltonian DQI (2025, Pauli group); association-scheme DQI (2026); Kondor–Charikar 2010 | DQI over a strongly non-abelian group, with coherent decoding of partial matchings | **Keep.** Highest upside, highest technical risk. |
| S3 Coherent Occupancy Rotations | Survives (slightly weakened) | Quantum Tree Generator (2023), which keeps the history register; Ambainis et al. 2018 | History-free sequential rotations in which construction paths interfere | **Keep.** Easiest to falsify. The toy-gain claim has already been corrected (1.33×, not 2×). |
| S4 Schur–Weyl immanant estimator | Weakened | Kostant 1995 (identity); Rico et al. 2025; Khalique–de Guise–Sanders 2020 | A general-λ, general-A additive estimator, which still needs a hardness or non-dequantization argument | **Keep, conditionally.** It survives only if Phase 2 cannot dequantize it. |
| S5 Epistasis-order spectroscopy | Near kill | Fourier sampling; Caro–Naik–Slote 2024; Montanaro–Osborne 2008 | The application, plus an unproven classical lower bound | **Rejected** as an algorithm. Replaced by alternate #16. |

The replacement, alternate #16 (Grassmann/fermionic field theory for forest and reliability polynomials at complex parameters), gets its own quick check before Phase 2 development.

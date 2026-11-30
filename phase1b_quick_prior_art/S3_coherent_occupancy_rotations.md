# Quick prior-art check: S3, Coherent Occupancy Rotations

This is the subagent's report as returned, covering about 20 searches and fetches. The citations are as reported by the agent. Abstract pages were opened unless marked "search snippet". The orchestrator re-verifies key links in Phase 3.

## Verdict: SURVIVES QUICK CHECK (slightly weakened)

No paper was found that builds a sequential-rotation state with **only element-occupancy qubits**, **no set or decision register**, and different packings merging on the same basis state, followed by amplifying |1^U⟩ for exact cover, packing or knapsack.

The general building blocks are known:
- sequential controlled rotations (the Quantum Tree Generator);
- Grover/DP hybrids (Ambainis et al.);
- Givens rotations between occupation patterns, in quantum chemistry.

The remaining delta is the deliberate removal of the history register, which makes construction paths interfere. This is also the weak point. Without a history register, "annihilation" branches turn the |1^U⟩ amplitude into a signed sum over add/remove histories, and the quadratic claim may fail.

## Closest papers

| Authors, year | Title | Link | Closeness |
|---|---|---|---|
| Wilkening, Lefterovici, Binkowski, Perk, Fekete, Osborne, 2023 (npj QI 2025) | A quantum algorithm for solving 0-1 Knapsack problems | https://arxiv.org/abs/2310.06623 | High on mechanism. QTG explicitly keeps one path qubit per item, so branches never merge. |
| Ambainis, Balodis, Iraids, Kokainis, Prūsis, Vihrovs, 2018 (SODA'19) | Quantum Speedups for Exponential-Time Dynamic Programming Algorithms | https://arxiv.org/abs/1807.05209 | Medium. The DP is classical and stored in QRAM. |
| Gaspers, Li, 2023 | Quantum Algorithms for Graph Coloring and other Partitioning, Covering, and Packing Problems | https://arxiv.org/abs/2311.08042 | Medium on problem, low on mechanism. |
| Bae, Shin, Choi, 2026 | Reducing Circuit Resources in Grover's Algorithm via Constraint-Aware Initialization | https://arxiv.org/abs/2601.17725 | Medium on problem (exact cover). The encoding appears set-variable based. |
| Mandrà, Guerreschi, Aspuru-Guzik, 2015 | Faster than Classical Quantum Algorithm for dense Formulas of Exact Satisfiability and Occupation Problems | https://arxiv.org/abs/1512.00859 | Low to medium. |
| Aharonov, Ta-Shma, 2003 | Adiabatic Quantum State Generation and Statistical Zero Knowledge | https://arxiv.org/abs/quant-ph/0301023 | Conceptual (garbage-free state generation). |
| Lindzey, Rosmanis, 2019 | A Tight Lower Bound for Non-Coherent Index Erasure | https://arxiv.org/abs/1902.07336 | Conceptual: history erasure is hard (search snippet). |
| Christiansen, Binkowski, Wilkening et al., 2024 | Quantum tree generator improves QAOA state-of-the-art for the knapsack problem | https://arxiv.org/abs/2411.00518 | Low to medium (search snippet). |
| Montanaro, 2015 | Quantum walk speedup of backtracking algorithms | https://arxiv.org/abs/1509.02374 | Low (tree nodes carry history). |
| (Quantum chemistry), 2025 | Quantum State Preparation Of Multiconfigurational States For Quantum Chemistry | https://arxiv.org/abs/2508.05390 | Medium on the gate primitive only (search snippet). |

## Still to cover in Phase 3
- QTG follow-ups, including any capacity-only or compressed variants.
- GapP / #P path-sum results (Fenner–Fortnow–Kurtz) bearing on the signed amplitude.
- Quantum dimer, Rokhsar–Kivelson and PXP "tile creation" Hamiltonians.
- XY and Grover mixers.
- Quantum zeta/Möbius transforms on the subset lattice.
- Exact-phrase searches for "coherent dynamic programming" and "garbage-free dynamic programming".

## Orchestrator note (offline check, `phase2_development/checks/check_cor_toy.py`)
On the Phase 1 toy (U={0,1}; sets {0},{1},{0,1}; θ=π/4) the exact quantum success probability is 0.5, but a fair classical sequential sampler achieves **0.375, not the 0.25 that Phase 1 claimed**. The toy gain is 1.33×, not 2×.

# Round 2 quick prior-art check: results

Three web-enabled subagents ran 15–28 searches each. Citations come from the agents' reports, which say each entry was opened at least at abstract level unless marked otherwise. The orchestrator re-verifies them in Phase 3.

| Candidate | Verdict | Killing / closest prior art | Remaining delta |
|---|---|---|---|
| **T1 QLDD** | WEAKENED | The classical core exists: the overlap-consistency relaxation and its dual, with Hermitian potentials on cluster pairs and sub/supergradient ascent, in **Lin & Lindsey 2019, "Variational embedding for quantum many-body problems"** (https://arxiv.org/abs/1910.00560), and **Lin, Rivera Cardoso & Bondesan 2026, "Local Relaxation Hierarchies for Quantum Ground State Energies…"** (https://arxiv.org/abs/2609.40336). Related: Li & Lu 2023 (https://arxiv.org/abs/2305.18571); Kull–Schuch–Dive–Navascués 2022 (https://arxiv.org/abs/2212.03014); Eisert 2023 (arXiv 2301.06142); Dual-VQE (Westerheim et al. 2023, https://arxiv.org/abs/2312.03083); Quantum Bootstrap Embedding (Liu et al. 2023, arXiv 2301.01457). | Only the quantum cluster oracle inside the dual ascent. That is a combination (F6/F7). A certificate that needs QPE overlap assumptions can be invalid, not merely loose, and verifying it needs the quantum oracle too. |
| **T2 Agnostic cubic GL** | WEAKENED → near KILL | The claimed quantum gain at the quadratic step is gone. **Briët & Castro-Silva 2025** (https://arxiv.org/abs/2505.13134) give a classical poly(1/ε) quadratic GL; **Arunachalam, Dutt, Grewal & Gupte 2026** (https://arxiv.org/abs/2609.20771) give algorithmic PFR. Classical cubic baseline: Kim–Li–Tidor 2022 (https://arxiv.org/abs/2207.13281). Milićević 2024 proves a quasi-poly U⁴ inverse theorem (https://arxiv.org/abs/2410.08966). | A quantum gain could only sit in the cocycle "integration" step, and no quantum mechanism for that step has been proposed. |
| **T3 IHT** | WEAKENED | The pipeline is known: **Arad & Landau 2008** (https://arxiv.org/abs/0805.0040) do additive tensor-network evaluation with operator-norm scale; **Van den Nest et al. 2008** (https://arxiv.org/abs/0805.1214) and **De las Cuevas et al. 2011** (arXiv 1104.2517) build quantum circuits for lattice models in complex-parameter regimes, recovering matchgates; isometric gauging is standard in tensor-network-to-circuit compilation. | A decision/classification theory of which Holant signature sets are "isometrizable" (an analogue of matchgate realizability). Deciding this may be TOCI/GI-hard (Cai–Young). The \|Z\|/C ≥ 1/poly requirement is still unshown. |
| **T4 CNSE** | WEAKENED → near KILL; **not an algorithm** | **Anker & Marvian 2025, "Compressing Syndrome Measurement Sequences"** (https://arxiv.org/abs/2509.07288) cover products of generators chosen by a classical parity-check matrix and two-step decoding. Related: Delfosse–Reichardt–Svore 2020 (https://arxiv.org/abs/2002.05180); Delfosse–Reichardt 2020 (https://arxiv.org/abs/2008.05051); Ashikhmin–Lai–Brun 2019 (https://arxiv.org/abs/1907.01393). Baseline: Haug et al. 2025 (https://arxiv.org/abs/2510.13541). | Applying the ebit cost model to cut-crossing checks of a modular code. This is an architecture technique, not a quantum algorithm. |
| **T5 Sign certificates** | WEAKENED → near KILL | **Provazza et al. 2026** (https://arxiv.org/abs/2611.08129) distill quantum shadows into a classical NQS trial for AFQMC. Related: Danilov et al. 2025 (https://arxiv.org/abs/2503.05967); Huggins et al. 2021 (https://arxiv.org/abs/2106.16235); Xu–Li 2022 (https://arxiv.org/abs/2205.14903). | A sign-only model for lattice fixed-node GFMC. "Certificate" is a misnomer: the fixed-node energy is an upper bound anyway. |

## Offline QLDD toy (`phase2_development/T1_qldd/qldd_toy.py`)
Exact cluster solver, 2D Heisenberg model. Counterterms are 1-local and 2-local Paulis on cluster overlaps, optimized with L-BFGS. "Gap closed" is the fraction of the distance from the Anderson bound to E₀ recovered by optimizing the counterterms:

| Lattice | Clusters | E₀ | Anderson | QLDD | Gap closed |
|---|---|---|---|---|---|
| 4×4 | 2×2 (9) | −36.757 | −48.583 | −48.000 | 4.9% |
| 4×4 | 3×3 (4) | −36.757 | −40.027 | −40.027 | 0.0% |
| 4×4 | 3×2 (6) | −36.757 | −45.166 | −43.319 | 22.0% |
| 5×4 | 3×3 (6) | −46.606 | −51.240 | −51.240 | 0.0% |
| 4×4 | 4×2 (3) | −36.757 | −43.374 | −43.187 | 2.8% |

In this toy the counterterm dual adds little over a plain Anderson split. Cluster size dominates bound quality, which matches Eisert's O(1)-energy-density observation. Note that L-BFGS on a nonsmooth concave function may under-optimize.

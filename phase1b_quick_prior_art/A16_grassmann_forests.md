# Quick prior-art check: alternate #16, Grassmann/fermionic algorithm for forest and reliability polynomials

This is the subagent's report as returned (about 17 sources). Citations are as reported; the orchestrator re-verifies them in Phase 3.

## Verdict: WEAKENED

No paper was found that turns the CJSSS Grassmann representation into a quantum algorithm, so novelty is not killed. The value proposition, however, is badly weakened, for two reasons:

- **Relative error is ruled out.** Approximating the reliability polynomial of planar graphs at non-positive algebraic points in the unit disk is #P-hard (Bencs–Piombi–Regts 2025/26). Relative-error quantum evaluation, which is what zero location needs, would therefore imply #P ⊆ BQP.
- **Additive error is of unproven value.** It is the known pathology here, and AAEL's own window degenerates at q = 0.

The remaining delta is an additive-error estimator of F_G(w) at complex parameters on non-planar graphs. It matters only if both of these were shown:
- the error window is smaller than |F_G| on some family of interest;
- the problem is BQP-hard at that scale.

Neither has been shown.

## Closest papers

| Paper | Link | Closeness |
|---|---|---|
| Aharonov, Arad, Eban, Landau 2007, "Polynomial Quantum Algorithms for Additive approximations of the Potts model and other Points of the Tutte Plane" | https://arxiv.org/abs/quant-ph/0702008 | High in scope; degenerate at q = 0 |
| Arad, Landau 2008, "Quantum computation and the evaluation of tensor networks" | https://arxiv.org/abs/0805.0040 | Medium-high; generic route that subsumes this |
| Caracciolo, Jacobsen, Saleur, Sokal, Sportiello 2004, "Fermionic field theory for trees and forests" | https://arxiv.org/abs/cond-mat/0403271 | Source representation |
| Bencs, Piombi, Regts 2025, "On the complex zeros and the computational complexity of approximating the reliability polynomial" | https://arxiv.org/abs/2512.11504 | High (#P-hardness) |
| Galanis, Goldberg, Herrera-Poyatos 2020, "The complexity of approximating the complex-valued Potts model" | https://arxiv.org/abs/2005.01076 | Medium |
| Goldberg, Guo 2014, "The complexity of approximating complex-valued Ising and Tutte partition functions" | https://arxiv.org/abs/1409.5627 | Medium |
| Pabst, Nam 2022, "A Quantum Algorithm for Network Reliability" | https://arxiv.org/abs/2203.10201 | Medium (real reliability) |
| Dias, König 2024, "Classical simulation of non-Gaussian fermionic circuits" | https://arxiv.org/abs/2307.12912 | Medium (dequantization risk) |

## Orchestrator decision
This is a lateral mapping into the Arad–Landau tensor-network framework. Its useful outputs, zero locations, are #P-hard, and it has no hardness evidence for the additive version. **Not promoted to Phase 2 development.** It is recorded as a dead end.

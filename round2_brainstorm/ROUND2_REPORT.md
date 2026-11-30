# Round 2 Brainstorming Report (FROZEN)

**Status:** This round was written closed-book. The three Round 2 agents had no internet, literature or file access. The orchestrator's synthesis below also used no new research; it draws only on the Round 1 quick prior-art results already on record.
**Date:** 2026-11-30
**Why Round 2:** Every Round 1 shortlist candidate failed or was weakened by the quick prior-art check and Phase 2 development:

| Round 1 idea | Outcome | Stage |
|---|---|---|
| S1 | combination of primitives | Phase 2 |
| S2 | dequantized | Phase 2 |
| S3 | broken | Phase 2 |
| S5 | rejected | quick prior-art check |
| #16 | rejected | quick prior-art check |
| S4 | pending | — |

The brief requires returning to brainstorming in this situation. At the user's instruction, Round 2 used 2–3 subagents.

| File | Lens | Ideas | Survivors (agent's own verdict) |
|---|---|---|---|
| `raw/01_structure_first_theorist.md` | Structures where a quantum state is native | 6 | 1 (+1 primitive only) |
| `raw/02_classical_reformulator.md` | Classical algorithms past their structural boundary | 7 | 2 (conditional) |
| `raw/03_quantum_input_contrarian.md` | Quantum/succinct inputs; certificate outputs | 5 (+6 killed during generation) | 2 (+1 weak) |

Total: 18 written-up ideas plus 6 killed during generation. The Round 1 and Round 2 totals together exceed 50 ideas.

## 1. Standing filters (Round 1 F1–F7, plus new Round 2 filters)

F1 sign · F2 basis-sandwich · F3 normalization · F4 history/index erasure · F5 dequantization by band-limit / sequential sampling · F6 combination of primitives · F7 new application of an existing algorithm.

The two Round 2 agents each proposed filters labelled F8–F10, using the same numbers for different rules. They are renumbered below:

| New # | Filter | Source |
|---|---|---|
| F8 | **Frobenius normalization:** error ∝ ∏‖T‖_F is classically achievable by overlap sampling; you need isometric (operator-norm) structure | reformulator |
| F9 | **Computable terms:** a coherent sum of individually classically computable terms gives at most a quadratic gain | reformulator |
| F10 | **Weak-loop regime:** cluster expansions cover near-vacuum regimes | reformulator |
| F11 | **Invariant projection:** postselecting onto an invariant subspace has exponentially small success in the number of parties | reformulator |
| F12 | **Equidistribution:** 1/poly-resolution spectral statistics of arithmetic or expander objects are classically predictable | structure-first |
| F13 | **Deligne barrier:** additive access to algebraic exponential sums sees only the predictable main term | structure-first |
| F14 | **Marginal dequantization:** compute the marginals of Bell/Fourier samplers on graph/Choi states first | structure-first |

## 2. Catalogue of distinct Round 2 ideas

| # | Idea | Agent verdict |
|---|---|---|
| R2-1 | Gross-point Hecke spectroscopy | dies (F12) |
| R2-2 | Gauss-sum phase oracle → Kloosterman sampler | primitive only (F13) |
| R2-3 | GSO / spin-structure superposition for #PM (found by two agents) | dies (F9 + F3) |
| R2-4 | Periodic lattice Gaussian for the smoothing parameter | dies (F4) |
| R2-5 | Complex weight enumerators under coherent noise | dies (F7: Knill–Laflamme, IQP) |
| R2-6 | **Agnostic cubic Goldreich–Levin via derivative states + quantum agnostic stabilizer learning + cocycle integration** | survives, medium-high risk |
| R2-7 | **Isometric Holographic Transformations (IHT)** | survives conditionally (needs \|Z\|/C ≥ 1/poly) |
| R2-8 | Anyonic Kasteleyn crossing-phase matching sums | dies on F3 for the matching signature |
| R2-9 | Operator-scaling gauge for contraction | dies (F8) |
| R2-10 | BP-gauged loop series | dies (F10) |
| R2-11 | Local Schur sampling for tensor-scaling null cone | dies (F11) |
| R2-12 | Riemann theta via metaplectic representation | dies (F2) |
| R2-13 | **QLDD: Lagrangian dual decomposition with quantum cluster oracles → certified ground-energy lower bounds** | survives, medium risk |
| R2-14 | **CNSE: compressed nonlocal syndrome extraction (ebit savings in modular QEC)** | survives, medium risk; not a speedup |
| R2-15 | Quantum-learned sign certificates for fixed-node QMC | alive but weak |
| R2-16 | Coherent-noise ML decoding | killed (F3/F4) |
| R2-17 | Antiunitary-symmetry certification via SWAP on Choi state | high prior-art risk |
| R2-18 | Kloosterman / Deligne-type statistics (merged with R2-2) | — |

## 3. Round 2 shortlist

| Rank | Candidate | Why | Main threat |
|---|---|---|---|
| **T1** | **QLDD** (R2-13) | Produces something no current quantum algorithm does: a *rigorous, independently checkable lower bound* on ground-state energy. The algorithmic content is a concave Lagrangian dual whose supergradients are quantum-measured overlap RDMs. It is implementable and testable at small scale. | F7: "QPE inside a classical convex method". Prior art could include classical Anderson/cluster duals, quantum embedding (DMET, bootstrap) and "quantum lower bounds" via SDP. Validity also depends on ground-state overlap. |
| **T2** | **Agnostic cubic GL** (R2-6) | Concrete output (a polynomial). Possible superpolynomial separation in 1/ε, and cryptanalytic relevance. | It is a composition of known quantum learners. An algorithmic PFR could shrink the gap. Related Round 1 idea #25 was rated high prior-art risk. |
| **T3** | **IHT** (R2-7) | A new tractability class: signatures that can be made isometric, with a pre-certified normalization. Extends Valiant's holographic framework toward quantum. | No demonstrated instance with \|Z\|/C ≥ 1/poly in the hard region; may be empty in practice. |
| **T4** | **CNSE** (R2-14) | A concrete protocol saving the scarce resource (inter-module ebits) in modular fault-tolerant computing. Simulable. | Not a computational speedup ("algorithm" only in the protocol sense). "Measure stabilizer products" may already exist. |
| **T5** | **Quantum sign certificates for QMC** (R2-15) | The quantum computer outputs a reusable classical certificate. | Classical nodal optimization is a strong rival; the idea is close to Huggins et al. 2022. |

## 4. Freeze statement
This report and `raw/*.md` were written before any Round 2 internet access. Citations in them are from memory and **unverified**. SHA-256 manifest: `FREEZE_MANIFEST.txt`.

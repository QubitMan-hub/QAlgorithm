# Phase 2: S3, Coherent Occupancy Rotations (COR). Verdict: **BROKEN**

## 1. Formulation
- **Input:** a universe U with |U| = n, a family of sets S_1..S_m given as bitmasks, and angles θ_j.
- **Output:** a sample of an exact cover. We want a high probability that the final occupancy pattern is 1^U.
- **State:** n occupancy qubits only. There is no register recording which sets were chosen.
- **Operation for set S** (a multi-controlled two-level rotation):
  - |b⟩ with b∩S = ∅ ↦ cos θ|b⟩ + sin θ|b∪S⟩
  - |b⟩ with S ⊆ b ↦ cos θ|b⟩ − sin θ|b∖S⟩
  - identity otherwise
- **Measurement:** the computational basis, or amplitude amplification of |1^U⟩.
- **Cost per round:** m multi-controlled rotations, each a |S|-qubit Givens rotation, so O(Σ|S_j|) gates with ancilla-free decompositions. Amplification needs about 1/√P_q rounds.

## 2. Intended quantum effect
Different packings that reach the same union land on the same basis state, so their amplitudes add.
- If all paths were positive, P_q = (Σ_C √q_C)².
- A history-register construction (QTG-style) gives P_cl = Σ_C q_C.
- For N equal-weight covers this is a gain of N in probability, and √N in amplitude-amplification cost.

## 3. Why it fails: theory
Unitarity forbids merging histories without reverse branches. Because the map is a bijection on 2^n patterns, |1_S⟩ must flow back to |0_S⟩. This has two effects:
1. **Annihilation:** a set whose elements are already covered by *other* sets removes them, with a negative sign.
2. **Penalty on good paths:** good paths pick up a cos θ factor at every later set that is fully contained in the current union.

This is the same obstruction as index erasure: you cannot coherently forget "which history" without paying for it (cf. Lindzey–Rosmanis lower bounds; Aharonov–Ta-Shma). The interference COR exploits is therefore signed, and nothing guarantees it is constructive.

## 4. Why it fails: numerics
Exact statevector simulation on random instances with planted exact covers; `cor_sim.py` produced `cor_sim_out.txt`, and `cor_repair.py` produced `cor_repair_out.txt`.

| Setting | √(P_q / P_cl) (COR vs QTG+Grover cost ratio; >1 favors COR) |
|---|---|
| Uniform θ, random order, n = 10–18, up to 50,625 exact covers | **0.02 – 0.29** (COR is 3–50× worse) |
| Canonical (DLX-like) order plus per-block optimized angles | **0.10 – 0.83** (still worse in every instance) |

- The "no-removal ideal" P_NR is 10–400× larger than the real P_q. The annihilation branches destroy the effect.
- The Phase 1 toy claim of "1/2 vs 1/4" was itself wrong: the fair classical value is 0.375.

## 5. Originality assessment
The mechanism (history-free sequential rotations) appears unpublished in the quick check. But it is unpublished as an algorithm because it does not work.

**Verdict: BROKEN.** Rejected. Repairing it would require a register that records history, and that brings it back to the Quantum Tree Generator. The obstruction is information-theoretic.

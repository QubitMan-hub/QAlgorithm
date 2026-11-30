# Quick prior-art check: S5, Epistasis-order spectroscopy

This is the subagent's report as returned (about 15 searches and fetches). Citations are as reported; the orchestrator re-verifies them in Phase 3.

## Verdict: WEAKENED, near KILL as an algorithm

The mechanism is standard Fourier sampling. Several earlier works already use the same ingredients:
- Caro–Naik–Slote already estimate E|S| from Fourier samples.
- Montanaro–Osborne's quantum Goldreich–Levin estimates the weight of any coefficient set, which includes level sets.
- The Maitra group targets level-≤m Walsh weight (resiliency).

Histogramming |S| to get every W_k is an immediate corollary. What remains:
- (i) an unproven classical lower bound for estimating an individual mid-level W_k;
- (ii) the application framing (no quantum epistasis-spectrum paper was found);
- (iii) extension to real-valued and Z_q inputs.

Under the brief's rule that a new application is not a new algorithm, **S5 is rejected as an algorithm candidate.** Part (i), the classical lower bound, is noted as a possible standalone complexity-theory side project.

## Closest papers

| Authors, year | Title | Link | Closeness |
|---|---|---|---|
| Montanaro, de Wolf, 2013 | A Survey of Quantum Property Testing | https://arxiv.org/abs/1310.2035 | High (primitive) |
| Caro, Naik, Slote, 2024 | Testing Classical Properties from Quantum Data | https://arxiv.org/abs/2411.12730 | Very high (E\|S\| from Fourier samples) |
| Montanaro, Osborne, 2008 | Quantum Boolean functions | https://arxiv.org/abs/0810.2435 | High |
| Dutta, Maitra, Mukherjee, 2021 | Following Forrelation – Quantum Algorithms in Exploring Boolean Functions' Spectra | https://arxiv.org/abs/2104.12212 | High |
| Chakraborty, Maitra, 2016 | Application of Grover's algorithm to check non-resiliency of a Boolean function | DOI 10.1007/s12095-015-0156-3 | Medium-high (search snippet) |
| Chen, 2026 | Exponential Quantum Advantage in Testing Fourier Dimensionality | https://arxiv.org/abs/2609.25816 | Medium |
| Arunachalam, Dutt, 2024 | Learning low-degree quantum objects | https://arxiv.org/abs/2405.10933 | Medium (search snippet) |
| Bansal, Sinha, 2020 | k-Forrelation Optimally Separates Quantum and Classical Query Complexity | https://arxiv.org/abs/2008.07003 | Medium (search snippet) |
| Sherstov, Storozhenko, Wu, 2020 | An Optimal Separation of Randomized and Quantum Query Complexity | https://arxiv.org/abs/2008.10223 | Medium (search snippet) |

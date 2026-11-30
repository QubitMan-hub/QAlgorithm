"""Exp4: sparse regime m=O(n): are g_J nearly orthogonal, and is 'decoding' J from pi trivial (J = S(pi))?
Reports: Gram deviation ||G-I||_op over nonzero normalized g_J, and Pr_{J, pi~unif(coset J)}[S(pi) != J]."""
import itertools, numpy as np
from s2_lib import *
rng = np.random.default_rng(11)
print("n m ell | #nonzero J  ||G-I||_op  Pr[S(pi)!=J]")
for n, m in [(7, 7), (8, 8), (8, 16), (8, 40)]:
    P = perms(n); C = rand_constraints(n, m, rng, "pair")
    G1 = np.array([indicator(P, c) for c in C]).astype(bool)
    for ell in (1, 2):
        Js = [J for k in range(ell + 1) for J in itertools.combinations(range(m), k)]
        V = [np.logical_and.reduce(G1[list(J)]) if J else np.ones(len(P), bool) for J in Js]
        keep = [(J, v) for J, v in zip(Js, V) if v.any()]
        U = np.array([v / np.sqrt(v.sum()) for _, v in keep])
        dev = np.linalg.norm(U @ U.T - np.eye(len(U)), 2)
        # ambiguity: J uniform over nonzero, pi uniform over coset
        Sp = G1.T  # (n!, m) satisfied sets
        amb = np.mean([np.mean(Sp[v].sum(1) != len(J)) for J, v in keep])
        print(f"{n} {m:2d} {ell} | {len(keep):4d}  {dev:.3f}  {amb:.3f}")

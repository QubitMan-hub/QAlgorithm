"""Exp1: Gram matrices of product-coset vectors g_J (=Fourier vectors up to unitary QFT),
and LCU-style 'decoding' success probability."""
import itertools, numpy as np
from s2_lib import *

rng = np.random.default_rng(1)
print("n m ell kind centered | #J rank  maxcos  meancos  cond(G)")
for n in (4, 5, 6):
    P = perms(n)
    for kind in ("pair", "single"):
        m = 6
        C = rand_constraints(n, m, rng, kind)
        G1 = np.array([indicator(P, c) for c in C])
        for centered in (False, True):
            g = G1 - G1.mean(1, keepdims=True) if centered else G1
            for ell in (1, 2, 3):
                Js = [J for k in range(ell + 1) for J in itertools.combinations(range(m), k)]
                V = np.array([np.prod(g[list(J)], axis=0) if J else np.ones(len(P)) for J in Js])
                nr = np.linalg.norm(V, axis=1); keep = nr > 1e-12
                U = V[keep] / nr[keep, None]
                Gm = U @ U.T
                off = np.abs(Gm[~np.eye(len(U), dtype=bool)])
                ev = np.linalg.eigvalsh(Gm)
                rank = int((ev > 1e-9).sum())
                cond = ev.max() / ev[ev > 1e-9].min()
                print(f"{n} {m} {ell} {kind:6s} {int(centered)} | {len(Js):3d} {rank:3d}  {off.max():.3f}  {off.mean():.3f}  {cond:9.1f}"
                      + ("" if keep.all() else f"  (zero vecs: {int((~keep).sum())})"))

# LCU 'decoding' success probability for the optimal P (pair constraints, uncentered)
print("\nLCU success: state sum_J a_|J| ||g_J|| |J>|g_J^>  -> project J-register onto uniform |u>")
print("n m ell |  p_LCU   p_reject(classical: E[P^2]/max P^2)")
for n in (5, 6, 7):
    P = perms(n); m = 2 * n
    C = rand_constraints(n, m, rng, "pair")
    G1 = np.array([indicator(P, c) for c in C]); f = G1.sum(0)
    for ell in (1, 2, 3):
        # optimal degree-ell P over value distribution (see exp3); compute via generalized eigenproblem
        vals, cnt = np.unique(f, return_counts=True)
        X = np.vander(vals / max(vals.max(), 1), ell + 1, increasing=True)
        A = X.T @ (cnt[:, None] * vals[:, None] * X); B = X.T @ (cnt[:, None] * X)
        from scipy.linalg import eigh
        w, Vv = eigh(A, B + 1e-12 * np.eye(ell + 1)); coef = Vv[:, -1]
        Pf = np.vander(f / max(vals.max(), 1), ell + 1, increasing=True) @ coef
        # express P(f) = sum_k alpha_k e_k(g) with e_k = C(f,k) (g binary, unit weights)
        from math import comb
        M = np.array([[comb(v, k) for k in range(ell + 1)] for v in range(ell + 1)], float)
        pv = np.vander(np.arange(ell + 1) / max(vals.max(), 1), ell + 1, increasing=True) @ coef
        alpha = np.linalg.solve(M, pv)
        Js = [J for k in range(ell + 1) for J in itertools.combinations(range(m), k)]
        S = np.zeros(len(P)); den = 0.0
        for J in Js:
            v = np.prod(G1[list(J)], axis=0) if J else np.ones(len(P))
            S += alpha[len(J)] * v; den += alpha[len(J)] ** 2 * (v @ v)
        assert np.allclose(S, Pf), "expansion mismatch"
        p_lcu = (S @ S) / (len(Js) * den)
        p_rej = np.mean(Pf ** 2) / np.max(Pf ** 2)
        print(f"{n} {m} {ell} | {p_lcu:.2e}   {p_rej:.2e}")

"""Exp3: expected f under Pr ∝ P(f)^2 for the best degree-ell P (exact, from value histogram),
vs uniform random, vs 2-swap local search, vs max; plus abelian-DQI semicircle formula for reference.
Also dimensions of low-irrep subspace V_k."""
import numpy as np
from scipy.linalg import eigh
from s2_lib import *

def best_P_value(f, ell):
    vals, cnt = np.unique(f, return_counts=True)
    s = max(vals.max(), 1)
    X = np.vander(vals / s, ell + 1, increasing=True)
    A = X.T @ (cnt[:, None] * vals[:, None] * X); B = X.T @ (cnt[:, None] * X)
    k = min(ell + 1, len(vals))  # degree >= #distinct values-1 makes B singular
    if k < ell + 1: X = X[:, :k]; A = A[:k, :k]; B = B[:k, :k]
    w, _ = eigh(A, B)
    return w[-1]

def local_search(fun, n, rng, starts=200):
    res = []
    for _ in range(starts):
        p = list(rng.permutation(n)); cur = fun(p); improved = True
        while improved:
            improved = False
            best = (cur, None)
            for i in range(n):
                for j in range(i + 1, n):
                    p[i], p[j] = p[j], p[i]; v = fun(p); p[i], p[j] = p[j], p[i]
                    if v > best[0]: best = (v, (i, j))
            if best[1]:
                i, j = best[1]; p[i], p[j] = p[j], p[i]; cur = best[0]; improved = True
        res.append(cur)
    return np.mean(res), np.mean(np.array(res) == max(res))

def semicircle(m, ell, rho):
    x = ell / m
    return m * (np.sqrt(x * (1 - rho)) + np.sqrt(rho * (1 - x))) ** 2 if x <= 1 - rho else m

rng = np.random.default_rng(3)
print("family n m | max  E_unif  ell=1 ell=2 ell=3 ell=4 | semicircle(l=1..4) | LS(2-swap) avg, frac@best")
for n in (7, 8):
    P = perms(n)
    for fam in ("pair", "cyclic"):
        if fam == "pair":
            m = 3 * n; C = rand_constraints(n, m, rng, "pair")
            f = sum(indicator(P, c) for c in C); rho = 1 / (n * (n - 1))
            fun = lambda p, C=C: sum(p[c[0]] == c[1] and p[c[2]] == c[3] for c in C)
        else:  # sigma(b)-sigma(a) == c mod n, random a!=b, c != 0
            m = 2 * n
            T = [(int(a), int(b), int(rng.integers(1, n))) for a, b in (rng.choice(n, 2, replace=False) for _ in range(m))]
            f = sum(((P[:, b].astype(int) - P[:, a]) % n == c).astype(float) for a, b, c in T)
            rho = 1 / (n - 1)
            fun = lambda p, T=T: sum((p[b] - p[a]) % n == c for a, b, c in T)
        row = [best_P_value(f, l) for l in (1, 2, 3, 4)]
        sc = [semicircle(m, l, rho) for l in (1, 2, 3, 4)]
        ls, fr = local_search(fun, n, rng)
        print(f"{fam:6s} {n} {m:2d} | {f.max():.0f}  {f.mean():.2f}  " + " ".join(f"{v:.2f}" for v in row)
              + " | " + " ".join(f"{v:.2f}" for v in sc) + f" | {ls:.2f}, {fr:.2f}")

print("\ndim V_k = sum_{lambda_1>=n-k} d_lambda^2  vs n!")
for n in (8, 20, 50, 100):
    print(n, [f"k={k}: {float(low_irrep_dim(n, k)):.2e}" for k in (2, 4, 8)], f"n!={float(math.factorial(n)):.2e}")
assert low_irrep_dim(6, 6) == math.factorial(6)

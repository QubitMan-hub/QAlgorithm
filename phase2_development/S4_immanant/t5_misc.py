"""Misc checks: (i) Kostant torus formula Imm_lam(A) = E_theta[e^{-i sum theta} s_lam(A D_theta)]
(classical MC estimator with sample bound D_lam/d_lam); (ii) Plancherel probabilities d^2/n!;
(iii) permanent-on-top numerics for PSD Gram matrices; (iv) |Imm/d| for near-identity unitaries."""
import itertools, math, numpy as np
from scipy.optimize import minimize
from scipy.linalg import expm
from snlib import *

rng = np.random.default_rng(3)


def schur_poly_matrix(M, lam):
    """s_lam(eigs of M) via Jacobi-Trudi in h_k computed from p_k = Tr M^k (Newton)."""
    n = M.shape[0]; K = sum(lam)
    p = [None] + [np.trace(np.linalg.matrix_power(M, k)) for k in range(1, K + 1)]
    h = [1.0 + 0j] + [0j] * K
    for k in range(1, K + 1):
        h[k] = sum(p[i] * h[k - i] for i in range(1, k + 1)) / k
    l = len(lam)
    J = np.array([[h[lam[i] - i + j] if 0 <= lam[i] - i + j <= K else 0 for j in range(l)] for i in range(l)])
    return np.linalg.det(J)


print("(i) torus formula check")
for n in [3, 4]:
    A = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n)); A /= np.linalg.norm(A, 2)
    G = n + 1; grid = 2 * np.pi * np.arange(G) / G
    for lam in partitions(n):
        acc = 0
        for th in itertools.product(grid, repeat=n):
            acc += np.exp(-1j * sum(th)) * schur_poly_matrix(A @ np.diag(np.exp(1j * np.array(th))), lam)
        acc /= G ** n
        print(f"  n={n} lam={lam} torus={acc:.6f} Imm={immanant(A, lam):.6f}  bound D/d={dim_gl(lam,n)/dim_sn(lam):.2f}")

print("\n(ii) Plancherel: max_lam d^2/n! and value for (n), staircase")
for n in [5, 10, 20, 30, 40, 60]:
    best = max(partitions(n), key=lambda l: dim_sn(l))
    print(f"  n={n} max d^2/n! = {dim_sn(best)**2/math.factorial(n):.3e} at {best};  (n): {1/math.factorial(n):.1e}")

print("\n(iii) permanent-on-top: max over Gram matrices of Imm_lam/d - per (n=5, 6), random + local opt")
for n in [5]:
    perms, cts = all_perm_data(n)
    lams = [l for l in partitions(n) if l != (n,)]
    for r in [2, 3, n]:
        def gram(v):
            V = (v[:n * r] + 1j * v[n * r:]).reshape(n, r)
            V /= np.linalg.norm(V, axis=1, keepdims=True)
            return V @ V.conj().T
        best = -1e9; arg = None
        for trial in range(30):
            v0 = rng.standard_normal(2 * n * r)
            for lam in lams:
                f = lambda v: -(immanants_all(gram(v), [lam], perms, cts)[lam].real / dim_sn(lam) - per(gram(v)).real)
                res = minimize(f, v0, method="Nelder-Mead", options={"maxiter": 600})
                if -res.fun > best:
                    best = -res.fun; arg = lam
        print(f"  n={n} rank<={r}: max(Imm/d - per) found = {best:.4e} (lam={arg})")

print("\n(iv) |Imm/d| for U = exp(i t H), H GUE normalised ||H||=1, n=7")
n = 7; perms, cts = all_perm_data(n)
H = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n)); H = (H + H.conj().T); H /= np.linalg.norm(H, 2)
for t in [0.3, 1, 3, 10]:
    U = expm(1j * t * H); im = immanants_all(U, list(partitions(n)), perms, cts)
    s = " ".join(f"{''.join(map(str,l))}:{abs(im[l])/dim_sn(l):.3f}" for l in [(7,), (4, 3), (3, 3, 1), (3, 2, 1, 1), (1,) * 7])
    print(f"  t={t}: {s}")

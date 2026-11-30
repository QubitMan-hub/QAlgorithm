"""Task 3: classical additive estimator for Imm_lam(A)/d_lam via expansion of chi_lam in
'mixed Young characters' psi_{alpha|beta} = Ind_{S_alpha x S_beta}^{S_n}(triv (x) sgn).
  sum_s psi_{alpha|beta}(s) prod_i A_{i,s(i)} = sum_{ordered set partitions B} prod_k per(A[B_k]) prod_l det(A[B'_l])
Each block per/det of a contraction has modulus <= 1 and per has a Gurvits estimator bounded by 1.
=> estimator of Imm/d bounded by F = sum_j |c_j| psi_j(e) / d_lam; samples O(F^2/eps^2).
We minimise F by LP over all expansions, and compare with Jacobi-Trudi (h) and dual JT (e)."""
import math, itertools, sys, numpy as np
from functools import lru_cache
from scipy.optimize import linprog
from snlib import *


def mixed_types(n):
    out = []
    for k in range(n + 1):
        for a in partitions(k):
            for b in partitions(n - k):
                if 1 in b:  # size-1 sign block == size-1 trivial block; canonicalise
                    continue
                out.append((a, b))
    return out


def mixed_char(a, b, rho):
    """value of Ind(triv_a (x) sgn_b) at cycle type rho = coefficient count with signs."""
    caps = tuple(a) + tuple(b); na = len(a)

    @lru_cache(maxsize=None)
    def rec(i, rem):
        if i == len(rho):
            return 1 if all(r == 0 for r in rem) else 0
        L = rho[i]; tot = 0
        for k, r in enumerate(rem):
            if r >= L:
                s = 1 if k < na else (-1) ** (L - 1)
                nr = list(rem); nr[k] -= L
                tot += s * rec(i + 1, tuple(nr))
        return tot
    return rec(0, caps)


def multinom(parts):
    n = sum(parts); r = math.factorial(n)
    for p in parts:
        r //= math.factorial(p)
    return r


def jt_F(lam):
    """Jacobi-Trudi: chi_lam = sum_w sgn(w) psi^{lam+delta-w(delta)}; F = sum psi(e)/d."""
    l = len(lam); tot = 0
    for w in itertools.permutations(range(l)):
        comp = [lam[i] - i + w[i] for i in range(l)]
        if min(comp) < 0:
            continue
        tot += multinom(comp)
    return tot / dim_sn(lam)


def lp_F(n, lam, types, table, rhos):
    chi = np.array([mn_char(lam, r) for r in rhos], float)
    d = dim_sn(lam)
    w = np.array([table[t][0] for t in types], float) / d  # psi(e)/d ; rhos[0] = identity
    M = np.array([table[t] for t in types], float).T  # rows: classes
    c = np.concatenate([w, w])
    Aeq = np.hstack([M, -M])
    res = linprog(c, A_eq=Aeq, b_eq=chi, bounds=(0, None), method="highs")
    return res.fun, res


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    for n in range(3, nmax + 1):
        rhos = sorted(partitions(n), key=lambda r: -len(r))  # identity (1^n) first
        assert rhos[0] == (1,) * n
        types = mixed_types(n)
        table = {t: [mixed_char(t[0], t[1], r) for r in rhos] for t in types}
        worst = None; rows = []
        for lam in partitions(n):
            Flp, _ = lp_F(n, lam, types, table, rhos)
            Fh = jt_F(lam); Fe = jt_F(conj(lam))
            rows.append((lam, dim_sn(lam), Flp, Fh, Fe))
            if worst is None or Flp > worst[2]:
                worst = rows[-1]
        print(f"=== n={n}  #mixed types={len(types)}")
        for lam, d, Flp, Fh, Fe in rows:
            if n <= 8 or (lam == worst[0]) or len(lam) in (1, 2) or lam[0] <= 2:
                print(f"  lam={lam} d={d} F_LP={Flp:.3f} F_JT(h)={Fh:.3f} F_JT(e)={Fe:.3f}")
        print(f"  WORST: lam={worst[0]} F_LP={worst[2]:.3f}   max over lam of min(JTh,JTe)="
              f"{max(min(r[3], r[4]) for r in rows):.3f}")

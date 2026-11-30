"""Small S_n / immanant toolkit (exact, brute force where needed)."""
import itertools, math
from functools import lru_cache
import numpy as np


def partitions(n, maxp=None):
    if maxp is None:
        maxp = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxp), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def conj(lam):
    return tuple(sum(1 for r in lam if r > j) for j in range(lam[0])) if lam else ()


def cycle_type(perm):
    n = len(perm); seen = [False] * n; ct = []
    for i in range(n):
        if not seen[i]:
            L = 0; j = i
            while not seen[j]:
                seen[j] = True; j = perm[j]; L += 1
            ct.append(L)
    return tuple(sorted(ct, reverse=True))


@lru_cache(maxsize=None)
def mn_char(lam, rho):
    """Murnaghan-Nakayama: chi_lam(rho). lam, rho partitions (tuples)."""
    if sum(lam) == 0:
        return 1
    r = rho[0]; rest = rho[1:]
    L = len(lam)
    beta = [lam[i] + (L - 1 - i) for i in range(L)]  # distinct, decreasing
    bset = set(beta); total = 0
    for b in beta:
        nb = b - r
        if nb >= 0 and nb not in bset:
            sign = (-1) ** sum(1 for c in beta if nb < c < b)
            newb = sorted([c for c in beta if c != b] + [nb], reverse=True)
            Ln = len(newb)
            newlam = tuple(x for x in (newb[i] - (Ln - 1 - i) for i in range(Ln)) if x > 0)
            total += sign * mn_char(newlam, rest)
    return total


def dim_sn(lam):
    n = sum(lam); lc = conj(lam); h = 1
    for i, r in enumerate(lam):
        for j in range(r):
            h *= (r - j - 1) + (lc[j] - i - 1) + 1
    return math.factorial(n) // h


def dim_gl(lam, N):
    lc = conj(lam); num = 1; den = 1
    for i, r in enumerate(lam):
        for j in range(r):
            num *= N + j - i
            den *= (r - j - 1) + (lc[j] - i - 1) + 1
    return num // den


def class_size(rho):
    n = sum(rho); c = math.factorial(n)
    from collections import Counter
    for k, m in Counter(rho).items():
        c //= (k ** m) * math.factorial(m)
    return c


def immanant(A, lam):
    n = A.shape[0]; tot = 0
    for p in itertools.permutations(range(n)):
        tot += mn_char(lam, cycle_type(p)) * np.prod(A[np.arange(n), p])
    return tot


def all_perm_data(n):
    perms = list(itertools.permutations(range(n)))
    cts = [cycle_type(p) for p in perms]
    return perms, cts


def immanants_all(A, lams, perms=None, cts=None):
    n = A.shape[0]
    if perms is None:
        perms, cts = all_perm_data(n)
    prods = np.array([np.prod(A[np.arange(n), p]) for p in perms])
    out = {}
    for lam in lams:
        ch = np.array([mn_char(lam, c) for c in cts], dtype=float)
        out[lam] = ch @ prods
    return out


def haar_unitary(n, rng):
    Z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2)
    Q, R = np.linalg.qr(Z)
    return Q * (np.diag(R) / abs(np.diag(R)))


def per(A):
    """Ryser permanent."""
    n = A.shape[0]; tot = 0
    for S in range(1, 1 << n):
        cols = [j for j in range(n) if S >> j & 1]
        tot += (-1) ** len(cols) * np.prod(A[:, cols].sum(axis=1))
    return (-1) ** n * tot

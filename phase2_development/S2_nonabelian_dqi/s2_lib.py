"""S2: DQI-on-S_n analysis library. Brute force over S_n for n<=8."""
import itertools, math
import numpy as np

def perms(n):
    return np.array(list(itertools.permutations(range(n))), dtype=np.int8)

def rand_constraints(n, m, rng, kind="pair"):
    """kind='pair': g=1[pi(i)=a & pi(i')=a'];  kind='single': g=1[pi(i)=a]."""
    C = set()
    while len(C) < m:
        if kind == "pair":
            i, i2 = rng.choice(n, 2, replace=False); a, a2 = rng.choice(n, 2, replace=False)
            C.add((int(i), int(a), int(i2), int(a2)))
        else:
            C.add((int(rng.integers(n)), int(rng.integers(n))))
    return sorted(C)

def cons_points(c):
    return [(c[0], c[1])] if len(c) == 2 else [(c[0], c[1]), (c[2], c[3])]

def indicator(P, c):
    v = np.ones(len(P), dtype=bool)
    for i, a in cons_points(c):
        v &= (P[:, i] == a)
    return v.astype(float)

def n_extensions(n, pts):
    """# perms consistent with a set of (i,a) points (closed form): (n-k)! or 0."""
    d = {}; r = {}
    for i, a in pts:
        if d.get(i, a) != a or r.get(a, i) != i:
            return 0
        d[i] = a; r[a] = i
    return math.factorial(n - len(d))

def hook_dims(n):
    """dict partition -> dimension via hook length formula."""
    out = {}
    def parts(n, mx):
        if n == 0: yield (); return
        for k in range(min(n, mx), 0, -1):
            for p in parts(n - k, k): yield (k,) + p
    for lam in parts(n, n):
        conj = [sum(1 for x in lam if x > j) for j in range(lam[0])]
        h = 1
        for i, li in enumerate(lam):
            for j in range(li):
                h *= (li - j - 1) + (conj[j] - i - 1) + 1
        out[lam] = math.factorial(n) // h
    return out

def low_irrep_dim(n, k):
    """dim V_k = sum_{lambda_1 >= n-k} d_lambda^2 (exact via sum over partitions of k for the tail)."""
    # d_lambda for lambda=(n-|mu|, mu): use hook formula on that shape
    tot = 0
    def parts(n, mx):
        if n == 0: yield (); return
        for kk in range(min(n, mx), 0, -1):
            for p in parts(n - kk, kk): yield (kk,) + p
    for s in range(0, k + 1):
        for mu in parts(s, s if s else 0):
            if mu and mu[0] > n - s: continue
            lam = (n - s,) + mu
            conj = [sum(1 for x in lam if x > j) for j in range(lam[0])]
            h = 1
            for i, li in enumerate(lam):
                for j in range(li):
                    h *= (li - j - 1) + (conj[j] - i - 1) + 1
            tot += (math.factorial(n) // h) ** 2
    return tot

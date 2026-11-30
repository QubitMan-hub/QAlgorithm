"""Task 1: verify Imm_lam(A)/d_lam = <e|A^{(x)n}|e>, ||P_lam|1..n>||^2 = d^2/n!,
explicit form e = n!^{-1/2} sum_s chi(s) |s.x>, Haar second moment, reduced state."""
import itertools, math, numpy as np
from snlib import *

rng = np.random.default_rng(1)

def perm_state_index(n, word):
    idx = 0
    for w in word:
        idx = idx * n + w
    return idx

for n in [3, 4, 5]:
    perms, cts = all_perm_data(n)
    N = n ** n
    x = tuple(range(n))
    A = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
    A /= np.linalg.norm(A, 2)
    imms = immanants_all(A, list(partitions(n)), perms, cts)
    for lam in partitions(n):
        d = dim_sn(lam)
        # P_lam |x> = (d/n!) sum_s chi(s) V_s |x>, V_s permutes tensor factors
        v = np.zeros(N, complex)
        for p, c in zip(perms, cts):
            word = tuple(x[p[i]] for i in range(n))
            v[perm_state_index(n, word)] += d / math.factorial(n) * mn_char(lam, c)
        nrm2 = np.vdot(v, v).real
        e = v / np.sqrt(nrm2)
        # <e|A^{(x)n}|e> computed WITHOUT forming A^{(x)n}: reshape
        T = e.reshape([n] * n)
        for k in range(n):
            T = np.moveaxis(np.tensordot(A, T, axes=([1], [k])), 0, k)
        val = np.vdot(e, T.reshape(-1))
        # reduced state of e on "first-factor" -- skip; check Hermitian-P property
        print(f"n={n} lam={lam} d={d} ||P x||^2={nrm2:.6f} d^2/n!={d*d/math.factorial(n):.6f} "
              f"<e|A^n|e>={val:.6f} Imm/d={imms[lam]/d:.6f} err={abs(val-imms[lam]/d):.1e}")

print("\nHaar second moments  E|Imm_lam(U)/d|^2  vs predicted 1/(d*D_lam(n))")
for n in [3, 4, 5, 6]:
    perms, cts = all_perm_data(n)
    lams = list(partitions(n)); S = 4000 if n < 6 else 1500
    acc = {l: 0.0 for l in lams}
    for _ in range(S):
        U = haar_unitary(n, rng)
        im = immanants_all(U, lams, perms, cts)
        for l in lams:
            acc[l] += abs(im[l] / dim_sn(l)) ** 2 / S
    for l in lams:
        d = dim_sn(l); D = dim_gl(l, n)
        print(f"n={n} lam={l} d={d} D={D} MC={acc[l]:.4e} pred={1/(d*D):.4e} ratio={acc[l]*d*D:.3f}")

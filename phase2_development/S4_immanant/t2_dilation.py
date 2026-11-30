"""Task 2: check that the tensor product of Halmos unitary dilations gives a block encoding of
A^{(x)n} with subnormalisation 1, and that a Hadamard test on |e_lam>|0^n> returns Imm/d.
Also check the Fourier-side preparation: |chi_lam> = n!^{-1/2} sum_s chi(s)|s> has norm 1 and
<chi_lam|chi_mu> = delta (orthonormal 'character states')."""
import math, numpy as np
from scipy.linalg import sqrtm
from snlib import *

rng = np.random.default_rng(5)
n = 3
A = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n)); A /= 1.05 * np.linalg.norm(A, 2)
I = np.eye(n)
UA = np.block([[A, sqrtm(I - A @ A.conj().T)], [sqrtm(I - A.conj().T @ A), -A.conj().T]])
print("dilation unitary err:", np.abs(UA @ UA.conj().T - np.eye(2 * n)).max())
perms, cts = all_perm_data(n)
for lam in partitions(n):
    # |e> in (C^n)^{(x)n}, embed each factor in C^{2n} (ancilla flag = upper block)
    e = np.zeros([2 * n] * n, complex)
    for p, c in zip(perms, cts):
        e[tuple(p)] += mn_char(lam, c) / math.sqrt(math.factorial(n))
    T = e.copy()
    for k in range(n):
        T = np.moveaxis(np.tensordot(UA, T, axes=([1], [k])), 0, k)
    amp = np.vdot(e.reshape(-1), T.reshape(-1))
    # Hadamard test: P(0) = (1+Re amp)/2
    print(f"lam={lam} norm(e)={np.linalg.norm(e):.6f}  <e,0|U_A^n|e,0>={amp:.6f}  Imm/d={immanant(A, lam)/dim_sn(lam):.6f}")
G = np.array([[sum(mn_char(l, c) * mn_char(m, c) for c in cts) / math.factorial(n) for m in partitions(n)] for l in partitions(n)])
print("Gram of character states:\n", G)

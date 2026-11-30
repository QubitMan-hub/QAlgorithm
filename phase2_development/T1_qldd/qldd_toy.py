"""QLDD toy: certified lower bound on E0 for the 2D Heisenberg model via
Lagrangian dual decomposition over overlapping clusters (exact cluster solver here,
standing in for the quantum QPE+RDM oracle).

g(T) = sum_k lambda_min(H_k + sum_e s_ke T_e) <= E0  for all T (counterterms cancel).
Supergradient wrt coefficient of Pauli P on overlap e: <P>_{k} - <P>_{k'}.
"""
import numpy as np, itertools, scipy.sparse as sp, scipy.sparse.linalg as sla
from scipy.optimize import minimize
X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1., -1]).astype(complex); I2 = np.eye(2)
PAULI = [X, Y, Z]

def op_on(n, ops):  # ops: dict site->2x2, sparse kron
    m = sp.identity(1, format='csr', dtype=complex)
    for i in range(n):
        m = sp.kron(m, sp.csr_matrix(ops.get(i, I2)), format='csr')
    return m

def lattice(Lx, Ly):
    sites = [(x, y) for y in range(Ly) for x in range(Lx)]
    idx = {s: i for i, s in enumerate(sites)}
    bonds = []
    for (x, y) in sites:
        if x + 1 < Lx: bonds.append((idx[(x, y)], idx[(x + 1, y)]))
        if y + 1 < Ly: bonds.append((idx[(x, y)], idx[(x, y + 1)]))
    return sites, idx, bonds

def heis(n, bonds, w=None):
    H = sp.csr_matrix((2**n, 2**n), dtype=complex)
    for b, (i, j) in enumerate(bonds):
        c = 1.0 if w is None else w[b]
        for P in PAULI: H = H + c * op_on(n, {i: P, j: P})
    return H

def run(Lx, Ly, cw, ch, terms='2local'):
    sites, idx, bonds = lattice(Lx, Ly); n = len(sites)
    E0 = sla.eigsh(heis(n, bonds), k=1, which='SA')[0][0]
    # clusters: all cw x ch blocks
    clusters = []
    for y0 in range(Ly - ch + 1):
        for x0 in range(Lx - cw + 1):
            clusters.append([idx[(x, y)] for y in range(y0, y0 + ch) for x in range(x0, x0 + cw)])
    cover = {b: [k for k, C in enumerate(clusters) if b[0] in C and b[1] in C] for b in bonds}
    assert all(cover[b] for b in bonds), "bond not covered"
    # local hamiltonians with uniform bond split (Anderson)
    loc = []
    for C in clusters:
        m = {g: l for l, g in enumerate(C)}
        cb = [(m[i], m[j]) for (i, j) in bonds if i in m and j in m]
        w = [1.0 / len(cover[(C[a], C[b])]) for (a, b) in cb]
        loc.append((C, m, heis(len(C), cb, w).toarray()))
    # counterterm generators on each overlapping pair: Pauli strings (1- and 2-local on overlap NN bonds)
    gens = []  # (k, k2, local op in k coords, local op in k2 coords)
    for k, k2 in itertools.combinations(range(len(clusters)), 2):
        O = sorted(set(clusters[k]) & set(clusters[k2]))
        if not O: continue
        mk, mk2 = loc[k][1], loc[k2][1]
        strings = [{s: P} for s in O for P in range(3)]
        if terms == '2local':
            strings += [{i: P, j: Q} for (i, j) in bonds if i in O and j in O for P in range(3) for Q in range(3)]
        for st in strings:
            A = op_on(len(clusters[k]), {mk[s]: PAULI[p] for s, p in st.items()}).toarray()
            B = op_on(len(clusters[k2]), {mk2[s]: PAULI[p] for s, p in st.items()}).toarray()
            gens.append((k, k2, A, B))
    def g_and_grad(t):
        mats = [L[2].copy() for L in loc]
        for c, (k, k2, A, B) in zip(t, gens):
            mats[k] += c * A; mats[k2] -= c * B
        val, grad, vecs = 0.0, np.zeros(len(t)), []
        for M in mats:
            w, v = np.linalg.eigh(M); val += w[0]; vecs.append(v[:, 0])
        for i, (k, k2, A, B) in enumerate(gens):
            grad[i] = np.real(vecs[k].conj() @ A @ vecs[k]) - np.real(vecs[k2].conj() @ B @ vecs[k2])
        return val, grad
    g0, _ = g_and_grad(np.zeros(len(gens)))
    res = minimize(lambda t: tuple(-x for x in g_and_grad(t)), np.zeros(len(gens)), jac=True, method='L-BFGS-B', options={'maxiter': 3000})
    g1 = -res.fun
    return n, len(clusters), len(gens), E0, g0, g1

if __name__ == '__main__':
    print(f"{'lattice':>8} {'cluster':>7} {'#cl':>4} {'#params':>7} {'E0':>10} {'Anderson':>10} {'QLDD':>10} {'gap closed':>10}")
    for (Lx, Ly, cw, ch) in [(4, 4, 2, 2), (4, 4, 3, 3), (4, 4, 3, 2), (5, 4, 3, 3), (4, 4, 4, 2)]:
        n, nc, npar, E0, g0, g1 = run(Lx, Ly, cw, ch)
        print(f"{Lx}x{Ly:<6} {cw}x{ch:<5} {nc:>4} {npar:>7} {E0:10.4f} {g0:10.4f} {g1:10.4f} {100*(g1-g0)/(E0-g0):9.1f}%")

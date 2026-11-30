"""Exact statevector check of 'Coherent Occupancy Rotations' toy claim (Phase 1, idea #3).
U={0,1}, sets {0},{1},{0,1}, theta=pi/4; claim: P(|11>) = 1/2 (quantum) vs 1/4 (classical sampling)."""
import numpy as np, itertools
def run(n, sets, thetas):
    psi = np.zeros(2**n, complex); psi[0] = 1
    for S, th in zip(sets, thetas):
        mask = sum(1 << i for i in S)
        new = psi.copy()
        for b in range(2**n):
            if b & mask == 0:  # |0_S>
                b1 = b | mask
                a0, a1 = psi[b], psi[b1]
                new[b] = np.cos(th) * a0 - np.sin(th) * a1
                new[b1] = np.sin(th) * a0 + np.cos(th) * a1
        psi = new
    return psi
psi = run(2, [[0], [1], [0, 1]], [np.pi / 4] * 3)
print("amplitudes:", np.round(psi, 4), " P(11)=", round(abs(psi[3])**2, 4))
# classical analogue: each set included independently w.p. sin^2 theta if disjoint from current cover
def classical(n, sets, p):
    tot = 0
    for choice in itertools.product([0, 1], repeat=len(sets)):
        cov, prob = 0, 1.0
        for S, c in zip(sets, choice):
            mask = sum(1 << i for i in S)
            if cov & mask == 0:
                prob *= p if c else 1 - p
                if c: cov |= mask
            elif c: prob = 0; break
        if cov == 2**n - 1: tot += prob
    return tot
print("classical P(full cover):", classical(2, [[0], [1], [0, 1]], 0.5))

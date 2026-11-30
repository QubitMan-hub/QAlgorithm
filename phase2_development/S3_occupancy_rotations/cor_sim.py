"""Exact simulation of Coherent Occupancy Rotations (COR) vs fair baselines.

State space: 2^n occupancy patterns of universe U (n elements).
COR step for set S (bitmask s) with angle t:
   b & s == 0  :  |b> -> cos t |b> + sin t |b|s>
   b & s == s  :  |b> -> cos t |b> - sin t |b^s>     (annihilation branch)
   otherwise   :  identity
Baselines
  CL  : classical sequential sampler, same order, includes S w.p. sin^2 t if S disjoint from current cover.
        P_cl = Pr[final cover == U].  A history-register quantum version (QTG-style) prepares
        sum_h sqrt(Pr(h))|h>|cover(h)>, so its success probability is exactly P_cl.
  NR  : 'no-removal ideal' = (sum over exact-cover histories of sqrt(prob))^2 (what COR would give
        if annihilation branches were absent).
Cost of amplitude amplification ~ 1/sqrt(P); gain of COR over QTG-Grover = sqrt(P_q / P_cl).
"""
import numpy as np

def cor_state(n, masks, thetas):
    psi = np.zeros(1 << n); psi[0] = 1.0
    idx = np.arange(1 << n)
    for s, t in zip(masks, thetas):
        c, si = np.cos(t), np.sin(t)
        lo = idx[(idx & s) == 0]          # empty on S
        hi = lo | s                       # full on S
        a0, a1 = psi[lo].copy(), psi[hi].copy()
        psi[lo] = c * a0 - si * a1
        psi[hi] = si * a0 + c * a1
    return psi

def classical_dist(n, masks, thetas):
    p = np.zeros(1 << n); p[0] = 1.0
    idx = np.arange(1 << n)
    for s, t in zip(masks, thetas):
        q = np.sin(t) ** 2
        lo = idx[(idx & s) == 0]; hi = lo | s
        moved = p[lo] * q
        p[lo] -= moved
        p[hi] += moved
    return p

def exact_covers(n, masks):
    """enumerate exact covers (as sorted index tuples) by DFS on lowest uncovered element"""
    full = (1 << n) - 1
    by_elem = [[j for j, s in enumerate(masks) if s >> e & 1] for e in range(n)]
    out = []
    def rec(cov, chosen):
        if cov == full:
            out.append(tuple(sorted(chosen))); return
        e = next(i for i in range(n) if not cov >> i & 1)
        for j in by_elem[e]:
            if masks[j] & cov == 0:
                rec(cov | masks[j], chosen + [j])
    rec(0, [])
    return out

def no_removal_ideal(n, masks, thetas, covers):
    """amplitude of exact-cover history C in the classical sampler = sqrt(Pr_cl(C))"""
    amp = 0.0
    for C in covers:
        Cs = set(C); cov = 0; pr = 1.0
        for j, (s, t) in enumerate(zip(masks, thetas)):
            if s & cov == 0:
                if j in Cs: pr *= np.sin(t) ** 2; cov |= s
                else: pr *= np.cos(t) ** 2
        amp += np.sqrt(pr)
    return amp ** 2

def random_instance(n, m, k_range, n_planted, rng):
    """m random sets of size in k_range plus n_planted planted exact covers (random partitions)."""
    sets = set()
    for _ in range(n_planted):
        perm = rng.permutation(n); i = 0
        while i < n:
            k = rng.integers(k_range[0], k_range[1] + 1)
            sets.add(int(sum(1 << int(e) for e in perm[i:i + k]))); i += k
    while len(sets) < m:
        k = rng.integers(k_range[0], k_range[1] + 1)
        sets.add(int(sum(1 << int(e) for e in rng.choice(n, k, replace=False))))
    masks = list(sets); rng.shuffle(masks)
    return masks

if __name__ == "__main__":
    import sys
    rng = np.random.default_rng(7)
    full_fn = lambda n: (1 << n) - 1
    print("toy U={0,1}, sets {0},{1},{0,1}, theta=pi/4:")
    m = [1, 2, 3]; th = [np.pi / 4] * 3
    print("  P_q =", round(cor_state(2, m, th)[3] ** 2, 4), " P_cl =", classical_dist(2, m, th)[3])
    print()
    print(f"{'n':>3} {'m':>4} {'#EC':>6} {'theta*':>7} {'P_q':>10} {'P_NR':>10} {'P_cl':>10} {'sqrt(Pq/Pcl)':>12} {'sqrt(#EC)':>9}")
    for n, m_, kr, npl in [(10, 30, (2, 3), 3), (12, 40, (2, 4), 4), (14, 60, (2, 4), 6), (16, 80, (2, 4), 8), (16, 120, (2, 3), 12), (18, 120, (2, 4), 10)]:
        for trial in range(2):
            masks = random_instance(n, m_, kr, npl, rng)
            covers = exact_covers(n, masks)
            best = None
            for t in np.linspace(0.05, np.pi / 2 - 0.05, 40):
                th = [t] * len(masks)
                pq = cor_state(n, masks, th)[full_fn(n)] ** 2
                if best is None or pq > best[1]: best = (t, pq)
            t = best[0]; th = [t] * len(masks)
            pq = best[1]
            pcl_best = max(classical_dist(n, masks, [tt] * len(masks))[full_fn(n)] for tt in np.linspace(0.05, np.pi / 2 - 0.05, 40))
            pnr = no_removal_ideal(n, masks, th, covers)
            print(f"{n:>3} {len(masks):>4} {len(covers):>6} {t:7.3f} {pq:10.3e} {pnr:10.3e} {pcl_best:10.3e} {np.sqrt(pq / pcl_best):12.3f} {np.sqrt(len(covers)):9.2f}")

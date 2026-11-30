"""Repair attempt: canonical (DLX-like) ordering — process sets sorted by their lowest element,
and within a block of equal min-element use per-block angles; compare to classical sampler with
the same ordering and the best per-block angle schedule found by coordinate search."""
import numpy as np
from cor_sim import cor_state, classical_dist, random_instance, exact_covers
rng = np.random.default_rng(11)
def lowbit(s): return (s & -s).bit_length() - 1
def opt(fn, n, masks, iters=2):
    blocks = sorted(set(lowbit(s) for s in masks))
    ang = {b: 0.4 for b in blocks}
    grid = np.linspace(0.02, np.pi / 2 - 0.02, 16)
    full = (1 << n) - 1
    for _ in range(iters):
        for b in blocks:
            best = None
            for t in grid:
                ang[b] = t
                v = fn(n, masks, [ang[lowbit(s)] for s in masks])[full]
                v = v ** 2 if fn is cor_state else v
                if best is None or v > best[1]: best = (t, v)
            ang[b] = best[0]
    th = [ang[lowbit(s)] for s in masks]
    v = fn(n, masks, th)[full]
    return v ** 2 if fn is cor_state else v
print(f"{'n':>3} {'m':>4} {'#EC':>6} {'P_q(canon,opt)':>15} {'P_cl(canon,opt)':>16} {'sqrt ratio':>10}")
for n, m_, kr, npl in [(10, 30, (2, 3), 3), (12, 40, (2, 4), 4), (14, 60, (2, 4), 6)]:
    for _ in range(2):
        masks = sorted(random_instance(n, m_, kr, npl, rng), key=lambda s: (lowbit(s), s))
        ec = len(exact_covers(n, masks))
        pq = opt(cor_state, n, masks); pc = opt(classical_dist, n, masks)
        print(f"{n:>3} {len(masks):>4} {ec:>6} {pq:15.3e} {pc:16.3e} {np.sqrt(pq / pc):10.3f}")

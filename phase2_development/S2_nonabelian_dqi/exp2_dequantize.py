"""Exp2: exact classical sequential sampler for Pr[pi] ∝ P(f(pi))^2.
P(f)=sum_k alpha_k e_k(g)  =>  P(f)^2 = sum_K beta_K g_K   (|K|<=2ell, g_K = prod_{j in K} g_j = coset indicator)
Prefix marginal: sum_{pi: pi(0..t)=a} P(f)^2 = sum_K beta_K * ext(points(K) ∪ prefix)  -- closed form (n-k)! or 0.
Cost per sample: O(n^2 * #K * ell), #K <= sum_{k<=2ell} C(m,k)."""
import itertools, math, time
import numpy as np
from s2_lib import *

def poly_alpha(ell, rng):
    return rng.normal(size=ell + 1)

def beta_terms(m, alpha):
    ell = len(alpha) - 1
    Js = [J for k in range(ell + 1) for J in itertools.combinations(range(m), k)]
    beta = {}
    for J in Js:
        for J2 in Js:
            K = tuple(sorted(set(J) | set(J2)))
            beta[K] = beta.get(K, 0.0) + alpha[len(J)] * alpha[len(J2)]
    return beta

def make_sampler(n, C, beta):
    terms = [(sum((cons_points(C[j]) for j in K), []), b) for K, b in beta.items() if abs(b) > 1e-15]
    def weight(prefix):
        return sum(b * n_extensions(n, pts + prefix) for pts, b in terms)
    def sample(rng):
        prefix = []; used = set()
        for i in range(n):
            cand = [a for a in range(n) if a not in used]
            w = np.array([weight(prefix + [(i, a)]) for a in cand])
            w = np.maximum(w, 0)  # exact arithmetic gives >=0; clip fp noise
            a = cand[rng.choice(len(cand), p=w / w.sum())]
            prefix.append((i, a)); used.add(a)
        return tuple(x[1] for x in prefix)
    return sample, len(terms)

rng = np.random.default_rng(7)
for n, m, ell in [(5, 8, 2), (6, 9, 2), (6, 7, 3)]:
    P = perms(n); C = rand_constraints(n, m, rng, "pair")
    G1 = np.array([indicator(P, c) for c in C]); f = G1.sum(0)
    alpha = poly_alpha(ell, rng)
    Pf = sum(alpha[k] * np.array([math.comb(int(v), k) for v in f]) for k in range(ell + 1))
    target = Pf ** 2 / (Pf ** 2).sum()
    beta = beta_terms(m, alpha)
    sample, nt = make_sampler(n, C, beta)
    idx = {tuple(p): r for r, p in enumerate(P.tolist())}
    N = 4000; t0 = time.time()
    cnt = np.zeros(len(P))
    for _ in range(N): cnt[idx[sample(rng)]] += 1
    emp = cnt / N
    tv = 0.5 * np.abs(emp - target).sum()
    # TV of N iid draws from target itself, for reference
    ref = 0.5 * np.abs(rng.multinomial(N, target) / N - target).sum()
    print(f"n={n} m={m} ell={ell}: #terms={nt}, TV(sampler,target)={tv:.4f} (iid-noise ref {ref:.4f}), "
          f"E_target f={target@f:.3f}, E_sampler f={emp@f:.3f}, {1e3*(time.time()-t0)/N:.2f} ms/sample")

# scaling: sampler on n=30 (no brute force possible), timing only
n, m, ell = 25, 30, 2
C = rand_constraints(n, m, rng, "pair"); alpha = np.array([1.0, 1.0, 0.5])
beta = beta_terms(m, alpha); sample, nt = make_sampler(n, C, beta)
t0 = time.time(); s = [sample(rng) for _ in range(3)]
print(f"n={n} m={m} ell={ell}: #terms={nt}, {(time.time()-t0)/3:.1f} s/sample (pure python, unoptimized)")

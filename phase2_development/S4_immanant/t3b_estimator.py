"""Task 3b: run the classical Jacobi-Trudi + Gurvits estimator and check against exact immanants;
also tabulate F_JT for large shapes (squares, staircases, two-row, bounded-row)."""
import itertools, math, numpy as np
from snlib import *
from t3_dequant import jt_F, multinom

rng = np.random.default_rng(7)


def jt_terms(lam):
    l = len(lam); terms = []
    for w in itertools.permutations(range(l)):
        comp = [lam[i] - i + w[i] for i in range(l)]
        if min(comp) < 0:
            continue
        sgn = round(np.linalg.det(np.eye(l)[list(w)]))
        terms.append((sgn, comp, multinom(comp)))
    return terms


def classical_estimate(A, lam, samples, dual=False):
    """dual=False: chi = sum_w sgn psi^{h}, blocks -> per (Gurvits).
       dual=True : use conj(lam), chi_lam = sum sgn Ind(sgn) , blocks -> det (exact)."""
    n = A.shape[0]; d = dim_sn(lam)
    terms = jt_terms(conj(lam) if dual else lam)
    wts = np.array([t[2] for t in terms], float); F = wts.sum() / d
    p = wts / wts.sum(); out = np.empty(samples, complex)
    for s in range(samples):
        sgn, comp, _ = terms[rng.choice(len(terms), p=p)]
        perm = rng.permutation(n); val = 1.0 + 0j; pos = 0
        for b in comp:
            B = perm[pos:pos + b]; pos += b
            if b == 0:
                continue
            Ab = A[np.ix_(B, B)]
            if dual:
                val *= np.linalg.det(Ab)
            else:
                y = rng.choice([-1.0, 1.0], size=b)
                val *= np.prod(Ab @ y) * np.prod(y)  # Gurvits, |.|<=1
        out[s] = sgn * F * val
    return out.mean(), F, np.abs(out).max()


if __name__ == "__main__":
    n = 7
    A = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
    A = A / np.linalg.norm(A, 2)
    A2 = 0.5 * np.eye(n) + 0.5 * A  # contraction with larger immanants
    for M, name in [(A, "random contraction"), (A2, "(I+A)/2")]:
        ex = immanants_all(M, list(partitions(n)))
        for lam, dual in [((4, 3), False), ((5, 1, 1), False), ((3, 3, 1), False), ((2, 2, 2, 1), True), ((3, 1, 1, 1, 1), True)]:
            est, F, mx = classical_estimate(M, lam, 200000, dual)
            print(f"{name:20s} lam={lam} dual={dual} F={F:.2f} max|sample|={mx:.2f} "
                  f"exact Imm/d={ex[lam]/dim_sn(lam):.4f} est={est:.4f} (2-sigma ~ {2*F/np.sqrt(200000):.4f})")

    print("\nF_JT for families (log10 shown); min over h/e versions")
    for m in range(2, 9):
        sq = (m,) * m
        print(f"square {m}x{m} n={m*m}: F={jt_F(sq):.4e}  ln F / sqrt(n)={math.log(jt_F(sq))/m:.3f}")
    for m in range(3, 10):
        st = tuple(range(m, 0, -1)); Fst = min(jt_F(st), jt_F(conj(st)))
        print(f"staircase {st[:3]}.. n={sum(st)}: F={Fst:.4e}  lnF/sqrt(n)={math.log(Fst)/math.sqrt(sum(st)):.3f}")
    for n in [10, 20, 40, 80, 160]:
        print(f"two-row worst (n/2,n/2) n={n}: F={jt_F((n//2, n//2)):.1f} (pred n+1={n+1});"
              f"  three-row (n/3)^3: F={jt_F((n//3,)*3) if n%3==0 else jt_F((n//3+1,n//3,n-2*(n//3)-1)):.1f}")
    for n in [12, 24, 48, 96]:
        k = n // 4
        print(f"four equal rows n={n}: F={jt_F((k,)*4):.1f}")

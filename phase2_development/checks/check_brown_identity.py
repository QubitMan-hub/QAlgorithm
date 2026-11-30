"""Numerically verify the Hermitized Brown-measure identity claimed in Phase 1:
mu_delta(z) = (delta^2/(pi N)) Tr[(B B^+ + d^2)^-1 (B^+ B + d^2)^-1],  B = A - z
against (1/4pi) Laplacian_z of (1/N) log det(B^+ B + d^2) (finite differences)."""
import numpy as np
rng = np.random.default_rng(1)
N = 40
A = np.triu(rng.normal(size=(N, N)), 1) * 0.6 + np.diag(rng.normal(size=N) + 1j * rng.normal(size=N))  # strongly non-normal
d = 0.3
I = np.eye(N)
def logpot(z):
    B = A - z * I
    return np.linalg.slogdet(B.conj().T @ B + d**2 * I)[1].real / N
def mu_formula(z):
    B = A - z * I
    R1 = np.linalg.inv(B @ B.conj().T + d**2 * I)
    R2 = np.linalg.inv(B.conj().T @ B + d**2 * I)
    return (d**2 / (np.pi * N)) * np.trace(R1 @ R2).real
h = 1e-3
for z in [0.1 + 0.2j, 1.0 - 0.5j, -0.7 + 1.1j, 2.5 + 0j]:
    lap = (logpot(z + h) + logpot(z - h) + logpot(z + 1j * h) + logpot(z - 1j * h) - 4 * logpot(z)) / h**2
    print(f"z={z}: formula={mu_formula(z):.6f}  laplacian/(4pi)={lap / (4 * np.pi):.6f}")
# total mass over a large box should be ~1
xs = np.linspace(-5, 5, 161); dx = xs[1] - xs[0]
mass = sum(mu_formula(x + 1j * y) for x in xs for y in xs) * dx * dx
print("total mass on [-5,5]^2:", round(mass, 4))

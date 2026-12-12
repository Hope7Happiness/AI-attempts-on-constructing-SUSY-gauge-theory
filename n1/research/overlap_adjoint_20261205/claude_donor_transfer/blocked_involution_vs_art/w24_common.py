"""W24 scratch (Issue #305, adjoint_overlap, C15 row painter). Not committed.
Shared free-field objects. Route conventions (verify_overlap.py / W16 / W22): donor gammas, chir=diag(1,1,-1,-1),
H0(p) = -1 + sum(1-cos p) + i sum gamma_mu sin p_mu, H = chir H0, operator K = sum_z k(z) T^z, T^z symbol e^{i p.z},
k(z) = N^-4 sum_p k(p) e^{-i p.z}.
"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "2")
import itertools
import numpy as np

i_ = 1j
GAMMA = [np.array(g, complex) for g in (
    [[0, 0, 0, -i_], [0, 0, -i_, 0], [0, i_, 0, 0], [i_, 0, 0, 0]],
    [[0, 0, 0, -1], [0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]],
    [[0, 0, -i_, 0], [0, 0, 0, i_], [i_, 0, 0, 0], [0, -i_, 0, 0]],
    [[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]])]
CHIR = np.diag([1, 1, -1, -1]).astype(complex)
I4 = np.eye(4, dtype=complex)
PM = [(I4 - G) / 2 for G in GAMMA]   # P^-_mu
PP = [(I4 + G) / 2 for G in GAMMA]   # P^+_mu
# hop coefficients of H = chir H0 = sum_z h(z) T^z : h(+e_mu) = -chir P^-_mu, h(-e_mu) = -chir P^+_mu, h(0) = 3 chir
HOP = []
for mu in range(4):
    HOP.append((mu, +1, -CHIR @ PM[mu]))
    HOP.append((mu, -1, -CHIR @ PP[mu]))


def grid(N, anti=False):
    n = np.arange(N)
    p1 = 2 * np.pi * (n + (0.5 if anti else 0.0)) / N
    return np.meshgrid(p1, p1, p1, p1, indexing="ij")


def symbol_parts(P):
    a = 3.0 - sum(np.cos(p) for p in P)            # a(p) = -1 + sum(1-cos)
    s = [np.sin(p) for p in P]
    rho2 = a * a + sum(x * x for x in s)
    return a, s, rho2


def zcoords(N):
    z1 = np.arange(N)
    z1 = np.where(z1 > N // 2, z1 - N, z1)          # centred lift, -N/2 < z <= N/2
    Z = np.meshgrid(z1, z1, z1, z1, indexing="ij")
    return [np.abs(z) for z in Z]


def ifft_kernel(fp, N):
    """k(z) = N^-4 sum_p k(p) e^{-ip z} (numpy fftn convention)."""
    return np.fft.fftn(fp) / N ** 4


def opnorm4(M):
    """spectral norms of stacked 4x4 matrices (..., 4, 4)."""
    H = np.conj(np.swapaxes(M, -1, -2)) @ M
    w = np.linalg.eigvalsh(H)
    return np.sqrt(np.maximum(w[..., -1], 0.0))


def assemble(c_id, c_chir, c_chirgam):
    """M = c_id*1 + c_chir*chir + sum_mu c_chirgam[mu]*(chir gamma_mu); inputs flat arrays (n,)."""
    M = c_id[:, None, None] * I4 + c_chir[:, None, None] * CHIR
    for mu in range(4):
        M = M + c_chirgam[mu][:, None, None] * (CHIR @ GAMMA[mu])
    return M

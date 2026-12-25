"""Finite checks for overlap_window_height_dec25.md (floating point, seeded)."""
import numpy as np

# Accelerate on macOS raises spurious floating-point flags inside matmul.
np.seterr(all="ignore")

rng = np.random.default_rng(20261225)
TOL = 1e-8
count = {}


def ok(name, condition):
    if not condition:
        raise SystemExit(f"FAIL {name}")
    count[name] = count.get(name, 0) + 1


def nuclear(x):
    return np.linalg.svd(x, compute_uv=False).sum()


def chi(v):
    """C^1 cutoff, one below 1 and zero above 2."""
    z = np.clip(v - 1.0, 0.0, 1.0)
    return 1.0 - z * z * (3.0 - 2.0 * z)


def dchi(v):
    z = np.clip(v - 1.0, 0.0, 1.0)
    return -6.0 * z * (1.0 - z)


grid = np.geomspace(1e-6, 1e6, 200001)
M = np.max(np.abs(chi(grid)) + np.abs(grid * dchi(grid)))

for trial in range(24):
    n = 24
    q = 10.0 ** rng.uniform(-3, -1)
    ratio = 10.0 ** rng.uniform(0.5, 1.5)          # a/q_N
    a = q * ratio
    # heights spread around and below q, plus generic ones
    c = np.concatenate([q * 10.0 ** rng.uniform(-2, 2, n // 2),
                        rng.uniform(0.05, 0.95, n // 2)]).clip(max=0.95)
    theta = 2 * np.arccos(c) * rng.choice([-1, 1], n)
    z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    u, _ = np.linalg.qr(z)
    v = u @ np.diag(np.exp(1j * theta)) @ u.conj().T
    one = np.eye(n)
    d = (one + v) / 2
    k = np.linalg.inv(d) - one
    r = 1j * q * k
    ok("finite", bool(np.isfinite(r).all()))
    scale = np.linalg.norm(r)

    # (1): Hermitian R, heights and the mass identity
    ok("hermitian", np.linalg.norm(r - r.conj().T) < TOL * scale)
    t = (1j * q * (1 / ((1 + np.exp(1j * theta)) / 2) - 1)).real
    ok("height", np.allclose(np.abs(t), q * np.sqrt(1 - c * c) / c))
    for mu in (0.3, 2.0, 11.0):
        dm = mu * q * one + (1 - mu * q) * d
        ok("mass identity",
           np.linalg.norm(dm - d @ (one - 1j * mu * r)) < TOL * (1 + mu * scale))

    # (5): Lipschitz constant and commutator inequality in several units
    phi = np.diag(np.exp(2j * np.pi * rng.uniform(size=n)))
    com = np.linalg.norm(phi @ r - r @ phi)
    for unit in (q, a, 0.01 * q, 50 * a):
        x = np.linspace(-20, 20, 40001) * max(1.0, q / unit)
        f = x * chi(q / (unit * np.sqrt(x * x + q * q)))
        ok("derivative", np.max(np.abs(np.diff(f) / np.diff(x))) <= M + 1e-6)
        ft = t * chi(q / (unit * np.sqrt(t * t + q * q)))
        fr = u @ np.diag(ft) @ u.conj().T
        ok("commutator",
           np.linalg.norm(phi @ fr - fr @ phi) <= M * com * (1 + TOL))

    # (3) before averaging: sum_{c<=u}|A_c|_1 <= u |B D^{-1}|_2^2,
    # for A_c, G_c and A_c+G_c with multipliers of modulus <= 1
    b = rng.normal(size=(7, n)) + 0j
    left = b @ u
    # the second leg has the same height norms, as for B E_c and its transpose
    legs = np.linalg.norm(left, axis=0)
    right = left.conj().T
    weight = np.sum(legs ** 2 / c ** 2)
    for delta in (0.03, 0.3, 3.0, 30.0):
        cut = delta * q
        idx = np.where(c <= cut)[0]
        for kind in ("A", "G", "A+G"):
            tot = 0.0
            for j in idx:
                kj = (2 / (1 + np.exp(1j * theta[j]))) - 1
                mult = {"A": kj, "G": 1.0, "A+G": kj + 1}[kind]
                phase = rng.uniform() * np.exp(2j * np.pi * rng.uniform())
                tot += nuclear(phase * mult * np.outer(left[:, j], right[j]))
            ok("low trace", tot <= cut * weight * (1 + TOL))

# Section 1: with a/q_N = (1+N)/C the inclusion holds exactly from the onset.
C = 7
for num, T in ((1, 5), (1, 50), (3, 2)):     # delta = num/10
    first = next(N for N in range(10 ** 5)
                 if 10 * T * C <= num * (1 + N))    # T q_N <= delta a
    ok("onset", (1 + first) * num >= 10 * C * T > first * num)

# One-height models with q_N |B D^{-1}|^2 = 1: what that budget cannot imply.
reject = 0
for ratio in (10.0, 100.0, 1000.0):          # a/q_N growing
    q, delta = 1e-4, 1e-2
    a = q * ratio
    height = delta * a                      # inside the c/a window
    mass = height ** 2 / q                  # |B E_c|_2^2
    value = mass / height                   # |A_c+G_c|_1 = height/q
    ok("exact loss", np.isclose(value, delta * ratio))
    reject += value > delta * (1 + TOL)     # fixed c/a window not <= delta
    low = delta * q
    reject += (low ** 2 / q) / low > delta ** 2 * (1 + TOL)   # no square law
ok("negative controls", reject == 6)

print("PASS", dict(sorted(count.items())))

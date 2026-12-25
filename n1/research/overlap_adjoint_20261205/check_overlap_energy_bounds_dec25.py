"""Finite checks for overlap_energy_bounds_dec25.md.

Sizes in the recursion of Proposition 1, spin matrices of the reflection, and finite matrix models with one Hamiltonian.
No bound of the packets, no limit and no interacting overlap integral is tested.
"""
import itertools
import math

import numpy as np

SIGMA = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
ZERO, ONE = np.zeros((2, 2)), np.eye(2)
GAMMA = [np.block([[ZERO, 1j * s], [-1j * s, ZERO]]) for s in SIGMA]
GAMMA.append(np.block([[ZERO, ONE], [ONE, ZERO]]).astype(complex))
CHIR = np.diag([1.0, 1, -1, -1]).astype(complex)
EPS = np.array([[0.0, 1], [-1, 0]])
CHARGE = -np.block([[EPS, ZERO], [ZERO, EPS]]).astype(complex) @ CHIR
SIGN = np.array([1.0, 1, 1, -1])


def fail_unless(ok, *what):
    if not ok:
        raise AssertionError(*what)


# ---------------------------------------------------------------- Proposition 1
def cell_cost(q, shift, block=3.0, delta=0.05, x0=1e4, step=40.0, c1=0.05, power=2.0):
    """Logarithms of all sizes for cells of side a_q that are observed at the level q + shift.

    Returns log(1/a_q), the logarithm of the cost of a cell, and whether the recursion (3) closes.
    """
    lb = math.log(block)

    def running(s):
        x = x0 + s * step
        log_s = math.log(math.log(x)) ** 2                                 # log S
        return x, power * log_s, 0.1 * math.log(x)                         # x_s, log p_s, log b_s

    log_pq, log_bq = running(q)[1:]
    log_p = lambda s: log_pq + delta * (s - q) * lb
    log_e = lambda s: math.log(c1) + 0.95 * (s - q) * lb - log_bq          # the exponent E_s is exp of this
    k0 = 0
    while math.exp(log_e(q + k0)) < 12 * log_pq + 12 * k0 * lb:
        k0 += 1
    log_r = -(4 * k0 * lb + 12 * log_pq)
    radius = lambda s: log_r - 4 * delta * max(s - q - k0, 0) * lb
    log_g = lambda s: radius(s) + log_pq + delta * (s - q) * lb
    level, log_h, closes = q + k0 + 12, -math.inf, True
    while level > q + shift:
        level -= 1
        total = np.logaddexp(log_g(level + 1), log_h)
        closes &= log_p(level) + total < math.log(0.5)
        gain = 8 * delta * lb - 4 * math.exp(log_e(level)) if level >= q + k0 else 0.0
        log_h = gain + np.logaddexp(math.log(3) + lb + log_h, log_p(level) + 2 * total)
        if level >= q + k0:
            closes &= log_h <= log_r - math.exp(log_e(level))
    closes &= log_h <= log_r
    volume = block ** (4 * shift)
    return q * lb, -log_r + (1 + running(q + shift)[0]) * volume, closes, k0


def check_radii(block=3.0, delta=0.05):
    """For the scalars: half of the exponent pays the return to the constant radius, for each number of labels."""
    lb = math.log(block)
    for q_cost in (5.0, 50.0, 500.0):                                      # E_s at the first level with a gain
        for steps in range(60):
            exponent = q_cost * block ** (0.95 * steps)
            for n in (2, 3, 10, 10**4, 10**8):
                fail_unless(4 * delta * n * steps * lb <= 2 * (n - 1) * exponent, "radii", steps, n)
    # after the supremum the gain is that of n = 2, and it does not pay for many labels
    fail_unless(4 * delta * 10**8 * lb > 2 * 500.0, "the order of the two steps matters")


def check_cells():
    """At the level q the cost is a power of 1/a_q. At q + K_0 it is not, because K_0 grows."""
    ratios, late = [], []
    for q in (10, 100, 1000, 10**4, 10**6, 10**9):
        length, cost, closes, k0 = cell_cost(q, 0)
        fail_unless(closes, "the recursion closes", q)
        ratios.append((cost - 1e4) / length)
        late.append((cell_cost(q, k0)[1] / length, k0))
    fail_unless(max(ratios) < 3 * 40 / math.log(3) + 300 and ratios[-1] < 1.01 * 40 / math.log(3), "a power", ratios)
    fail_unless(late[-1][1] > late[3][1] and late[-1][0] > 50 * late[3][0], "not a power", late)
    return ratios[-1], [k for _, k in late]


# ---------------------------------------------------------------- one Hamiltonian
class Model:
    """An operator phi that is not bounded, with |phi_ij| <= (1 + E)^p, on a truncated oscillator."""

    def __init__(self, rng, size=60, p=1.0):
        self.energy = np.concatenate([[0.0], np.sort(rng.uniform(0.2, 25, size - 1))])
        noise = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
        band = np.exp(-0.5 * np.abs(self.energy[:, None] - self.energy[None, :]))
        weight = np.sqrt((1 + self.energy[:, None]) * (1 + self.energy[None, :])) ** p
        self.phi = noise * band * weight / 5

    def heat(self, t):
        return np.diag(np.exp(-t * self.energy))

    def slab(self, chi, side, count=4000):
        """The operator (5): the integral of chi(t) exp(-t H) phi exp(-(side - t) H)."""
        t = (np.arange(count) + 0.5) * side / count
        e = self.energy
        left, right = np.exp(-np.outer(t, e)), np.exp(-np.outer(side - t, e))
        return self.phi * np.einsum("t,ti,tj->ij", chi(t), left, right) * side / count


def bump(t, a, b):
    """A smooth complex function with support [a, b] that is not symmetric."""
    u = np.clip((np.asarray(t, float) - a) / (b - a), 1e-9, 1 - 1e-9)
    return np.exp(4 - 1 / u - 1 / (1 - u)) * (1 + 1.5 * u + 0.8j * u * u)


def norm(m):
    fail_unless(np.all(np.isfinite(m)), "finite")
    return np.linalg.norm(m, 2)


def check_moments(rng):
    """Proof of Theorem 1: the numbers c_m, their convexity, and the bound from their growth."""
    for _ in range(5):
        model, side = Model(rng, size=25), 0.5
        a = model.slab(lambda t: bump(t, side / 8, 7 * side / 8), side)
        star = lambda t: bump(side - t, side / 8, 7 * side / 8).conj()
        other = Model.__new__(Model)
        other.energy, other.phi = model.energy, model.phi.conj().T
        fail_unless(np.allclose(other.slab(star, side), a.conj().T), "(7)")
        b = a.conj().T @ a
        b /= norm(b)
        psi = rng.normal(size=25) + 1j * rng.normal(size=25)
        c = [np.vdot(psi, np.linalg.matrix_power(b, m) @ psi).real for m in range(0, 400)]
        fail_unless(all(c[m] ** 2 <= c[m - 1] * c[m + 1] * (1 + 1e-9) for m in range(1, 60)), "convexity")
        fail_unless(all(c[1] <= c[0] ** (1 - 1 / m) * c[m] ** (1 / m) * (1 + 1e-9) for m in range(1, 400)), "(8)")
        fail_unless(abs((c[399] / c[0]) ** (1 / 399) - 1) < 0.05, "the rate is the norm")


def check_sharp_time(rng):
    """(12) and (13): the field at one time from smooth profiles."""
    side, t0, k = 1.0, 0.5, 7
    grid = np.polynomial.legendre.leggauss(400)
    t = 0.5 * side * (grid[0] + 1)
    w = 0.5 * side * grid[1]
    # eta = 1 near t0, written as a polynomial step on both sides, so that all derivatives are exact.
    order = 7
    base = np.polynomial.Polynomial([0, 1]) ** order * np.polynomial.Polynomial([1, -1]) ** order
    rise = base.integ()
    rise = rise / rise(1.0)

    def eta(x, i):
        """The derivative of order i of a function that is one on [0.35, 0.65] and zero outside [1/8, 7/8]."""
        lo, hi, out = 0.125, 0.35, np.zeros_like(x)
        for sign, y in ((1, x), (-1, side - x)):
            inside = (y > lo) & (y < hi)
            out[inside] += sign**i * rise.deriv(i)((y[inside] - lo) / (hi - lo)) / (hi - lo) ** i if i else \
                rise((y[inside] - lo) / (hi - lo))
        if i == 0:
            out[(x >= hi) & (x <= side - hi)] = 1.0
        return out

    ramp = lambda x, j: np.where(x > t0, (x - t0) ** (k - 1 - j) / math.factorial(k - 1 - j), 0.0) if j < k else 0 * x
    # integrate on the intervals where all functions are polynomials
    cuts = [0.125, 0.35, 0.5, 0.65, 0.875]
    x = np.concatenate([(b - a) * t + a for a, b in zip(cuts, cuts[1:])])
    v = np.concatenate([(b - a) * w for a, b in zip(cuts, cuts[1:])])
    chi1 = eta(x, 0) * ramp(x, 0)
    chi0 = -sum(math.comb(k, i) * eta(x, i) * ramp(x, k - i) for i in range(1, k + 1))
    for lam in (-6.0, -1.0, 0.0, 2.0, 7.0):
        value = np.sum(v * (chi1 * (-lam) ** k + chi0) * np.exp(lam * x))
        fail_unless(abs(value - math.exp(lam * t0)) < 1e-6 * math.exp(abs(lam)), "(13)", lam, value)
    model = Model(rng, size=20)
    e = model.energy
    operator = lambda chi: model.phi * np.einsum("t,ti,tj->ij", v * chi, np.exp(-np.outer(side + x, e)),
                                                 np.exp(-np.outer(2 * side - x, e)))
    v1, v0 = operator(chi1), operator(chi0)
    total = v0 + sum(math.comb(k, i) * (-1) ** (k - i) * np.diag(e**i) @ v1 @ np.diag(e ** (k - i)) for i in range(k + 1))
    exact = model.heat(1.5 * side) @ model.phi @ model.heat(1.5 * side)
    scale = np.exp(-side * np.add.outer(e, e) - side * np.minimum.outer(e, e)) * np.abs(model.phi)
    fail_unless(np.all(np.abs(total - exact) < 1e-5 * scale), "the field at one time", np.max(np.abs(total - exact) / scale))


def check_domain(rng):
    """Corollary 1 and Theorem 3 with p = 1: energy bounds, commutator, covariance, adjoint."""
    worst = []
    for _ in range(3):
        model = Model(rng, size=50)
        e, phi, size = model.energy, model.phi, 50
        eps = np.geomspace(1e-3, 1, 25)
        exponent, m = 1, 2
        c1 = max(norm(model.heat(s) @ phi @ model.heat(s)) * s**exponent for s in eps)
        resolvent = np.diag((1 + e) ** -float(m))
        # the integral in the proof of Corollary 1, on 0 < a, b
        a = np.geomspace(1e-6, 60, 1500)
        weight = np.gradient(a) * a ** (m - 1) * np.exp(-a) * np.maximum(1, a**-float(exponent))
        c1 = max(c1, max(norm(model.heat(s) @ phi @ model.heat(t)) * min(s, t, 1) ** exponent
                         for s, t in itertools.product(np.geomspace(1e-3, 3, 12), repeat=2)))
        fail_unless(norm(resolvent @ phi @ resolvent) <= 1.05 * c1 * weight.sum() ** 2, "(14)")
        cm = norm(resolvent @ phi @ resolvent)

        def smear(h, count=3000, span=8.0):
            """(15) for a function of time; the space profile is fixed."""
            t = np.linspace(-span, span, count)
            table = np.einsum("ijt,t->ij", np.exp(1j * np.subtract.outer(e, e)[:, :, None] * t), h(t)) * (t[1] - t[0])
            return phi * table, t

        hermite = np.polynomial.hermite.Hermite([1, 0.15 + 0.1j])          # a complex profile

        def gauss(t, i=0):
            """The derivative of order i of a Gaussian times a linear function."""
            coef = np.concatenate([np.zeros(i), hermite.coef])
            return (-1) ** i * np.polynomial.hermite.hermval(t, coef) * np.exp(-t * t)

        op, t = smear(gauss)
        dop, _ = smear(lambda t: gauss(t, 1))
        middle = np.linspace(-1, 1, 5)
        fail_unless(np.allclose((gauss(middle + 1e-5) - gauss(middle - 1e-5)) / 2e-5, gauss(middle, 1)), "derivative")
        ham = np.diag(e)
        fail_unless(norm(ham @ op - op @ ham - 1j * dop) < 1e-8 * norm(op), "commutator with H")
        moved, _ = smear(lambda t: gauss(t - 0.7))
        turn = np.diag(np.exp(0.7j * e))
        fail_unless(norm(turn @ op @ turn.conj() - moved) < 1e-8 * norm(op), "covariance")
        # the identity behind (16): powers of 1 + H are moved through the field
        up = np.diag(1.0 + e)
        for n in range(1, 5):
            total = sum(math.comb(n, i) * 1j**i * smear(lambda t: gauss(t, i))[0] @ np.linalg.matrix_power(up, n - i)
                        for i in range(n + 1))
            left = np.linalg.matrix_power(up, n) @ op
            fail_unless(norm(total - left) < 1e-7 * norm(left), "powers of 1 + H", n)
        # (16) for k = 0, 1, 2, with sums of the norms of the derivatives
        sizes = [np.abs(gauss(t, i)).sum() * (t[1] - t[0]) for i in range(m + 3)]
        for k in range(3):
            power = np.diag((1.0 + e) ** k)
            left = norm(power @ op @ np.diag((1.0 + e) ** -float(k + 2 * m)))
            fail_unless(left <= 2 ** (k + m) * cm * sum(sizes[:k + m + 1]), "(16)", k)
        conjugate, _ = smear(lambda t: gauss(t).conj())
        fail_unless(np.allclose(op.conj().T, phi.conj().T * (conjugate / phi)), "adjoint")
        worst.append(cm)
    return max(worst)


# ---------------------------------------------------------------- the current
def check_current(rng):
    """(19) for one pair of states, and the reflection (21) of the two columns."""
    for _ in range(5):
        k = rng.normal(size=3)
        gap = rng.uniform(0.5, 2)                                          # energy above minus energy below
        amplitude = rng.normal(size=4) + 1j * rng.normal(size=4)           # <E'| J_mu(0) |E>, x-dependence exp(i k x)
        # exp(-t H) J_4 exp(t H) has the time factor exp(-gap t). Conservation: d_mu J_mu = 0.
        amplitude[3] = 1j * k @ amplitude[:3] / gap
        euclidean = -gap * amplitude[3] + 1j * k @ amplitude[:3]
        fail_unless(abs(euclidean) < 1e-12, "Euclidean conservation")
        real = np.append(-1j * amplitude[:3], amplitude[3])
        # exp(i H t) J exp(-i H t) has the factor exp(i gap t); d_t j^0 + d_k j^k = 0
        fail_unless(abs(1j * gap * real[3] + 1j * k @ real[:3]) < 1e-12, "conservation in real time")
    s = CHARGE @ GAMMA[3]
    fail_unless(np.allclose(s @ s.conj().T, np.eye(4)) and np.allclose(s @ CHIR, -CHIR @ s), "S is unitary and odd")
    fail_unless(np.allclose(s @ s.conj(), np.eye(4)), "the square of the reflection is one")
    for mu in range(4):
        fail_unless(np.allclose(GAMMA[mu].T @ CHARGE, -CHARGE @ GAMMA[mu]), "the convention for C")
        fail_unless(np.allclose(GAMMA[mu].conj() @ s, SIGN[mu] * s @ GAMMA[mu]), "one matrix")
    for _ in range(5):
        f = rng.normal(size=(4, 4))
        f = f - f.T
        reflected = SIGN[:, None] * SIGN[None, :] * f
        slash = lambda f: sum(f[a, b] * GAMMA[a] @ GAMMA[b] for a in range(4) for b in range(4))
        signs = set()
        for mu in range(4):
            columns = [lambda f: slash(f) @ GAMMA[mu], lambda f: sum(f[mu, n] * GAMMA[n] for n in range(4))]
            for column in columns:
                # conjugated coefficients, reflected curvature, and S on the letter
                left, right = column(reflected).conj() @ s, SIGN[mu] * s @ column(f)
                sign = np.vdot(right, left).real / np.vdot(right, right).real
                fail_unless(np.allclose(left, sign * right) and abs(abs(sign) - 1) < 1e-12, "(21)")
                signs.add(round(sign))
        fail_unless(signs == {1}, "the sign in (21) for both columns and all directions", signs)


def main():
    np.seterr(all="ignore")                      # some BLAS libraries set flags in complex products of finite numbers
    rng = np.random.default_rng(20261225)
    check_radii()
    power, delays = check_cells()
    print(f"cells: at the level q the exponent tends to {power:.1f}; the delays K_0 are {delays}")
    check_moments(rng)
    check_sharp_time(rng)
    print("bounded slabs and the field at one time")
    print(f"energy bounds on the domain: constant {check_domain(rng):.2f}")
    check_current(rng)
    print("current in real time and its reflection")
    print("PASS")


if __name__ == "__main__":
    main()

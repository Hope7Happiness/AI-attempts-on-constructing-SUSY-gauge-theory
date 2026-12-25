"""Finite checks for overlap_composite_step_dec25.md.

Counting of local fields, the readings of the stencils, the flat open ends on
linear tests, and the recursion behind (12). No estimate of the packets, no
theorem of that note and no uniform bound is tested.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product

import numpy as np

AXES = range(4)
PLANES = list(combinations(AXES, 2))
SIGMA = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]),
         np.array([[1, 0], [0, -1]], complex)]
T = [-0.5j * s for s in SIGMA]


# ---- counting ---------------------------------------------------------------

def singlets(species, statistics, order):
    """Multiplicity of the trivial representation in a symmetric (+) or
    exterior (-) power of `species` adjoint triplets, by weights."""
    letters = [(k, w) for k in range(species) for w in (-1, 0, 1)]
    words = (combinations_with_replacement if statistics > 0 else combinations)(letters, order)
    weights = Counter(sum(w for _, w in word) for word in words)
    return weights[0] - weights[1]


def singlets_mixed(first, second):
    weights = Counter(a + b for _ in range(first * second)
                      for a, b in product((-1, 0, 1), repeat=2))
    return weights[0] - weights[1]


def derivative_rank():
    """Rank of the leading derivatives of the bilinears inside the 64 fields."""
    index = {key: n for n, key in enumerate(product(AXES, AXES, AXES))}
    rows = []
    for a, b, mu in product(AXES, AXES, AXES):
        row = np.zeros(64, int)
        row[index[a, b, mu]] += 1
        row[index[b, a, mu]] -= 1          # the slots anticommute
        rows.append(row)
    return np.linalg.matrix_rank(np.array(rows))


# ---- stencils with SU(2) matrices ---------------------------------------------

def group(v):
    """exp(v.T) for real components v."""
    r = np.linalg.norm(v)
    m = sum(x * t for x, t in zip(v, T))
    return np.cos(r / 2) * np.eye(2) + (np.sinc(r / (2 * np.pi))) * m


def parts(m):
    return np.array([-2 * np.trace(t @ m).real for t in T])


def adjoint(u):
    return np.array([parts(u @ t @ u.conj().T) for t in T]).T


def step(z, mu, sign=1):
    return tuple(x + sign * (n == mu) for n, x in enumerate(z))


def leaf(link, o, a, b):
    """Path o -> +a -> +b -> back, for signed axes a and b."""
    out, z = np.eye(2, dtype=complex), o
    for mu, sign in (a, b, (a[0], -a[1]), (b[0], -b[1])):
        if sign > 0:
            out, z = out @ link(z, mu), step(z, mu)
        else:
            z = step(z, mu, -1)
            out = out @ link(z, mu).conj().T
    assert z == o
    return out


def clover(link, o, plane):
    mu, nu = plane
    corners = [((mu, 1), (nu, 1)), ((nu, 1), (mu, -1)),
               ((mu, -1), (nu, -1)), ((nu, -1), (mu, 1))]
    total = sum(u - u.conj().T for u in (leaf(link, o, a, b) for a, b in corners))
    return parts(total / 8)


def curvature_links(field, size, root, extra=None):
    """Links of size times the radial potential, plus an optional potential."""
    def link(z, mu):
        d = np.array(z) - np.array(root)
        v = size * 0.5 * np.einsum('r,rc->c', d, field[:, mu])
        return group(v if extra is None else v + extra(z, mu))
    return link


def random_curvature(rng):
    b = np.zeros((4, 4, 3))
    for m, n in PLANES:
        b[m, n] = rng.normal(size=3)
        b[n, m] = -b[m, n]
    return b


def fields_ff(link, o):
    f = [clover(link, o, p) for p in PLANES]
    return np.array([f[i] @ f[j] for i, j in combinations_with_replacement(range(6), 2)])


def check_curvature(rng):
    root, e = (2, -1, 0, 3), 1e-3
    b = random_curvature(rng)
    for k, p in enumerate(PLANES):
        value = clover(curvature_links(b, 0, root), root, p)
        slope = (clover(curvature_links(b, e, root), root, p)
                 - clover(curvature_links(b, -e, root), root, p)) / (2 * e)
        assert np.allclose(value, 0) and np.allclose(slope, b[p], atol=1e-6), (k, slope)
    want = np.array([b[p] @ b[q] for p, q in combinations_with_replacement(PLANES, 2)])
    second = fields_ff(curvature_links(b, e, root), root) / e**2
    assert np.allclose(second, want, atol=1e-5) and len(want) == 21
    # a lattice gradient in one argument of the Hessian gives zero
    phi = {}

    def gradient(z, mu):
        for y in (z, step(z, mu)):
            phi.setdefault(y, rng.normal(size=3))
        return phi[step(z, mu)] - phi[z]
    for y in product(range(-1, 6), repeat=4):
        if sum(abs(np.array(y) - np.array(root))) <= 4:
            phi[y] = rng.normal(size=3)

    def mixed(s, t):
        return fields_ff(curvature_links(b, s * e, root, lambda z, m: t * e * gradient(z, m)), root)
    hessian = (mixed(1, 1) - mixed(1, -1) - mixed(-1, 1) + mixed(-1, -1)) / (4 * e * e)
    assert np.abs(hessian).max() < 1e-4 < np.abs(want).max()
    return len(want)


def check_derivative(rng):
    """The array of K on constant and linear tests, and its covariance."""
    e = 1e-4
    origin, axes = np.zeros(4), np.eye(4)
    particle = [np.eye(4) - band(s * e * axes[nu]) for nu in AXES for s in (1, -1)]
    hole = [band(s * e * axes[nu]) for nu in AXES for s in (1, -1)]

    def test(beta, nu=None):
        """The projected constant or linear test in the band that contains beta at zero."""
        bands, unit = (particle if beta < 2 else hole), np.eye(4)[beta]
        if nu is None:
            return lambda y: unit
        moment = (bands[2 * nu] - bands[2 * nu + 1]) @ unit / (2j * e)
        assert np.allclose(moment[:2] if beta < 2 else moment[2:], 0) and moment.any()
        return lambda y: y[nu] * unit + moment

    def slot(alpha, beta, value):               # plus letters create, minus letters remove
        return value[alpha] if (alpha < 2) == (beta < 2) else 0.

    def stencil(alpha, beta, mu, first, second):
        """K on an ordered pair of tests, with the color contraction normalized to one."""
        (a, na), (b, nb) = first, second
        f, g = test(a, na), test(b, nb)
        return slot(alpha, a, f(origin)) * (slot(beta, b, g(axes[mu]))
                                            - slot(beta, b, g(-axes[mu]))) / 2
    labels = list(product(AXES, AXES, AXES))
    reading = np.array([[stencil(a, b, mu, (c, None), (d, nu)) for c, d, nu in labels]
                        for a, b, mu in labels])
    assert np.allclose(reading, np.eye(64), atol=1e-7)
    assert not any(stencil(a, b, mu, (a, nu), (b, None)) for a, b, mu in labels for nu in AXES)
    assert not any(stencil(a, b, mu, (a, None), (b, None)) for a, b, mu in labels)
    # gauge covariance of the transported difference
    g = [adjoint(group(rng.normal(size=3))) for _ in range(9)]
    u = [adjoint(group(rng.normal(size=3))) for _ in range(8)]
    x = rng.normal(size=(9, 3))
    for mu in AXES:
        plain = x[8] @ (u[2 * mu] @ x[2 * mu] - u[2 * mu + 1] @ x[2 * mu + 1]) / 2
        a, b = (g[8] @ u[2 * mu + s] @ g[2 * mu + s].T for s in (0, 1))
        turned = (g[8] @ x[8]) @ (a @ g[2 * mu] @ x[2 * mu]
                                  - b @ g[2 * mu + 1] @ x[2 * mu + 1]) / 2
        assert np.isclose(plain, turned)
    return len(reading)


# ---- flat open ends -----------------------------------------------------------

ZERO = np.zeros((2, 2))
GAMMA = [np.block([[ZERO, -1j * s], [1j * s, ZERO]]) for s in SIGMA]
GAMMA.append(np.block([[ZERO, np.eye(2)], [np.eye(2), ZERO]]).astype(complex))
CHIR = np.diag([1, 1, -1, -1]).astype(complex)


def slope_vector(q):
    kinetic = -1 + np.sum(1 - np.cos(q))
    root = np.sqrt(kinetic**2 + np.sum(np.sin(q)**2))
    return np.sin(q) / (root + kinetic)


def graph(q):
    v = slope_vector(q)
    return (-1j * sum(v[a] * GAMMA[a] for a in AXES))[2:, :2]


def band(q):
    v = slope_vector(q)
    n = v @ v
    s = sum(v[a] * GAMMA[a] for a in AXES)
    return .5 * np.eye(4) + .5 * CHIR @ ((1 - n) * np.eye(4) + 2j * s) / (1 + n)


def box(q, side):
    out = 1.
    for x in q:
        if abs(np.sin(x / 2)) > 1e-14:
            out *= np.sin(side * x / 2) / (side * np.sin(x / 2))
    return out


class Ends:
    """Columns of the flat hole and particle ends at coarse momentum p."""

    def __init__(self, side, power=4):
        self.side, self.power = side, power
        half = side // 2
        self.alias = np.array(list(product(range(-half, half + 1), repeat=4)))

    def column(self, p, z, kind):
        q = (p + 2 * np.pi * self.alias) / self.side
        t = np.array([box(x, self.side)**self.power for x in q]) / np.sqrt(self.side)
        x = np.array([graph(y) for y in q])
        coarse = np.einsum('l,lij->ij', t**2, x)
        if kind == 'hole':
            up = np.linalg.solve(coarse, z)
            parts_ = np.concatenate([t[:, None] * up, t[:, None] * (x @ up)], axis=1)
        else:
            down = np.linalg.solve(coarse.conj().T, -z)
            parts_ = np.concatenate([-t[:, None] * (np.conj(x.transpose(0, 2, 1)) @ down),
                                     t[:, None] * down], axis=1)
        return q, parts_ / self.side**2          # the cell transform

    def fine(self, p, z, kind, u):
        """Value at the fine displacement u from the center of the block."""
        q, c = self.column(p, z, kind)
        return np.exp(1j * q @ u) @ c


def check_ends(rng, side, points, moment=True):
    ends, e, worst = Ends(side), 1e-3, 0.
    for kind in ('hole', 'particle'):
        z = rng.normal(size=2) + 1j * rng.normal(size=2)
        full = np.concatenate([0 * z, z] if kind == 'hole' else [z, 0 * z])
        proj = band if kind == 'hole' else (lambda q: np.eye(4) - band(q))
        for mu in AXES:
            d = np.eye(4)[mu]
            for u in points:
                up, down = (ends.fine(s * e * d, z, kind, u) for s in (1, -1))
                value, slope = (up + down) / 2, (up - down) / (2j * e)
                # Pi(u_mu beta) = u_mu Pi_0 beta + Pi'_mu beta
                first = (proj(e * d) - proj(-e * d)) @ full / (2j * e)
                linear = u[mu] * full + (first if moment else 0)
                scale = side**-1.5
                worst = max(worst, np.abs(value - scale * full).max() / scale,
                            np.abs(slope - scale / side * linear).max() * side / scale)
    return worst


# ---- the recursion behind (12) ----------------------------------------------------

def check_exponents():
    nu = .9
    assert np.isclose(3 + 2 * nu, 24 / 5) and np.isclose(3.5 + nu, 22 / 5)
    assert np.isclose(-4 + 3 + 1 / 100, -99 / 100) and np.isclose(nu - 4 + 3.01, -9 / 100)
    assert 3.01 - 5 + nu < 0                         # the feed from dimension four


def check_recursion(depth, tends=True, side=3.**6, spare=5e-4):
    """The two recursions of the corollary with every norm at its largest value.

    Returns the logarithm of the constant B in (12) needed at this depth, and the
    largest feed. The factors L^4 M^(4) tend to one at an assumed rate, or stay at
    a fixed distance from one.
    """
    x4 = x3 = xd = 1.
    shift = worst = feed = 0.                             # x4 is kept near one
    inverse, beta = side**3.01, 3 * side**-5.
    for j in range(1, depth + 1):                        # from coarse to fine
        factor = 1 / (1 - (min(3 / side, 3 / j**1.5) if tends else 3 / side))
        x3 = (side**-4. * inverse * x3 + inverse * beta * factor) / factor
        xd = (side**(.9 - 4) * inverse * xd + side**.9 * inverse * beta * factor) / factor
        shift += np.log(factor) - spare * np.log(side)
        worst = max(worst, shift + np.log(max(x3, xd, x4)))
        feed = max(feed, x3, xd)
    return worst, feed


def main():
    rng = np.random.default_rng(20261225)
    assert singlets(4, -1, 2) == 6 and singlets_mixed(6, 4) == 24
    assert singlets(6, 1, 2) == 21 and singlets_mixed(4, 16) == 64
    assert singlets(6, 1, 1) == 0 and derivative_rank() == 24
    n_ff, n_d = check_curvature(rng), check_derivative(rng)
    assert n_ff + n_d == 85
    cell = [np.zeros(4), np.array([1., 0, -1, 1]), np.array([4., -3, 7, 2])]
    errors = {side: check_ends(rng, side, cell) for side in (3, 5)}
    assert max(errors.values()) < 2e-5, errors
    assert check_ends(rng, 3, cell[:1], moment=False) > .1
    check_exponents()
    (growth, feed), (deeper, _) = (check_recursion(n) for n in (3000, 6000))
    assert feed <= 1 and growth == deeper, (growth, deeper, feed)
    fixed = [check_recursion(n, tends=False)[0] for n in (3000, 6000)]
    assert fixed[1] > 1.9 * fixed[0] > 0, fixed
    print(f'PASS: {n_ff} + {n_d} fields, 24 derivatives, ends to '
          f'{max(errors.values()):.0e} at L = 3, 5, lift constant {np.exp(growth):.2f}')


if __name__ == '__main__':
    # Accelerate sets floating flags in small complex products without cause.
    # All results are compared with finite numbers above.
    with np.errstate(divide='ignore', over='ignore', invalid='ignore'):
        main()

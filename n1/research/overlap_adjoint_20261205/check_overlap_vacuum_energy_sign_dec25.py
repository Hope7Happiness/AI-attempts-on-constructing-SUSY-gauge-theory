"""Finite checks for overlap_vacuum_energy_sign_dec25.md. Matrices, two free models, exponents.
No estimate of the packets and no interacting quantity is tested."""
from fractions import Fraction as Q
import numpy as np

PAULI = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
GAMMA = [np.kron(PAULI[1], p) for p in PAULI] + [np.kron(PAULI[0], np.eye(2))]
ONE = np.eye(4)


def product(*mats):
    out = np.asarray(mats[0])
    for m in mats[1:]:
        out = np.einsum('ij,jk->ik', out, m)
    return out


def charge_matrix():
    """The matrix with gamma^T = -C gamma C^{-1}, unique up to a factor."""
    rows = [np.kron(g.T, ONE) + np.kron(ONE, g.T) for g in GAMMA]
    _, sing, vh = np.linalg.svd(np.concatenate(rows))
    assert sing[-1] < 1e-12 < sing[-2]
    c = vh[-1].conj().reshape(4, 4)
    return c / np.sqrt(np.sum(abs(c)**2) / 4)


C = charge_matrix()
CINV = np.linalg.inv(C)
S = product(C, GAMMA[3])
G5 = product(*GAMMA)
PLUS = np.flatnonzero(np.diag(G5).real > 0)
MINUS = np.flatnonzero(np.diag(G5).real < 0)


def check_matrices():
    for a in range(4):
        for b in range(4):
            anti = product(GAMMA[a], GAMMA[b]) + product(GAMMA[b], GAMMA[a])
            assert np.allclose(anti, 2 * (a == b) * ONE)
        t = product(GAMMA[a], CINV)
        assert np.allclose(t, t.T)
        # the trace in Lemma 3 (c), for both chiralities
        for rows, cols in ((PLUS, MINUS), (MINUS, PLUS)):
            value = sum(S[i, j] * t[i, j] for i in rows for j in cols)
            assert np.isclose(value, 2 * (a == 3))
        # reflection of a current gamma_mu X: the sign is minus for mu = 4
        assert np.allclose(product(GAMMA[a].conj(), S), (-1 if a == 3 else 1) * product(S, GAMMA[a]))
    assert np.allclose(product(S, GAMMA[3], CINV), ONE)


def letter(x):
    """kappa = 1: < X(x) X(0)^T > of (1) of the charges note."""
    return -product(sum(x[m] * GAMMA[m] for m in range(4)), CINV) / np.sum(x * x)**2


def curvature(x):
    """kappa' = 1: < F_ab(x) F_cd(0) > from the propagator 1/x^2."""
    r = np.sum(x * x)
    h = -2 * ONE / r**2 + 8 * np.multiply.outer(x, x) / r**3
    e = np.einsum
    return -(e('ac,bd->abcd', h, ONE) - e('ad,bc->abcd', h, ONE)
             - e('bc,ad->abcd', h, ONE) + e('bd,ac->abcd', h, ONE))


PAIRS = np.array([[product(a, b) for b in GAMMA] for a in GAMMA]) / 2


def two_point(x, model):
    """< Jbar_mu(x) J_nu(0) > as an array [mu, nu, 4, 4]."""
    k = letter(x)
    core = np.array([[product(m, k, n.T) for n in GAMMA] for m in GAMMA])
    if model == 'goldstone':
        return core
    return np.einsum('abcd,abij,mnjk,cdlk->mnil', curvature(x), PAIRS, core, PAIRS)


def traced(x, model):
    """g_mu(x) of (13)."""
    full = two_point(np.asarray(x, float), model)[:, 3]
    out = np.array([sum(S[a, b] * full[mu][b, a] for a in PLUS for b in MINUS) for mu in range(4)])
    assert np.allclose(out.imag, 0, atol=1e-9 * abs(out).max())
    return out.real


def profile(s, rho, model):
    """g_4 = u and g_i = z_i v on a grid. Homogeneity reduces this to one angle."""
    r = np.hypot(s, rho)
    degree = 3 if model == 'goldstone' else 7
    angle = np.arctan2(rho, s)
    c, d = np.cos(angle), np.sin(angle)
    if model == 'goldstone':
        u, w = 2 * c, 2 * d
    else:
        # degree one and three harmonics of the angle, fitted in check_models
        u, w = (FIT[0][0] * c + FIT[0][1] * c**3), d * (FIT[1][0] + FIT[1][1] * c**2)
    return u / r**degree, w / r**degree


FIT = [None, None]


def check_models():
    rng = np.random.default_rng(5)
    for _ in range(20):
        x = rng.normal(size=4)
        g = traced(x, 'goldstone')
        assert np.allclose(g, 2 * x / np.sum(x * x)**2)
    x, step = np.array([.4, -.3, .8, .5]), 1e-4
    k = curvature(x)                                    # antisymmetric, Maxwell and Bianchi
    assert np.allclose(k, -k.transpose(1, 0, 2, 3)) and np.allclose(k, -k.transpose(0, 1, 3, 2))
    d = np.array([(curvature(x + step * e) - curvature(x - step * e)) / (2 * step) for e in ONE])
    assert abs(np.einsum('aabcd->bcd', d)).max() < 1e-5 * abs(d).max()
    cyclic = d + d.transpose(1, 2, 0, 3, 4) + d.transpose(2, 0, 1, 3, 4)
    assert abs(cyclic).max() < 1e-5 * abs(d).max()
    angles = np.linspace(.1, 3, 12)
    vals = np.array([traced([np.sin(a), 0, 0, np.cos(a)], 'current') for a in angles])
    assert np.allclose(vals[:, 1:3], 0, atol=1e-9)
    c, d = np.cos(angles), np.sin(angles)
    for slot, basis, data in ((0, [c, c**3], vals[:, 3]), (1, [d, d * c**2], vals[:, 0])):
        sol, *_ = np.linalg.lstsq(np.stack(basis, 1), data, rcond=None)
        assert np.allclose(np.einsum('ij,j->i', np.stack(basis, 1), sol), data)
        FIT[slot] = sol
    for model in ('goldstone', 'current'):
        for _ in range(10):
            x, step = rng.normal(size=4), 1e-4
            assert np.allclose(traced(-x, model), -traced(x, model))
            div = sum((traced(x + step * e, model)[m] - traced(x - step * e, model)[m]) / (2 * step)
                      for m, e in enumerate(ONE))
            scale = abs(traced(x, model)).max() / np.sqrt(np.sum(x * x))
            assert abs(div) < 1e-5 * scale
            full = two_point(x, model)
            assert np.allclose(two_point(-x, model), -full)


NODES, WEIGHTS = np.polynomial.legendre.leggauss(60)


def rule(a, b, pieces):
    edges = np.linspace(a, b, pieces + 1)
    mid, half = (edges[1:] + edges[:-1]) / 2, (edges[1:] - edges[:-1]) / 2
    return (mid[:, None] + half[:, None] * NODES).ravel(), (half[:, None] * WEIGHTS).ravel()


def chi(rho, radius):
    """phi * phi for a Gaussian phi with chi(0) = 1."""
    return np.exp(-(rho / radius)**2 / 4)


def slope(rho, radius):
    return -rho / (2 * radius**2) * chi(rho, radius)


def top(t, radius, model):
    rho, w = rule(0, 14 * radius, 60)
    return np.sum(w * 4 * np.pi * rho**2 * chi(rho, radius) * profile(t, rho, model)[0])


def side(s, radius, model, inner=0.):
    rho, w = rule(inner, 14 * radius, 60)
    return np.sum(w * 4 * np.pi * rho**2 * slope(rho, radius) * profile(s, rho, model)[1])


def box_flux(radius, model):
    """Flux of chi_R g through the surface of Z."""
    rho, w = rule(0, 1, 8)
    caps = 2 * np.sum(w * 4 * np.pi * rho**2 * chi(rho, radius) * profile(1., rho, model)[0])
    s, v = rule(-1, 1, 8)
    wall = np.sum(v * 4 * np.pi * chi(1., radius) * profile(s, np.ones_like(s), model)[1])
    return caps + wall


def sphere():
    """Points and weights on the unit sphere of R^4, exact on polynomials of degree at most 7."""
    k = np.arange(1, 6) * np.pi / 6                                 # Chebyshev, second kind
    polar, wp = np.cos(k), np.pi / 6 * np.sin(k)**2
    x, wx = np.polynomial.legendre.leggauss(5)
    b = 2 * np.pi * np.arange(9) / 9
    for i, z in enumerate(polar):
        for j, y in enumerate(x):
            r = np.sqrt(1 - z * z)
            for t in b:
                q = np.sqrt(1 - y * y)
                yield (np.array([r * q * np.cos(t), r * q * np.sin(t), r * y, z]),
                       wp[i] * wx[j] * 2 * np.pi / 9)


def check_number():
    """Lemma 3 (c): the number m of (23) of the algebra note and the flux of g, for both models."""
    assert np.isclose(sum(w for _, w in sphere()), 2 * np.pi**2)
    for model, m in (('goldstone', -2 * np.pi**2), ('current', 0.)):
        total = sum(w * np.einsum('m,mnab->nab', n, two_point(n, model)) for n, w in sphere())
        for nu in range(4):
            # minus the outward flux is m t^nu, with the row of Jbar first
            want = m * product(GAMMA[nu], CINV)
            for rows, cols in ((MINUS, PLUS), (PLUS, MINUS)):
                block = np.ix_(rows, cols)
                assert np.allclose(-total[nu][block], want[block], atol=1e-9)
        out = sum(S[p, q] * total[3][q, p] for p in PLUS for q in MINUS)
        assert np.isclose(out, -2 * m, atol=1e-9)


def check_balance():
    flux = {'goldstone': 4 * np.pi**2, 'current': 0.}
    for model, phi in flux.items():
        assert np.isclose(box_flux(1e6, model), phi, atol=1e-8)
        for radius, t in ((1.5, 2.), (3., 1.2), (6., 4.)):
            s, v = rule(0, 1, 6)
            far = 2 * np.sum(v * np.array([side(x, radius, model, 1.) for x in s]))
            s, v = rule(1, t, 6)
            rest = 2 * np.sum(v * np.array([side(x, radius, model) for x in s]))
            left = 2 * top(t, radius, model) - box_flux(radius, model)
            assert np.isclose(left, far + rest, rtol=1e-7, atol=1e-8)                   # (16)
        for s in (.3, 1., 2.5):
            step = 1e-3
            assert side(s, 2., model) < 0                                               # h <= 0
            slope_a = (top(s + step, 2., model) - top(s - step, 2., model)) / (2 * step)
            assert np.isclose(slope_a, side(s, 2., model), rtol=1e-4)                   # (17)
        # positivity in Lemma 3 (d): the Fourier transform of g_4(t, z) in z
        for t in (.7, 1.5):
            rho, w = rule(0, 400, 1500)
            for k in (.2, .9, 2.):
                wave = np.sinc(k * rho / np.pi) * np.exp(-(rho / 90)**2)
                value = np.sum(w * 4 * np.pi * rho**2 * wave * profile(t, rho, model)[0])
                assert value > 0
    # (15) for the first model: A_R tends to half of the flux from below
    vals = [top(2., r, 'goldstone') for r in (4., 16., 64.)]
    assert vals[0] < vals[1] < vals[2] < 2 * np.pi**2 and vals[2] > .95 * 2 * np.pi**2


def check_mollifier():
    """(11): a one-dimensional mollifier with vanishing moments, as an exact polynomial bump."""
    t = np.polynomial.Polynomial([0, 1])
    for order in range(1, 7):
        from math import comb
        size = 2 * order
        def moment(j):
            return Q(0) if j % 2 else sum((Q(2*(-1)**k*comb(order+6,k),j+2*k+1)
                                          for k in range(order+7)), Q(0))
        matrix = [[moment(i+j) for j in range(size)] + [Q(i==0)] for i in range(size)]
        for i in range(size):
            pivot = next(k for k in range(i,size) if matrix[k][i])
            matrix[i], matrix[pivot] = matrix[pivot], matrix[i]
            scale = matrix[i][i]
            matrix[i] = [v/scale for v in matrix[i]]
            for j in range(size):
                if j != i:
                    scale = matrix[j][i]
                    matrix[j] = [a-scale*b for a,b in zip(matrix[j],matrix[i])]
        P = np.polynomial.Polynomial([float(row[-1]) for row in matrix])
        def eta(x):
            return P(x)*(1-x*x)**(order+6)
        # values and moments of L eta(L t) - eta(t), here with L = 3
        x, w = rule(-1, 1, 6)
        inner = np.where(abs(x) < 1 / 3, 3 * eta(3 * x), 0.) - eta(x)
        for j in range(order):
            assert abs(np.sum(w * x**j * inner)) < 1e-8
        assert abs(np.sum(w * x**(2 * size) * inner)) > 1e-6
        # the primitive of the stated order vanishes at the right end
        for y in (1., 1.5):
            kernel = (y - x)**(order - 1)
            assert abs(np.sum(w * kernel * inner)) < 1e-7


def check_exponents():
    loss = Q(29, 10)
    small = Q(1, 100)
    for n in range(0, 40, 3):                          # Lemma 1 (a) for q <= s
        for s in range(0, 80, 3):
            claimed = -loss * n + 5 * s
            true = (4 + small) * (s - n) if s >= n else -loss * (n - s)
            assert true <= claimed
            assert claimed - 6 * s <= -s               # the weight (7)
    kappa = {w: w - loss + small for w in (Q(3), Q(7, 2), Q(4))}
    assert max(kappa.values()) == Q(11, 10) + small
    for dims in ([Q(7, 2)] * 2, [Q(4)] * 3, [Q(3), Q(7, 2), Q(4), Q(4)]):
        for alpha in range(4):                         # (12)
            total = sum(kappa[w] for w in dims)
            k = int(alpha + total) + 1
            assert k - alpha - total > 0
            # powers of a_p with p = q + n: K - |alpha| from the profile, w - 29/10 from each label
            n = 7
            power = -(k - alpha) * n + total * n
            assert power < 0
    # (20): R^{-2} s^{-2} and R^2 s^{1 + gamma} at s = R^{-4/(3 + gamma)}
    for gamma in (Q(1, 2), Q(1), Q(3, 2), Q(2)):
        s = -4 / (3 + gamma)
        first, second = -2 - 2 * s, 2 + (1 + gamma) * s
        assert first == second == (2 - 2 * gamma) / (3 + gamma)
        assert (first < 0) == (gamma > 1)
    s = Q(-4, 5)
    assert -2 - 2 * s == 2 + 3 * s == Q(-2, 5)
    # (18): the integral of |z| |x|^{-7} over three dimensions
    x, w = rule(0, 400, 400)
    integral = [np.sum(w * x**3 / (a * a + x * x)**3.5) for a in (1., 2.)]
    assert np.isclose(integral[0] / integral[1], 8, rtol=1e-3)


if __name__ == '__main__':
    check_matrices()
    check_models()
    check_number()
    check_balance()
    check_mollifier()
    check_exponents()
    print('PASS')

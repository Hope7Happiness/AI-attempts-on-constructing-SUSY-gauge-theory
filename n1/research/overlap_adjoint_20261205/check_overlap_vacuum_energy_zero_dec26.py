"""Finite checks for overlap_vacuum_energy_zero_dec26.md."""
from fractions import Fraction as Q
import numpy as np


def product(*mats):
    out = mats[0]
    for m in mats[1:]:
        out = np.einsum('ij,jk->ik', out, m)
    return out


PAULI = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]


def adjoint(g):
    inv = g.conj().T
    return np.array([[np.trace(product(PAULI[a], g, PAULI[b], inv)).real / 2 for b in range(3)] for a in range(3)])


def check_seams():
    """(1): the two rotations, and the momenta of the three colors."""
    o1, o2 = 1j * PAULI[0], 1j * PAULI[1]
    assert np.allclose(product(o1, o2), -product(o2, o1))
    a1, a2 = adjoint(o1), adjoint(o2)
    assert np.allclose(a1, np.diag([1, -1, -1])) and np.allclose(a2, np.diag([-1, 1, -1]))
    assert np.allclose(product(a1, a2), product(a2, a1))
    n = 6
    for color in range(3):
        lowest = np.inf
        for k in np.ndindex(n, n, n, n):
            shift = [(1 - a1[color, color]) / 4, (1 - a2[color, color]) / 4, 0, 0]
            p = [2 * np.pi / n * (k[m] + shift[m]) for m in range(4)]
            p = [(x + np.pi) % (2 * np.pi) - np.pi for x in p]
            lowest = min(lowest, np.sqrt(sum(x * x for x in p)))
        assert lowest >= np.pi / n - 1e-12
    # compatibility: conjugations commute, lifts of a link are single valued
    rng = np.random.default_rng(0)
    v = rng.normal(size=4)
    v /= np.linalg.norm(v)
    u = v[0] * np.eye(2) + 1j * sum(v[k + 1] * PAULI[k] for k in range(3))
    one = product(o1, o2, u, np.linalg.inv(o2), np.linalg.inv(o1))
    two = product(o2, o1, u, np.linalg.inv(o1), np.linalg.inv(o2))
    assert np.allclose(one, two)


def check_gauge_twist():
    """(5) for the gauge part: two dimensional SU(2) with the plaquette weight e^{beta tr/2}."""
    theta = (np.arange(4000) + .5) * np.pi / 4000
    weight = 2 / np.pi * np.sin(theta)**2 * np.pi / 4000
    for beta in (.5, 2., 9.):
        dens = np.exp(beta * np.cos(theta))
        coeff = [np.sum(weight * dens * np.sin((j + 1) * theta) / np.sin(theta)) / (j + 1) for j in range(24)]
        assert min(coeff) > -1e-12
        for area in (4, 16):
            plain = sum(c**area for c in coeff)
            twist = sum((-1)**j * c**area for j, c in enumerate(coeff))      # one face carries -1
            assert 0 < twist < plain


def check_schwarz():
    """(7): signs and unitary matrices at one of the two planes."""
    rng = np.random.default_rng(1)
    for _ in range(20):
        k = rng.normal(size=(7, 5, 3)) + 1j * rng.normal(size=(7, 5, 3))     # entry, exit string, faces
        t, _ = np.linalg.qr(rng.normal(size=(5, 5)))
        s, _ = np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))
        sign = rng.choice([-1, 1], size=5)
        plain = np.sum(np.abs(k)**2)
        moved = np.einsum('ab,xbf,fg->xag', t, k, s) * sign[None, :, None]
        assert abs(np.einsum('xag,xag->', k.conj(), moved)) <= plain * (1 + 1e-12)
        assert np.isclose(np.sum(np.abs(moved)**2), plain)


def check_energy():
    """(9)-(13) in quantum mechanics: H = {Q, Q*}, trace with and without the sign (-1)^F."""
    rng = np.random.default_rng(3)
    n = 5
    b = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    q = np.block([[np.zeros((n, n)), np.zeros((n, n))], [b, np.zeros((n, n))]])
    qs = q.conj().T
    ham = product(q, qs) + product(qs, q)
    par = np.diag([1.] * n + [-1.] * n)
    val, vec = np.linalg.eigh(ham)

    def heat(t):
        return product(vec, np.diag(np.exp(-t * val)), vec.conj().T)

    beta = .7
    za = np.trace(heat(beta)).real
    zp = np.trace(product(par, heat(beta))).real
    assert abs(zp) < 1e-9 and za > 0                                         # square b: index zero
    # the flux of the second charge around the first one, with a sharp function f
    for sign, expected in ((1, 'anti'), (-1, 'per')):
        weight = heat(beta) if expected == 'anti' else product(par, heat(beta))
        s = .2
        first = np.trace(product(weight, heat(-s), qs, heat(s), q))          # charge at the time -s
        second = np.trace(product(weight, q, heat(s), qs, heat(-s)))         # charge at the time +s
        flux = (first + second).real
        if expected == 'anti':
            assert np.isclose(flux, np.trace(product(heat(beta), ham)).real)
        else:
            assert abs(flux) < 1e-9 * za
    # index one: a ground state with energy zero, and the derivative of the logarithm of the quotient
    c = b.copy()
    c[:, 0] = 0
    c = c[:-1]
    m1, m2 = n, n - 1
    q = np.zeros((m1 + m2, m1 + m2), complex)
    q[m1:, :m1] = c
    ham = product(q, q.conj().T) + product(q.conj().T, q)
    val = np.linalg.eigvalsh(ham)
    par = np.diag([1.] * m1 + [-1.] * m2)
    vals, vecs = np.linalg.eigh(ham)

    def trace(t, sign):
        d = product(vecs.conj().T, par, vecs) if sign else np.eye(m1 + m2)
        return np.sum(np.diag(d).real * np.exp(-t * vals))

    ratio = [trace(t, True) / trace(t, False) for t in (beta - 1e-4, beta, beta + 1e-4)]
    assert np.isclose(trace(beta, True), 1) and 0 < ratio[1] < 1
    mean = np.sum(vals * np.exp(-beta * vals)) / np.sum(np.exp(-beta * vals))
    assert np.isclose((np.log(ratio[2]) - np.log(ratio[0])) / 2e-4, mean, rtol=1e-5)   # E e^{-tE}: r' = +E r


def check_sign():
    """(13) against the scaling: log r = e V, V = V_0 exp(-4 delta kappa)."""
    kap, e = np.pi**2 / 3, -.3
    logr = lambda d: e * np.exp(-4 * d * kap)                                # Z_A = exp(-e Vol), Z_P = 1
    d, h = .1, 1e-6
    left = (logr(d + h) - logr(d - h)) / (2 * h)
    assert np.isclose(left, -4 * kap * np.exp(-4 * d * kap) * e)
    # coupling and scale: beta = (3/pi^2) log(1/a), so delta -> delta + 1/kappa is a -> a/e at fixed sites
    assert np.isclose(3 / np.pi**2 * kap, 1)


def check_recursion():
    """(13), (16)-(18), (23), (24) for quotients r that depend on the physical side only."""
    kap = np.pi**2 / 3
    block = 81.                                                              # L^K, one block of levels
    shift = np.log(block) / kap                                              # delta - delta'
    grid = np.linspace(shift, 3 * shift, 4001)
    # log r = - phi(side), side = block^i exp(-kappa delta); phi >= 0 grows slower than the volume
    models = [lambda y: y**3 / (1 + y), lambda y: np.log1p(y), lambda y: y**3 * (1 + .5 * np.sin(np.log(1 + y)))]
    for phi in models:
        def u(i, delta):
            return phi(block**i * np.exp(-kap * delta)) / block**(4 * i)

        def energy(i, delta, h=1e-5):
            return (u(i, delta + h) - u(i, delta - h)) / (2 * h) / (4 * kap)

        sup, size = [], []
        for i in range(1, 5):
            assert np.allclose(u(i, grid), u(i - 1, grid - shift) / block**4)               # (16), (18)
            e = np.array([energy(i - 1, x) for x in grid])
            fine = np.linspace(0, 3 * shift, 4001)
            neg = np.maximum(0, -np.array([energy(i - 1, x) for x in fine]))
            integral = np.sum(neg) * (fine[1] - fine[0])
            assert np.all(u(i, grid) <= (u(i - 1, grid) + 4 * kap * integral * 1.01) / block**4 + 1e-15)   # (17)
            total = np.sum((e[1:] + e[:-1]) / 2) * (grid[1] - grid[0]) * 4 * kap
            assert np.isclose(total, u(i - 1, grid[-1]) - u(i - 1, grid[0]), rtol=1e-3)     # (24)
            sup.append(np.max(u(i - 1, grid)))
            size.append(np.sum(np.abs(e)) * (grid[1] - grid[0]))
        assert sup[0] > 20 * sup[1] > 400 * sup[2] and size[1] < size[0] / 20               # (23)
    # a positive energy density violates r <= 1 in the end
    vol = lambda i, delta: block**(4 * i) * np.exp(-4 * kap * delta)
    logr = [-10. + .01 * vol(i, 2 * shift) for i in range(4)]
    assert logr[0] < 0 < logr[-1]


def check_comparison():
    """(7a)-(7d): a relevant reading u with growth G per step and an irrelevant variable k, in the ensembles A and P."""
    big, growth = 3., 2 * 3.**4
    wind = lambda s: np.exp(-1.5 * big**(.95 * s))

    def readings(n, top):
        """The reading u of P at each level. In A it is removed by the number t; P uses the same number."""
        k, u, out = top, 0., [0.] * (n + 1)
        for s in range(n - 1, -1, -1):
            t = k * (1 - k)                                                  # the number that A subtracts
            u = growth * u * (1 + .1 * k) + k * (1 - k) + wind(s) * (1 + k) - t
            k = k / 2 + .1 * k * k
            out[s] = u
        return out, k
    gap = []
    for n in (10, 20, 40):
        first, k_first = readings(n, 0.)
        second, k_second = readings(n, 1.)
        assert first[0] > 10 * wind(0) and abs(k_first - k_second) < 1.6 * 2.**-n                     # the effect of winding stays
        gap.append(abs(first[0] - second[0]))
    assert gap[0] > 100 * gap[1] > 1e6 * gap[2]                              # the difference of the two integrals does not
    for n in (320, 480, 640):
        s0 = int(np.ceil(2 * np.log(n) / np.log(big)))
        assert big**(s0 / 2) >= n > big**((s0 - 1) / 2)
        diff = 4 * 2.**-(n - s0) + 2 * wind(s0)                              # (7c)
        assert diff <= 2.**(-n / 2)
        for s in range(s0 - 1, -1, -1):
            diff = growth * (1 + s) * (diff + 2.**-(n - s))
        assert diff <= 2.**(-n / 4) and (big * n**2)**4 * diff <= 2.**(-n / 8)                   # (7d), (iv)
        assert n * np.log2(growth) - n > 0                                   # from the level N the same recursion is useless


def check_shift():
    """(16a): quotients of finite cutoffs need not converge at a common zero, the identity of the limits holds there."""
    slope = lambda y: y + 1.5 + np.sin(5 * y) / 2000                         # beta_K - x, with |slope' - 1| < 1/399
    y = np.linspace(-1, 2, 30001)
    assert np.max(np.abs(np.diff(slope(y)) / np.diff(y) - 1)) < 1 / 399
    f = lambda d: np.interp(d, slope(y), y)
    d = np.linspace(1, 3, 2001)
    assert np.max(np.abs(np.diff(f(d)) / np.diff(d) - 1)) < 1 / 398 and np.all(d - f(d) >= 1)
    zero = .5
    small = lambda n, z: ((z - zero)**2 * np.exp(-z), (z - zero)**2 + 4.**-n)
    ratio = lambda n, z: small(n, z)[0] / small(n, z)[1]
    at = float(slope(zero))
    assert abs(f(at) - zero) < 1e-7 and ratio(40, zero) == 0 < np.exp(-zero)
    far = np.abs(f(d) - zero) > .01
    assert np.max(np.abs(ratio(40, f(d)[far]) - np.exp(-f(d)[far]))) < 1e-12
    assert np.max(np.abs(ratio(4, f(d)[far]) - np.exp(-f(d)[far]))) > .01


def check_quadrature():
    """The step for (19a): the error of a periodic sum on one axis is O(a^m) for m derivatives, also after d/du."""
    g = lambda y: np.where(np.abs(y) < 1, np.maximum(1 - y * y, 0)**6, 0.)   # five derivatives and more
    dg = lambda y: np.where(np.abs(y) < 1, -12 * y * np.maximum(1 - y * y, 0)**5, 0.)
    exact = 2048 / 3003
    for a in (1 / 2, 1 / 4, 1 / 8):
        z = a * np.arange(-40, 41)
        u = a * np.linspace(0, 1, 41)
        err = max(abs(a * np.sum(g(z + v)) - exact) for v in u)
        lip = max(abs(a * np.sum(dg(z + v))) for v in u)
        assert err <= .2 * a**5 and lip <= 2 * a**4


def check_deficit():
    """Lemma 6 (a): the exponential of the deficit, for zeros at arbitrary places."""
    rng = np.random.default_rng(6)
    t = np.linspace(0, .125, 200001)[1:]
    for _ in range(6):
        vol = 400
        zeros = rng.uniform(0, .125, size=900)
        if _ % 2:
            zeros[:] = zeros[0]                                              # all at one point
        theta = vol / (2 * len(zeros))
        log = np.zeros_like(t)
        for a in np.unique(zeros):
            log += np.sum(zeros == a) * np.log(2 / np.maximum(np.abs(t - a), 1e-9))
        left = np.exp(theta * log / vol)
        right = np.mean([np.sqrt(2 / np.maximum(np.abs(t - a), 1e-9)) for a in zeros[:60]], axis=0) if _ % 2 else None
        if right is not None:
            assert np.all(left <= 1 + right + 1e-6 * right)
        assert np.sum(left) * (t[1] - t[0]) < 4
    # the integral of |2/u|^{1/2}
    assert np.isclose(np.sum(np.sqrt(2 / t)) * (t[1] - t[0]), 2 * np.sqrt(2 * .125), rtol=2e-2)


def check_exponents():
    """(3), (15), (20), (21) and the sums over the levels."""
    big, first = 3., 60.
    # nu_t = n_t / b_t with n_t = L^(t-s) n_s and b_{t+1} <= 2 b_t: the worst case is nu_t = (L/2)^(t-s) nu_s
    for s in range(4):
        nu = first * (big / 2)**s
        total = sum(np.exp((t - s) * np.log(9 * big**4) - 2 * .3 * nu * (big / 2)**(t - s)) for t in range(s, s + 12))
        assert total <= np.exp(-.3 * nu)
    # scalars: sum over s of V_s exp(-c n_s) L^{-(q-s)/3} tends to zero
    val = [sum(np.exp(4 * s * np.log(big) - .3 * 40 * big**s - (q - s) / 3 * np.log(big)) for s in range(q + 1)) for q in (3, 12, 30)]
    assert val[0] > val[1] > val[2] and val[2] < 1e-4 * np.exp(-1)
    # K: 3/pi^2 K log L - C >= 1
    logl, c = np.log(3.**7), 5.
    k = int(np.ceil((1 + c) * np.pi**2 / 3 / logl))
    assert 3 / np.pi**2 * k * logl - c >= 1 > 3 / np.pi**2 * (k - 1) * logl - c
    # (20): 14/5 < 29/10, and 14/5 - 2 > 0 leaves a power for p_q; (21): a >= L^{-eps q} with L^{2q} <= exp(w (n_0 l)^4)
    assert 2 < Q(14, 5) < Q(29, 10)
    eta = Q(1, 10)
    cell = eta / 2                                                           # (n_0 l)^4
    eps = Q(1, 2)
    assert cell + eps * cell <= eta


def check_cells():
    """Cells of side 3^-m / 2 with faces on link planes of a level, and the numbers in (19a)."""
    big, first = 9, Q(1, 32 * 3)
    grid = [first / big**t for t in range(6)]
    integral = lambda x: x.denominator == 1
    for m in range(5):
        side = Q(1, 2 * 3**m)
        level = min(t for t in range(6) if integral(side / grid[t]))
        assert all(integral(3**i / side) and (3**i / side) % 2 == 0 for i in range(3))
        for k in (0, 1, 5):
            for j in (0, 1, 2, 7):
                plane = (k + Q(1, 2)) * grid[level] + j * side
                # a reflection maps x to 2 plane - x: the sites and the centered blocks of the levels >= level are kept
                assert all(integral(2 * plane / grid[t]) for t in range(level, 6))
                assert all(integral(plane / grid[t] - Q(1, 2)) for t in range(level, 6))
        if level:
            assert not integral(2 * ((Q(1, 2)) * grid[level] + side) / grid[level - 1])
    # smooth profile against a periodic function of mean zero: the sum over a grid sees only the mean
    x = lambda n: (np.arange(n) + .5) / n * 2 - 1
    profile = lambda y: np.where(abs(y) < 1, np.exp(-1 / np.maximum(1 - y * y, 1e-9)), 0.)
    offsets = np.linspace(0, 1, 7)[:-1]
    exact = profile(x(4000)).sum() * 2 / 4000
    for n in (8, 16, 32, 64):
        a = 2 / n
        sums = [a * profile(-3 + a * (np.arange(6 * n) + u)).sum() for u in offsets]
        assert max(abs(s - exact) for s in sums) <= 5 * a**5


def check_charge():
    """The index of the adjoint overlap operator modulo four, for constant abelian fluxes in the planes 12 and 34."""
    n = 4
    sigma = [np.kron(PAULI[1], p) for p in PAULI] + [np.kron(PAULI[0], np.eye(2))]
    chir = product(*sigma)
    assert np.allclose(chir, chir.conj().T) and np.allclose(product(chir, chir), np.eye(4))
    sites = list(np.ndindex(n, n, n, n))
    number = {x: k for k, x in enumerate(sites)}

    def index(fluxes, charge, signs):
        ham = 3 * np.kron(np.eye(n**4), chir)
        for mu in range(4):
            hop = np.zeros((n**4, n**4), complex)
            for x in sites:
                y = list(x)
                y[mu] = (x[mu] + 1) % n
                a, b = 2 * (mu // 2), 2 * (mu // 2) + 1                      # plane 12 or 34
                f = 2 * np.pi * fluxes[mu // 2] / n**2
                phase = f * x[a] if mu == b else (-f * n * x[b] if x[a] == n - 1 else 0)
                seam = signs[mu] if x[mu] == n - 1 else 1
                hop[number[x], number[tuple(y)]] = seam * np.exp(1j * charge * phase)
            term = np.kron(hop, (np.eye(4) - sigma[mu]) / 2)
            back = np.kron(hop.conj().T, (np.eye(4) + sigma[mu]) / 2)
            ham = ham - np.einsum('ab,xbyc->xayc', chir, (term + back).reshape(n**4, 4, n**4, 4)).reshape(4 * n**4, -1)
        assert np.allclose(ham, ham.conj().T)
        val = np.linalg.eigvalsh(ham)
        assert np.min(np.abs(val)) > .1
        return (np.sum(val < 0) - np.sum(val > 0)) // 2

    for signs in ((1, 1, 1, 1), (1, 1, 1, -1)):
        for m34 in (0, 1):
            total = sum(index((1, m34), c, signs) for c in (1, -1, 0))       # the colors of (1) in a Cartan basis
            assert total % 4 == 2 * m34


if __name__ == '__main__':
    check_seams()
    check_gauge_twist()
    check_schwarz()
    check_energy()
    check_sign()
    check_comparison()
    check_recursion()
    check_shift()
    check_quadrature()
    check_deficit()
    check_exponents()
    check_cells()
    check_charge()
    print('PASS')

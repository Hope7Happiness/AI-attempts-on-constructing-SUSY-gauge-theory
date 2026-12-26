"""Finite checks for overlap_locality_dec26.md. Free fields, finite matrices, quadrature. No limit and no
interacting quantity is tested."""
import math
import numpy as np

RNG = np.random.default_rng(1226)
COUNT = 0


def ok(cond, what):
    global COUNT
    COUNT += 1
    assert bool(cond), what


def mm(*ms):
    out = np.asarray(ms[0], complex)
    for m in ms[1:]:
        out = np.einsum("ij,jk->ik", out, m)
    return out


# ------------------------------------------- a smeared free spinor field, (8)-(12)
NODES, WEIGHTS = np.polynomial.legendre.leggauss(8)
EDGES = np.linspace(0, 420, 5601)
HALF = (EDGES[1] - EDGES[0]) / 2
P = (EDGES[:-1, None] + HALF * (1 + NODES[None, :])).ravel()
DP = np.tile(HALF * WEIGHTS, len(EDGES) - 1)
B = 1 / 8                            # size of the smearing: supports in |t| <= 2B, |x| <= 2B
KAPPA = .3                           # C = psi_1(f + i KAPPA d_t f), so C and its adjoint differ
RHO = 8 * B                          # differences of two points: |t| <= 4B, |x| <= 4B


def ball(z):
    """Fourier transform of the normalized unit ball."""
    small = z < 1e-2
    w = np.where(small, 1.0, z)
    return np.where(small, 1 - z**2 / 10, 3 * (np.sin(w) - w * np.cos(w)) / w**3)


def profile(mass):
    e = np.sqrt(P**2 + mass**2)
    time = np.sinc(e * B / np.pi)**2     # two boxes of half width B
    return e, time**2 * ball(P * B)**4   # the square of the transform of h(t) g(x)


def two_point(y4, ya, a3, mass, sign):
    """<C Omega, exp(-y4 H - i y.P) C Omega> for y = ya * a, C the smeared component psi_1. The angle integral
    of (1 + p_3/E) exp(-i p.y) is j0(p ya) - i a_3 (p/E) j1(p ya). sign=-1 gives the second line of (9)."""
    e, weight = profile(mass)
    weight = weight * (1 + sign * KAPPA * e)**2
    y4, ya = sign * y4, sign * ya
    z = P * ya
    big = np.abs(z) > .05
    zz = np.where(big, z, 1.0)
    up, down = np.exp(-y4 * e + 1j * z), np.exp(-y4 * e - 1j * z)
    sine, cosine = (up - down) / 2j, (up + down) / 2
    base = np.exp(-y4 * e)
    j0 = np.where(big, sine / zz, base * (1 - z**2 / 6 + z**4 / 120))
    j1 = np.where(big, sine / zz**2 - cosine / zz, base * (z / 3 - z**3 / 30 + z**5 / 840))
    total = np.sum(DP * P**2 * weight * (j0 - 1j * a3 * (P / e) * j1))
    return sign * total * 1e3


def green(theta, r, a3, mass):
    y4, ya = r * np.cos(theta), r * np.sin(theta)
    return two_point(y4, ya, a3, mass, 1 if y4.real >= 0 else -1)


def geometry():
    for _ in range(400):
        r, al, be = RNG.uniform(.5, 9), RNG.uniform(-np.pi, np.pi), RNG.uniform(-2, 2)
        th = al + 1j * be
        y4, ya = r * np.cos(th), r * np.sin(th)
        ok(abs(abs(y4.real) - abs(ya.imag) - r * abs(math.cos(al)) * math.exp(-abs(be))) < 1e-10 * r * 8, "(10)")
        th = math.pi / 2 + 1j * be
        y4, ya = r * np.cos(th), r * np.sin(th)
        ok(abs(y4.real) < 1e-12 * r * 9 and abs(ya.imag) < 1e-12 * r * 9, "real points")
        ok(abs(abs(ya) - abs(y4) - r * math.exp(-abs(be))) < 1e-10 * r * 8, "distance from the cone")


def spinor_field():
    for mass in (0.0, .7):
        first, second = two_point(0.0, 0.0, 1.0, mass, 1).real, -two_point(0.0, 0.0, 1.0, mass, -1).real
        top = max(first, second)
        ok(first > 1.2 * second > 0, "norms of C Omega and of its adjoint")
        for y in (.4, 1.7):
            pair = [two_point(0.0, s * y, .8, mass, 1) for s in (1, -1)]
            ok(abs(pair[0] - pair[1].conjugate()) < 1e-9 * top and abs(pair[0].imag) > 1e-6 * top, "translations are unitary")
        # locality at real points y4 = -i t
        for _ in range(12):
            t, a3 = RNG.uniform(-3, 3), RNG.uniform(-1, 1)
            y = abs(t) + RHO + RNG.uniform(.02, 2)
            one, two = two_point(-1j * t, y, a3, mass, 1), two_point(-1j * t, y, a3, mass, -1)
            ok(abs(one - two) < 1e-7 * top, "the two functions agree at spacelike points")
        worst = max(abs(two_point(-1j * t, y, .3, mass, 1) - two_point(-1j * t, y, .3, mass, -1))
                    for t, y in ((.9, .8), (1.5, 1.4), (.3, .1)))
        ok(worst > 1e-2 * top, "and differ inside the cone")
        for a3 in (0.0, 1.0, -.4):
            previous, circles = None, {}
            for r in (2.0, 4.0, 8.0):
                n = 32
                val = np.array([green(2 * np.pi * (k + .5) / n + 0j, r, a3, mass) for k in range(n)])
                freq = np.fft.fftfreq(n, 1 / n).round().astype(int)
                coeff = np.fft.fft(val) / n
                circles[r] = dict(zip(freq, abs(coeff)))
                for f, c in zip(freq, coeff):
                    if abs(f) <= 12:
                        ok(abs(c) <= top * (RHO / r)**abs(f) + 1e-9 * top, "(11)")
                plus, minus = green(0j, r, a3, mass), green(np.pi + 0j, r, a3, mass)
                ok(abs(plus.imag) < 1e-9 * top and plus.real > 0 > minus.real, "signs on the time axis")
                m = (plus - minus).real / 2
                space = two_point(0.0, r, a3, mass, 1) + two_point(0.0, -r, a3, mass, 1)
                ok(abs(space.imag) < 1e-9 * top, "even part in space")
                phase = np.exp(-1j * np.pi * freq / n)          # the nodes start at half a step
                g = dict(zip(freq, coeff * phase))
                ok(abs(plus + minus - 2 * sum(g[f] for f in g if f % 2 == 0)) < 1e-9 * top, "even n on the time axis")
                ok(abs(m - sum(g[f] for f in g if f % 2)) < 1e-9 * top, "odd n in m")
                ok(abs(space - 2 * sum(g[f] * (1 if f % 4 == 0 else -1) for f in g if f % 2 == 0)) < 1e-9 * top, "even n in space")
                if previous:
                    ok(m < previous / 4, "decrease")
                previous = m
            if mass == 0:
                gain = [math.log2(circles[4.0][f] / circles[8.0][f]) - abs(f) for f in range(-6, 7)]
                ok(min(gain) > 1.9, "the coefficient n decreases like r^(-|n|-2) at least")
                if a3 == 0:
                    ok(max(gain[:5] + gain[8:]) < 2.1, "and not faster, for |n| > 1")
        e, weight = profile(mass)
        weight = weight * (1 + KAPPA * e)**2
        inside = lambda q: np.sum((DP * P**2 * weight)[P < q])
        for delta in (.45, .1, .02):
            ok(inside(delta) <= inside(1.0) * delta**2, "second bound in (8)")
        ok(abs(math.log2(inside(.6) / inside(.3)) - 3) < .3, "a free field has the power three")
    axis = [green(0j, r, 0.0, 0.0).real - green(np.pi + 0j, r, 0.0, 0.0).real for r in (10., 20.)]
    ok(abs(math.log2(axis[0] / axis[1]) - 3) < .05, "power three on the axis at mass zero")
    side = [abs(two_point(0.0, r, 0.0, 0.0, 1) + two_point(0.0, -r, 0.0, 0.0, 1)) for r in (6., 12.)]
    ok(abs(math.log2(side[0] / side[1]) - 4) < .1, "power four of the even part")
    # the Gaussian in the proof of Lemma 2
    x, w = np.polynomial.legendre.leggauss(400)
    y, dy = 30 * (x + 1), 30 * w
    for delta, p in ((1.0, .7), (.6, .9)):
        val = np.sum(dy * 4 * np.pi * y**2 * np.exp(-delta**2 * y**2 / 4) * np.sin(p * y) / (p * y))
        ok(abs(np.pi**-1.5 * (delta / 2)**3 * val - math.exp(-p**2 / delta**2)) < 1e-10, "Gaussian")
    powers = []
    for delta in (1e-2, 1e-3):
        y = np.exp(np.linspace(-12, math.log(40 / delta), 200001))
        f = 4 * np.pi * y**3 * np.exp(-delta**2 * y**2 / 4) / (1 + y)**2
        powers.append(delta**3 * np.sum((f[1:] + f[:-1]) / 2) * (math.log(40 / delta) + 12) / 200000)
    ok(abs(math.log10(powers[0] / powers[1]) - 2) < .02, "power two from (12)")


# ------------------------------------------- Theorem 2 for a free scalar field
def sphere():
    c, wc = np.polynomial.legendre.leggauss(40)
    ph = 2 * np.pi * np.arange(80) / 80
    s = np.sqrt(1 - c**2)
    pts = np.stack([np.outer(s, np.cos(ph)), np.outer(s, np.sin(ph)), np.outer(c, np.ones(80))], -1).reshape(-1, 3)
    return pts, np.repeat(wc / 160, 80)


def step(x):
    """Smooth, one for x <= 1 and zero for x >= 2."""
    u = np.clip(x - 1, 1e-12, 1 - 1e-12)
    f, g = np.exp(-1 / u), np.exp(-1 / (1 - u))
    return np.where(x <= 1, 1.0, np.where(x >= 2, 0.0, g / (f + g)))


def local_charge():
    ok(np.array_equal(step(np.array([0., 1., 2., 3.])), [1., 1., 0., 0.]), "cutoff plateau and support")
    pts, wt = sphere()
    for _ in range(30):
        k = RNG.normal(size=3)
        w = np.linalg.norm(k)
        y = RNG.normal(size=3) * .4
        size, radius = np.linalg.norm(y), 3.0
        field = lambda x, t: np.exp(1j * np.sum(k * x, -1) - 1j * w * t)
        cut = lambda x: step(np.linalg.norm(x, axis=-1) / radius)

        def commutator(t):
            """int chi_R(x) [ d_s(s M_s) Phi - t M_t d_t Phi ]: the charge at the time t with the field at (0,y)."""
            def mean(s):
                x = y + s * pts
                return s * np.sum(wt * cut(x) * field(x, t))
            h = 1e-4
            slope = (8 * (mean(t + h) - mean(t - h)) - (mean(t + 2 * h) - mean(t - 2 * h))) / (12 * h)
            return slope - (-1j * w) * mean(t)
        exact = field(y, 0.0)
        for frac in (-.95, -.4, .2, .7, .97):
            ok(abs(commutator(frac * (radius - size)) - exact) < 1e-7 * (1 + w**2), "(5) is exact for |t| < R - |y|")
        ok(max(abs(commutator(s * (radius + size) * 1.35) - exact) for s in (1, -1)) > 1e-3, "and fails for large t")


# ------------------------------------------- Euclidean rotations and the tube
def tubes():
    wick = np.diag([1, 1, 1, 1j])                 # z = (x, i x_4)
    metric = np.diag([-1, -1, -1, 1.0])
    for _ in range(60):
        q, _ = np.linalg.qr(RNG.normal(size=(4, 4)))
        if np.linalg.det(q) < 0:
            q[0] *= -1
        lam = mm(wick, q, np.linalg.inv(wick))
        ok(np.allclose(mm(lam.T, metric, lam), metric) and abs(np.linalg.det(lam) - 1) < 1e-10, "complex Lorentz group")
        x = RNG.normal(size=(5, 4))
        order = np.argsort(np.einsum("ij,j->i", x, q[3]))
        z = np.einsum("ab,jb->ja", lam, np.einsum("ab,jb->ja", wick, x))[order]
        diff = np.diff(z, axis=0).imag
        ok(np.all(diff[:, 3] > np.linalg.norm(diff[:, :3], axis=1)), "the rotated configuration is in the tube")
        ok(np.allclose(z[:, :3].imag, 0) and np.allclose(z[:, 3].real, 0), "and Euclidean")


def boost(direction, rapidity):
    """Boost of (t, x) along a unit vector, for complex rapidity."""
    m = np.eye(4, dtype=complex)
    m[0, 0] = np.cosh(rapidity)
    m[0, 1:] = m[1:, 0] = np.sinh(rapidity) * direction
    m[1:, 1:] += (np.cosh(rapidity) - 1) * np.outer(direction, direction)
    return m


def neighbours():
    """The proof of locality: a point of the set (4a) lies in both extended tubes."""
    metric = np.diag([1.0, -1, -1, -1])
    forward = lambda v: v.imag[0] > np.linalg.norm(v.imag[1:])
    for _ in range(80):
        n = int(RNG.integers(3, 7))
        j = int(RNG.integers(0, n - 1))
        zeta = np.zeros((n - 1, 4), complex)
        for k in range(n - 1):
            space = RNG.normal(size=3)
            if k == j:
                zeta[k] = np.concatenate([[RNG.uniform(-.8, .8) * np.linalg.norm(space)], space])
            else:
                im = RNG.normal(size=3)
                zeta[k] = RNG.normal(size=4) + 1j * np.concatenate([[1.2 * np.linalg.norm(im) + .1], im])
        s = zeta[j].real[1:]
        size = np.linalg.norm(s)
        rest = boost(s / size, -math.atanh(zeta[j].real[0] / size))
        ok(np.allclose(np.einsum("ba,bc,cd->ad", rest, metric, rest), metric), "a boost")
        zeta = np.einsum("ab,kb->ka", rest, zeta)
        ok(abs(zeta[j][0]) < 1e-12 * (1 + size), "a frame with equal times")
        for eps in (1e-3, -1e-3):
            moved = np.einsum("ab,kb->ka", boost(s / size, 1j * eps), zeta)
            if eps < 0:                       # the differences in the exchanged order
                swapped = moved.copy()
                swapped[j] = -moved[j]
                for k in (j - 1, j + 1):
                    if 0 <= k < n - 1:
                        swapped[k] = moved[k] + moved[j]
                # Reconstruct the exchanged differences independently from the ordered points.
                points = np.vstack([np.zeros((1, 4), complex), np.cumsum(moved, axis=0)])
                points[[j, j + 1]] = points[[j + 1, j]]
                ok(np.allclose(swapped, np.diff(points, axis=0), rtol=1e-12, atol=1e-12), "exchanged adjacent differences")
                ok(not forward(moved[j]), "not in the first tube")
                moved = swapped
            ok(all(forward(v) for v in moved), "in the tube")


def orbits():
    """(16): the orbit of p is not in a hyperplane, and matrix elements decrease in every direction."""
    for p in ([1.0, 0, 0, 1.0], [2.0, .3, -.4, 1.1]):
        pts = [np.einsum("ab,b->a", boost(d / np.linalg.norm(d), RNG.uniform(.2, 1)).real, np.array(p))
               for d in RNG.normal(size=(6, 3))]
        ok(np.linalg.matrix_rank(np.array(pts[1:]) - pts[0], tol=1e-6) == 4, "the orbit spans")
    x, w = np.polynomial.legendre.leggauss(600)
    q, dq = 6 * (x + 1), 6 * w
    for t, r in ((0.0, 1.0), (1.0, .3), (1.0, 1.0), (1.0, 0.0)):
        amp = lambda s: abs(np.sum(dq * q * np.exp(-q**2) * np.exp(1j * q * t * s) * np.sinc(q * r * s / np.pi)))
        ok(amp(40.0) < .03 * amp(0.0), "one massless particle: decrease along time, space and light")


# ------------------------------------------- the sum over shells in Theorem 3
def transform(x, chi, k):
    out = [4 * np.pi * (x[1] - x[0]) * np.sum(chi * x**2 * np.sinc(np.outer(part, x) / np.pi), 1)
           for part in np.array_split(k, 20)]
    return np.concatenate(out)


def shells():
    """The part m = 0 of (13) of the note on the limit of the charges: |Q(R,tau) Omega|^2 has the density
    p^2 |R^3 chi^(R p)|^2 |eta^(tau p)|^2 d^3p. All integrals are over p."""
    x = np.linspace(0, 2, 2001)
    chi = step(x)
    p = np.exp(np.linspace(math.log(1e-6), math.log(60), 6000))
    dp = p * math.log(p[1] / p[0])
    eta = np.sinc(p / 2 / np.pi)**2
    amp = {r: np.where(p * r < 150, r**3 * transform(x, chi, np.minimum(p * r, 150)), 0) * eta * p
           for r in (10., 100., 1000., 10000.)}
    # An independent absolute normalization at R=10, rather than only shell scaling.
    i = np.argmin(np.abs(p - .7))
    qx, qw = np.polynomial.legendre.leggauss(400)
    qx = qx + 1
    expected = 1e3 * p[i] * np.sinc(p[i] / (2 * np.pi))**2 * 4 * np.pi * np.sum(qw * step(qx) * qx**2 * np.sinc(10 * p[i] * qx / np.pi))
    ok(abs(amp[10.][i] - expected) < 2e-6 * abs(expected), "absolute shell amplitude with time smearing")
    vol = 4 * np.pi * p**2 * dp
    pair = lambda f, g: np.sum(vol * f * g)
    local = np.where(p < 1, 1 / np.sqrt(2 * np.pi * p), 0)          # weight delta^2 in |p| < delta
    for d in (.01, .3):
        ok(abs(np.sum((vol * local**2)[p < d]) / d**2 - 1) < .01, "the weight allowed by (8)")
    size, over = [], []
    for r, a in amp.items():
        terms = [1 / r * math.sqrt(np.sum((vol * a**2)[p * r <= 1]))]
        for j in range(1, 8):
            shell = (p * r > 2**(j - 1)) & (p * r <= 2**j)
            terms.append(2**j / r * math.sqrt(np.sum((vol * a**2)[shell])))
        ok(terms[-1] < 5e-3 * sum(terms) and terms[-1] < terms[-2] / 4, "the shells decrease")
        overlap = pair(local, abs(a))
        ok(.1 * sum(terms) < overlap <= sum(terms), "the sum over the shells bounds the overlap")
        over.append(overlap)
        size.append(pair(a, a))
        for d in (.05, .1, .3, .5):                # (8) for the charge itself: its radius is 2 R
            ok(np.sum((vol * a**2)[p * r < d]) <= size[-1] * (2 * d)**2, "(8) uniformly in the radius")
    for u, v in zip(over[1:], over[2:]):
        ok(abs(math.log10(u / v) - .5) < .01, "the overlap decreases like R^(-1/2)")
    for u, v in zip(size[1:], size[2:]):
        ok(abs(math.log10(v / u) - 1) < .01, "the square of the norm grows like R")
    radii = list(amp)
    for i, r in enumerate(radii):
        for k in range(i, len(radii)):
            big = radii[k]
            value = abs(pair(amp[r], amp[big])) / size[0] * 10
            ok(value <= 1.3 * r**1.5 * big**-.5, "the last term in (14)")
            if k == i:
                ok(value > .7 * r, "it is reached for equal radii")
            if big >= 100 * r:
                ok(value < .05, "and tends to zero for different ones")


# ------------------------------------------- signs in (7), (14), (15)
def finite_model():
    """Three modes for the local operators, and two modes far away for the shells of two localized charges."""
    modes, dim = 5, 32
    low = np.array([[0, 1], [0, 0]], complex)
    z = np.diag([1.0, -1.0])
    c = []
    for j in range(modes):
        m = np.eye(1)
        for i in range(modes):
            m = np.kron(m, z if i < j else low if i == j else np.eye(2))
        c.append(m)
    for i in range(modes):
        for j in range(modes):
            ok(np.allclose(mm(c[i], c[j].conj().T) + mm(c[j].conj().T, c[i]), (i == j) * np.eye(dim)), "fermions")
    parity = np.array([1.0])
    for _ in range(3):
        parity = np.kron(parity, [1.0, -1.0])
    vac = np.zeros(dim, complex)
    vac[0] = 1

    def rand(p):
        """A local operator of parity p."""
        m = RNG.normal(size=(8, 8)) + 1j * RNG.normal(size=(8, 8))
        return np.kron(np.where(np.outer(parity, parity) == (-1)**p, m, 0), np.eye(4))
    dag = lambda m: m.conj().T
    act = lambda m, v: np.einsum("ij,j->i", m, v)
    brk = lambda q, x, p: mm(q, x) - (-1)**p * mm(x, q)
    charge = [mm(dag(c[0]), c[1], c[2]) + .3 * mm(dag(c[1]), c[2], c[0]),
              .8 * mm(dag(c[1]), c[0], c[2]) + .5 * mm(dag(c[2]), dag(c[0]), c[1])]
    shell = [.7 * dag(c[3]) + .2 * c[3], .4 * dag(c[4]) - .6 * c[4]]
    for q in charge:
        ok(np.allclose(act(q, vac), 0) and np.allclose(act(dag(q), vac), 0), "annihilation")
    for _ in range(40):
        pa, pb = RNG.integers(0, 2), RNG.integers(0, 2)
        a, b = rand(pa), rand(pb)
        i = RNG.integers(0, 2)
        q, near = charge[i], charge[i] + shell[i]
        ok(np.allclose(brk(q, mm(a, b), pa + pb), mm(brk(q, a, pa), b) + (-1)**pa * mm(a, brk(q, b, pb))), "Leibniz")
        ok(np.allclose(act(q, act(a, vac)), act(brk(q, a, pa), vac)), "Q A Omega = [Q,A} Omega")
        ok(np.allclose(brk(near, a, pa), brk(q, a, pa)), "(7): the shell does not matter")
        left = act(near, act(a, vac)) - act(q, act(a, vac))
        ok(np.allclose(left, (-1)**pa * act(a, act(near, vac))), "(15)")
        ok(np.linalg.norm(left) > 1e-3, "the localized charge does not annihilate the vacuum")
        # (14) with the shells of two charges far from each other, and with one common shell
        b = rand(pa)
        form = lambda m: np.vdot(act(b, vac), act(m, act(a, vac)))
        qa, qb = charge
        na, nb, nc = qa + shell[0], qb + shell[1], qb + shell[0]
        anti = lambda u, v: mm(u, dag(v)) + mm(dag(v), u)
        first = np.vdot(act(dag(na), act(b, vac)), act(dag(nb), act(a, vac)))
        second = np.vdot(act(nb, act(b, vac)), act(na, act(a, vac)))
        ok(np.isclose(form(anti(na, nb)), first + second), "the two products")
        ok(np.isclose(form(anti(na, nb)), form(anti(qa, qb))), "different shells drop out")
        ok(np.isclose(form(anti(na, nc)) - form(anti(qa, qb)), (.7**2 + .2**2) * form(np.eye(dim))), "a common one does not")


def main():
    geometry()
    spinor_field()
    local_charge()
    tubes()
    neighbours()
    orbits()
    shells()
    finite_model()
    print(f"PASS check_overlap_locality_dec26: {COUNT} comparisons")


if __name__ == "__main__":
    main()

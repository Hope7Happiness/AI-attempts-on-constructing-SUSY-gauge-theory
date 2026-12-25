"""Finite checks for overlap_supercharge_action_dec25.md.

The multiplicities of the vector channel, the two families of null relations,
the contact of the second one, the surface integrals of the free currents
around the two scalar bilinears, the algebra of the last step, the weights
of Lemma 1, and the expansion of a pair in a linear model.
No estimate of the packets, no limit and no interacting integral is tested.
"""
import importlib.util
from itertools import product
from pathlib import Path

import numpy as np

_file = Path(__file__).with_name('check_overlap_supercurrent_separated_dec25.py')
_spec = importlib.util.spec_from_file_location('supercurrent', _file)
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)
AXES, GAMMA, CHIR = base.AXES, np.array(base.GAMMA), base.CHIR
EYE = np.eye(4)
UP, DOWN = (EYE + CHIR) / 2, (EYE - CHIR) / 2
PLUS = [i for i in AXES if CHIR[i, i].real > 0]
MINUS = [i for i in AXES if CHIR[i, i].real < 0]
CHARGE = GAMMA[3] @ GAMMA[1]
BACK = np.linalg.inv(CHARGE)
SIGMA = np.array([[GAMMA[a] @ GAMMA[b] * (a != b) for b in AXES] for a in AXES]) / 2


# ---- the vector channel -------------------------------------------------------------

def check_channel():
    """Three copies of the vector for each chirality, two of them in K."""
    group = base.double_cover()
    count = np.zeros(5, complex)
    for u in group:
        v = np.trace(base.vector(u))
        for own, other in ((u[:2, :2], u[2:, 2:]), (u[2:, 2:], u[:2, :2])):
            one, two = np.trace(own), np.trace(own @ own)
            scalar, triplet = (one**2 - two) / 2, (one**2 + two) / 2
            count += np.array([scalar, triplet, v**2 * scalar, v**2 * scalar, v**2 * triplet])
    count = np.rint((count / len(group)).real).astype(int)
    # scalars in the bilinears, then vectors in dB, K[ab], K(ab)
    assert list(count) == [2, 0, 2, 2, 2], count
    return int(count[2:].sum())


def check_relations():
    """The readings of the four relations in V_4 are independent vectors."""
    e = 1e-4
    ranks = []
    for own, other in ((PLUS, MINUS), (MINUS, PLUS)):
        rows = []
        for mu in AXES:                                    # K[ab] for each axis
            k = np.zeros((4, 4, 4), complex)
            k[own[0], own[1], mu], k[own[1], own[0], mu] = 1, -1
            rows.append(k)
        slope = [(base.overlap(e * EYE[m]) - base.overlap(-e * EYE[m])) / (2 * e) for m in AXES]
        for a, dot in product(own, other):                 # X_a . (P D P X)_dot
            k = np.zeros((4, 4, 4), complex)
            for b, m in product(own, AXES):
                k[a, b, m] = slope[m][dot, b] / 1j
            assert np.allclose(k[a][own], [[.5 * GAMMA[m][dot, b] for m in AXES] for b in own],
                               atol=1e-6)
            rows.append(k)
        ranks.append(np.linalg.matrix_rank(np.array(rows).reshape(len(rows), -1), tol=1e-3))
    assert ranks == [8, 8], ranks
    q = np.array([.3, -.2, .5, .1])                        # odd, so no reading on V_3
    assert np.allclose(DOWN @ (base.overlap(q) + base.overlap(-q)) @ UP, 0)
    return ranks


def check_link_identity(rng, size=5):
    """(21) sums to zero for anticommuting letters and random links on a ring."""
    dim = 3 * size

    def rotation():
        q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
        return q * np.sign(np.linalg.det(q))
    link = [rotation() for _ in range(size)]               # Ad U from o to o + 1
    g = rng.normal(size=size)
    # a form sum c[x a, y b] X_a(x) X_b(y), a = 0, 1, reduced by anticommutation

    def form(a, x, b, y, m):
        c = np.zeros((2, dim, 2, dim))
        c[a, 3 * x:3 * x + 3, b, 3 * y:3 * y + 3] = m
        c = c.reshape(2 * dim, 2 * dim)
        return (c - c.T) / 2

    def nabla(a, b, o):
        up, down = (o + 1) % size, (o - 1) % size
        return (form(a, o, b, up, link[o]) - form(a, o, b, down, link[down].T)) / 2

    def ell(o):
        up = (o + 1) % size
        return form(0, o, 1, up, link[o]) - form(1, o, 0, up, link[o])
    total, first = 0, 0
    for o in range(size):
        k = nabla(0, 1, o) - nabla(1, 0, o)
        assert np.allclose(k, (ell(o) - ell((o - 1) % size)) / 2)
        first = first + g[o] * k
        total = total + g[o] * k + (g[(o + 1) % size] - g[o]) / 2 * ell(o)
    assert np.abs(total).max() < 1e-12 < np.abs(first).max()


# ---- surface integrals in the free theory -------------------------------------------

def letter(x):
    """<X(x) X(0)^T> up to a number."""
    return np.einsum('m,mij->ij', x, GAMMA) @ BACK / (x @ x)**2


def curvature(x):
    """<F_ab(x) F_cd(0)> for the propagator 1/x^2."""
    s = x @ x
    h = 2 * EYE / s**2 - 8 * np.outer(x, x) / s**3
    t = np.einsum('ac,bd->abcd', h, EYE)
    t = t - t.transpose(1, 0, 2, 3)
    return t - t.transpose(0, 1, 3, 2)


def sphere(radius, n=12):
    """Gauss points on a three-sphere, with the outward normal."""
    c, w = np.polynomial.legendre.leggauss(n)
    phi = np.pi * np.arange(2 * n) / n
    for a, wa in zip(np.pi * (c + 1) / 2, w * np.pi / 2):
        for b, wb in zip(c, w):
            for p in phi:
                r = np.sqrt(1 - b * b)
                normal = np.array([np.sin(a) * r * np.cos(p), np.sin(a) * r * np.sin(p),
                                   np.sin(a) * b, np.cos(a)])
                yield normal, radius**3 * wa * np.sin(a)**2 * wb * np.pi / n


def flux_on_scalar(side, pair, y, radius):
    """S with letters on `side` around X_a.X_b(0), against (F_cd . X_g)(y)."""
    a, b = pair
    out, far = 0, letter(-y)
    for normal, w in sphere(radius):
        x = radius * normal
        gluon = np.einsum('abij,abcd->ijcd', SIGMA, curvature(x - y))
        near = np.einsum('m,ijcd,mjk,ke->icde', normal, gluon, GAMMA, side @ letter(x))
        out = out + w * (np.einsum('icd,g->icdg', near[..., a], far[b])
                         - np.einsum('icd,g->icdg', near[..., b], far[a]))
    g = np.einsum('abij,jl,abcd->ilcd', SIGMA, BACK, curvature(-y))
    return out, (np.einsum('icd,g->icdg', g[:, a], far[b])
                 - np.einsum('icd,g->icdg', g[:, b], far[a]))


def flux_on_current(side, pair, y, radius):
    """S on the field G_ra.X_b - G_rb.X_a at 0, against X_e.X_g(y)."""
    a, b = pair
    out, far = 0, letter(-y)
    field = np.einsum('abij,jl->abil', SIGMA, BACK)
    for normal, w in sphere(radius):
        x = radius * normal
        gluon = np.einsum('abij,abcd,cdrl->ijrl', SIGMA, curvature(x), field)
        near = np.einsum('m,ijrl,mjk,ke->irle', normal, gluon, GAMMA, side @ letter(x - y))
        for one, two, sign in ((a, b, 1), (b, a, -1)):
            out = out + sign * w * (np.einsum('irg,e->ireg', near[:, :, one], far[two])
                                    - np.einsum('ire,g->ireg', near[:, :, one], far[two]))
    return out


def scalar_pair(pair, y):
    p = letter(-y)
    a, b = pair
    return np.outer(p[b], p[a]) - np.outer(p[a], p[b])


def check_free_algebra():
    """(26): the iterated flux is one number times the derivative, for both scalars."""
    y, e, got = np.array([.9, -.5, .4, 1.1]), 1e-4, []
    for pair, own, other in ((PLUS, UP, DOWN), (MINUS, DOWN, UP)):
        for radius in (.2, .4):
            zero, _ = flux_on_scalar(own, pair, y, radius)
            assert np.abs(zero).max() < 1e-12              # equal chirality: no flux
            one, field = flux_on_scalar(other, pair, y, radius)
            first = np.vdot(field, one) / np.vdot(field, field)
            assert np.abs(one - first * field).max() < 1e-6 * np.abs(one).max()
            two = flux_on_current(own, pair, y, radius)
            slope = [-(scalar_pair(pair, y + e * EYE[m]) - scalar_pair(pair, y - e * EYE[m]))
                     / (2 * e) for m in AXES]
            want = sum(np.multiply.outer(GAMMA[m] @ BACK, slope[m]) for m in AXES)
            cut = 'si,rj,ijeg->sreg'
            two, want = np.einsum(cut, other, own, two), np.einsum(cut, other, own, want)
            second = np.vdot(want, two) / np.vdot(want, want)
            assert np.abs(two - second * want).max() < 1e-6 * np.abs(two).max()
            got.append((first, second))
    got = np.array(got)
    assert np.allclose(got, got[0], rtol=1e-6) and np.abs(got).min() > 1
    assert np.allclose(got[0], [2 * np.pi**2, -8 * np.pi**2], rtol=1e-6)
    for m in AXES:
        t = GAMMA[m] @ BACK
        assert np.allclose(t, t.T)
    flat = np.array([(GAMMA[m] @ BACK)[np.ix_(PLUS, MINUS)].ravel() for m in AXES])
    assert np.linalg.matrix_rank(flat) == 4
    return got[0].real


# ---- the last step ------------------------------------------------------------------

def check_reflection(rng):
    """The reflection exchanges the scalars, and (28)-(30)."""
    s = CHARGE @ GAMMA[3]
    assert np.allclose(UP @ s @ UP, 0) and np.allclose(DOWN @ s @ DOWN, 0)
    dets = [np.linalg.det(s[np.ix_(one, two)]) for one, two in ((PLUS, MINUS), (MINUS, PLUS))]
    assert np.isclose(abs(dets[0]), 1) and np.isclose(dets[0], dets[1])

    def rest(n, d):                                        # columns: n B_j = sum n_ij B_i
        return n.T @ d - d @ n
    for _ in range(20):
        zeta = np.exp(2j * np.pi * rng.random())
        swap = zeta * np.array([[0, 1], [1, 0]])           # theta = swap * conjugation
        # all traceless n with theta n = n theta, as a real linear space
        basis = [np.array(m, complex) * c for c in (1, 1j)
                 for m in ([[1, 0], [0, -1]], [[0, 1], [0, 0]], [[0, 0], [1, 0]])]
        rows = np.array([(swap @ m.conj() - m @ swap).ravel() for m in basis]).T
        _, sv, vh = np.linalg.svd(np.vstack([rows.real, rows.imag]))
        kernel = vh[np.sum(sv > 1e-9):]
        assert len(kernel) == 3
        n = sum(c * m for c, m in zip(rng.normal(size=3) @ kernel, basis))
        assert np.isclose(abs(n[0, 1]), abs(n[1, 0]))
        assert np.isclose(n[0, 0].real, 0)
        d = np.array([[0, 1], [1, 0]]) * rng.normal()      # D_12 = D_21, D_11 = D_22 = 0
        assert np.allclose(rest(n, d), 2 * n[0, 0] * d[0, 1] * np.array([[0, 1], [-1, 0]]))
        full = rng.normal(size=(2, 2))
        full = full + full.T
        want = 2 * n[0, 0] * full[0, 1] + n[1, 0] * full[1, 1] - n[0, 1] * full[0, 0]
        assert np.isclose(rest(n, full)[0, 1], want)
    y, phase = 1.3, np.exp(.7j)                            # a nilpotent one with (28)
    n = np.array([[1j * y, y * phase], [y / phase, -1j * y]])
    swap = np.array([[0, 1], [1, 0]])
    assert np.allclose(n @ n, 0) and np.allclose(swap @ n.conj(), n @ swap)
    assert np.allclose(np.abs(n), y)
    assert np.abs(rest(n, swap)).max() > 2                 # and (30) sees it
    alone = np.array([[0, 0], [1, 0]])
    assert np.allclose(rest(alone, swap), 0)               # but not this one
    assert not np.allclose(swap @ alone, alone @ swap)


# ---- the pair as one field, in a linear model ---------------------------------------

def check_pair(rng, big=81., cells=6, tail=4):
    """(9)-(12) with saturated bounds: the pair differs from a field by a small array."""
    eps = .01
    for power, w in ((1.8, 3.5), (1.8, 3.)):
        worst = []
        for q in (4, 8, 12):
            size = big**(-(3.5 - w - 2 * eps) * q)
            lead = np.diag([big] * 3 + [1.] * 3 if w == 3.5 else [big**.5] * cells)
            lift = [lead @ (np.eye(cells) + rng.normal(size=(cells, cells)) / big)
                    for _ in range(q)]                     # L^4 M_s, bilinears or currents
            mix = [rng.normal(size=(cells, tail)) / big**.4 for _ in range(q)]
            rest = [np.linalg.qr(rng.normal(size=(tail, tail)))[0] / big**.4 for _ in range(q)]
            forcing = [rng.normal(size=cells + tail) * size * big**(-power * (q - s))
                       for s in range(q)]
            c, r = rng.normal(size=cells) * size, rng.normal(size=tail) * size
            start, z, cs = c, [None] * q, [None] * q + [c]
            for s in reversed(range(q)):
                z[s] = mix[s] @ r + forcing[s][:cells]
                c = lift[s] @ c + z[s]
                r = rest[s] @ r + forcing[s][cells:]
                cs[s] = c
            # v_q = c_0, and the second equation of (11)
            total, front = start, np.eye(cells)
            v = 0
            for s in range(q):
                v = v + front @ z[s]
                front = front @ lift[s]
            assert np.allclose(v + front @ start, c)
            scale = 1e-11 * max(np.abs(x).max() for x in cs)
            seen = 0
            for s in range(q + 1):
                down = cs[0]
                for t in range(s):
                    down = np.linalg.solve(lift[t], down)
                gap = np.zeros(cells)
                for t in range(s):
                    g = z[t]
                    for k in range(t, s):
                        g = np.linalg.solve(lift[k], g)
                    gap = gap - g
                if q == 4:                                 # later the rounding is too large
                    assert np.allclose(cs[s] - down, gap, rtol=0, atol=scale)
                    seen = max(seen, np.abs(gap).max() / scale)
                assert np.abs(gap).max() <= 50 * size * big**(-(q - s) / 3)
            assert q > 4 or seen > 1e3
            assert np.abs(r).max() <= 50 * size * big**(-3 * q / 8)
            worst.append(np.abs(r).max())
        assert worst[2] < worst[1] < worst[0]
    return worst


def check_weights():
    """The exponents in (6), (8), (10), (12)-(14)."""
    eps = .01
    for w in (3., 3.5):
        size = -(3.5 - w - 2 * eps)                        # P_q = L^(size q)
        assert np.isclose(1 - (.5 - eps) - (4 - w - eps), size)
        assert size - .25 <= -9 / 40 - 1e-9
        assert -9 / 40 < -1 / 5
    assert 4 - 2 * 2.9 <= -9 / 5 + 1e-12                   # children against two totals
    assert .4 > 3 / 8 > 1 / 3 + .01 and 1.8 > 3 / 8
    assert .25 - 1 / 3 <= -1 / 12 + 1e-12
    single = (.25 + 4) / 2                                 # Lambda' in (14)
    assert np.isclose(single, 17 / 8) and single < 2.9
    assert np.isclose(2 * single, .25 + 4)                 # a pair of singles, summed over x


def check_unions():
    """The count after (14): r^3 for the joined label pays p, and r pays the levels below s_0."""
    for big, const, low in ((81., 30., 2), (3.**9, 1e3, 3)):
        for q, p in product((6, 20), (1e1, 1e60)):
            unit = np.log(big)
            r = -np.log(const * p) - 4 * low * unit        # log of r = r_0 / p_q
            for s in range(q + 1):
                top = (q - max(s, low)) * unit
                joined, single = top / 4, (top / 4 + 4 * top) / 2
                every = np.log(const) + 4 * q * unit       # all x in a cell, no power of the cover
                points = min(np.log(const * p) + 4 * (q - s) * unit, every)
                assert 3 * r + joined + points <= 2 * (r + single) + 1e-9
                assert 3 * r + joined + every <= 2 * (r + single) + 4 * s * unit + 1e-9
                if q > 6 and s == low + 1:                 # one factor r for the joined label is not enough
                    assert r + joined + points > 2 * (r + single)


def check_contact(rng, sides=(3, 3, 2, 2)):
    """The color trace of D(o,o) between opposite chiralities: zero at flat links, not a number."""
    sites = list(product(*map(range, sides)))
    where = {x: i for i, x in enumerate(sites)}
    chir = np.kron(np.eye(len(sites)), np.kron(CHIR, np.eye(3)))
    found = []
    for size in (0., .8):
        hops = np.zeros((len(chir), len(chir)), complex)
        for x, mu in product(sites, AXES):
            y = list(x)
            y[mu] = (x[mu] + 1) % sides[mu]
            i, j = 12 * where[x], 12 * where[tuple(y)]
            a = size * rng.normal(size=3)
            k = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
            angle = np.linalg.norm(a)
            link = np.eye(3) + np.sinc(angle / np.pi) * k + .5 * np.sinc(angle / 2 / np.pi)**2 * k @ k
            assert np.allclose(link @ link.T, np.eye(3))
            link = link * (-1 if y[mu] == 0 else 1)        # antiperiodic on every axis
            hops[i:i + 12, j:j + 12] += np.kron(EYE - GAMMA[mu], link)
            hops[j:j + 12, i:i + 12] += np.kron(EYE + GAMMA[mu], link.T)
        h = chir @ (3 * np.eye(len(chir)) - hops / 2)
        assert np.allclose(h, h.conj().T)
        value, vector = np.linalg.eigh(h)
        assert np.abs(value).min() > 1e-3
        d = (np.eye(len(chir)) + chir @ (vector * np.sign(value)) @ vector.conj().T) / 2
        assert np.allclose(d.conj().T @ d, (d + d.conj().T) / 2)
        trace = np.array([np.einsum('acbc->ab', d[i:i + 12, i:i + 12].reshape(4, 3, 4, 3))
                          for i in range(0, len(chir), 12)])
        entry = ((trace - 3 * EYE) @ BACK)[:, PLUS][:, :, MINUS]
        found.append((np.abs(entry).max(), np.abs(entry - entry.mean(0)).max()))
    assert found[0][0] < 1e-12 and found[1][1] > 1e-4, found
    return found[1][1]


def check_null_limit(rng, big=81., depth=10):
    """Lemma 2: bare relations give subspaces of the same dimension at level zero."""
    fields, relations, tail = 6, 4, 3
    lift = [np.eye(fields) + rng.normal(size=(fields, fields)) / big / (s + 1)**2
            for s in range(depth)]
    y = np.vstack([np.eye(relations), rng.normal(size=(fields - relations, relations)) * .3])
    r = rng.normal(size=(tail, relations))
    c, errors = y.copy(), []
    for s in reversed(range(depth)):
        c = lift[s] @ c + rng.normal(size=(fields, tail)) @ r / big**.4
        r = np.linalg.qr(rng.normal(size=(tail, tail)))[0] @ r / big**.4
        errors.append(np.abs(r).max())
    back = c
    for s in range(depth):
        back = np.linalg.solve(lift[s], back)
    assert np.linalg.matrix_rank(c, tol=1e-3) == relations
    assert np.linalg.svd(back)[1].min() > .3 and errors[-1] < 1e-6


def main():
    rng = np.random.default_rng(20261225)
    np.seterr(divide='ignore', over='ignore', invalid='ignore')
    copies = check_channel()
    ranks = check_relations()
    check_link_identity(rng)
    first, second = check_free_algebra()
    check_reflection(rng)
    check_pair(rng)
    check_weights()
    check_unions()
    check_contact(rng)
    check_null_limit(rng)
    print(f'vector channel: {copies} copies, relations of rank {ranks[0] // 4} + {ranks[1] // 4}')
    print(f'free fluxes: {first / np.pi**2:.6f} pi^2 and {second / np.pi**2:.6f} pi^2')
    print('PASS')


if __name__ == '__main__':
    main()

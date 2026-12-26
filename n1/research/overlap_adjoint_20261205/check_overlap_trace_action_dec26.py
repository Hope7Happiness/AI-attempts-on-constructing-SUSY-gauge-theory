"""Finite checks for overlap_trace_action_dec26.md."""
from fractions import Fraction as Q
import itertools
import numpy as np

LOGL = np.log(3.)
B0 = 3 / np.pi**2


def product(*mats):
    out = mats[0]
    for m in mats[1:]:
        out = np.einsum('ij,jk->ik', out, m)
    return out


def matrices():
    """gamma_mu, gamma_5 (diagonal) and C with C antisymmetric, C gamma_mu symmetric."""
    s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
    one, zero = np.eye(2, dtype=complex), np.zeros((2, 2), complex)
    gam = [np.block([[zero, -1j * m], [1j * m, zero]]) for m in s] + [np.block([[zero, one], [one, zero]])]
    g5 = product(*gam)
    eps = np.array([[0, 1], [-1, 0]], complex)
    for sign in (1, -1):
        c = np.block([[eps, zero], [zero, sign * eps]])
        if all(np.allclose(product(c, g).T, product(c, g)) for g in gam):
            return gam, g5, c
    raise AssertionError


GAM, G5, C = matrices()


def check_parity():
    """(5): the linear reflection, its action on the scalar, kinetic and axial matrices."""
    assert np.allclose(C.T, -C) and np.allclose(product(C, G5), product(G5, C))
    assert np.allclose(G5, np.diag(np.diag(G5)))
    for axis in range(4):
        s = 1j * product(G5, GAM[axis])
        sign = [-1 if m == axis else 1 for m in range(4)]
        assert np.allclose(product(s.T, C, s), C)
        assert np.isclose(np.linalg.det(s), 1)
        for m in range(4):
            assert np.allclose(product(s.T, C, GAM[m], s), sign[m] * product(C, GAM[m]))
            assert np.allclose(product(s.T, C, GAM[m], G5, s), -sign[m] * product(C, GAM[m], G5))
        plus, minus = (np.eye(4) + G5) / 2, (np.eye(4) - G5) / 2
        assert np.allclose(product(s.T, C, plus, s), product(C, minus))      # exchange of M_+ and M_-


def group():
    """Generators of the signed permutations: vector matrix and spinor matrix."""
    out = []
    for m, n in ((0, 1), (1, 2), (2, 3)):                    # rotations by a right angle
        r = np.eye(4)
        r[m, m] = r[n, n] = 0
        r[m, n], r[n, m] = 1, -1
        spin = (np.eye(4) + product(GAM[m], GAM[n])) / np.sqrt(2)
        for u in (spin, np.linalg.inv(spin)):
            if all(np.allclose(product(np.linalg.inv(u), GAM[a], u),
                               sum(r[a, b] * GAM[b] for b in range(4))) for a in range(4)):
                out.append((r, u))
                break
        else:
            raise AssertionError
    r = np.diag([1., 1., 1., -1.])
    out.append((r, 1j * product(G5, GAM[3])))
    return out


PLANES = list(itertools.combinations(range(4), 2))


def two_form(r):
    """Action on F_{mn}, m<n."""
    out = np.zeros((6, 6))
    for i, (m, n) in enumerate(PLANES):
        for j, (a, b) in enumerate(PLANES):
            out[i, j] = r[m, a] * r[n, b] - r[m, b] * r[n, a]
    return out


def invariants(gens, dim):
    """Dimension and basis of the space fixed by all generators."""
    rows = np.concatenate([g - np.eye(dim) for g in gens])
    _, sv, vh = np.linalg.svd(rows)
    return vh[sv < 1e-9].conj()


def check_scalars():
    """Lemma 2 (b): the invariants in F.F, X D X and d(XX)."""
    gens = group()
    # quadratic forms in F: symmetric tensors in the 36 dimensional square
    ff = [np.kron(two_form(r), two_form(r)) for r, _ in gens]
    swap = np.zeros((36, 36))
    for i in range(6):
        for j in range(6):
            swap[6 * i + j, 6 * j + i] = 1
    assert len(invariants(ff[:3] + [swap], 36)) == 2          # F.F and F.F~
    found = invariants(ff + [swap], 36)
    assert len(found) == 1
    assert np.allclose(found[0] / found[0][0], np.eye(6).reshape(-1))
    # K_{alpha beta mu}, neutral part: coefficient tensor
    chir = np.real(np.diag(G5))
    neutral = [a for a in range(64) if chir[a // 16] * chir[a // 4 % 4] < 0]
    kk = []
    for r, u in gens:
        full = np.kron(np.kron(u, u), r)
        assert np.allclose(np.delete(full, neutral, 1)[neutral], 0)
        kk.append(full[np.ix_(neutral, neutral)])
    assert len(neutral) == 32
    assert len(invariants([g.T for g in kk[:3]], 32)) == 2
    found = invariants([g.T for g in kk], 32)
    assert len(found) == 1
    kinetic = np.stack([product(C, g) for g in GAM], axis=-1).reshape(-1)[neutral]
    axial = np.stack([product(C, g, G5) for g in GAM], axis=-1).reshape(-1)[neutral]
    unit = kinetic / np.linalg.norm(kinetic)
    assert np.isclose(abs(np.vdot(unit, found[0])), 1)
    assert np.allclose(np.einsum('ij,i->j', kk[3], axial), -axial)
    # the neutral bilinears: one vector, and no invariant with the reflection in d_mu A_mu
    vec = np.array([product(C, g, G5).reshape(-1) for g in GAM])
    div = []
    for r, u in gens:
        image = np.einsum('mi,ij->mj', vec, np.kron(u, u))
        coeff = np.linalg.lstsq(vec.T, image.T, rcond=None)[0].T          # A_m -> coeff_mn A_n
        assert np.allclose(np.einsum('mn,ni->mi', coeff, vec), image)
        div.append((coeff, np.kron(coeff, r)))
    assert len(invariants([c.T for c, _ in div[:3]], 4)) == 0              # no invariant vector
    assert len(invariants([g.T for _, g in div[:3]], 16)) == 1
    assert len(invariants([g.T for _, g in div], 16)) == 0
    d = np.eye(4).reshape(-1)
    for _, g in div[:3]:
        assert np.allclose(np.einsum('i,ij->j', d, g), d)
    assert np.allclose(np.einsum('i,ij->j', d, div[3][1]), -d)


def pfaffian(a):
    n = len(a)
    if n == 0:
        return 1.
    return sum((-1)**(j - 1) * a[0, j] * pfaffian(np.delete(np.delete(a, (0, j), 0), (0, j), 1)) for j in range(1, n))


def check_motion():
    """Lemma 3 (b): the insertion of X^T C D X with the raw propagator."""
    rng = np.random.default_rng(5)
    n = 12
    c = np.kron(np.eye(n // 2), np.array([[0., 1.], [-1., 0.]]))
    ci = np.linalg.inv(c)
    for _ in range(4):
        a = rng.normal(size=(n, n))
        a = a - a.T
        dd = np.eye(n) + .6 * product(ci, a) / np.linalg.norm(a, 2)      # C D antisymmetric
        dd = product(ci, (product(c, dd) - product(c, dd).T) / 2)
        cd = product(c, dd)
        assert np.allclose(cd.T, -cd)
        assert np.allclose(product(dd.T, c), cd)
        g = -product(np.eye(n) - np.linalg.inv(dd), ci)                   # <X_a X_b>
        assert np.allclose(g.T, -g)
        row = product(dd - np.eye(n), ci)
        assert np.allclose(np.einsum('ac,bc->ab', dd, g), row)            # <X_b (D X)_a>

        def moment(idx):
            return pfaffian(g[np.ix_(idx, idx)])

        for word in ([0, 5], [1, 4, 7, 10]):
            left = sum(cd[i, j] * moment([i, j] + word) for i in range(n) for j in range(n)
                       if i != j)
            mean = sum(cd[i, j] * g[i, j] for i in range(n) for j in range(n))
            tau = np.einsum('ij,ij->', c, row.T).real
            assert np.isclose(abs(mean), abs(tau))
            # replace the letter in each place by X - D X
            right = 0.
            for place in range(len(word)):
                for b in range(n):
                    w = list(word)
                    weight = (1. if b == word[place] else 0.) - dd[word[place], b]
                    w[place] = b
                    if len(set(w)) == len(w):
                        right += weight * moment(w)
            assert np.isclose(left - mean * moment(word), right)
            # second use of the equation: brackets among the letters only
            second = 0.
            for place in range(len(word)):
                for other in range(len(word)):
                    if other == place:
                        continue
                    rest = [w for k, w in enumerate(word) if k not in (place, other)]
                    # move (D X) to the right end, then its X^dagger to the left onto 'other'
                    others = [k for k in range(len(word)) if k != place]
                    sign = (-1)**(len(word) - 1 - place) * (-1)**(len(others) - 1 - others.index(other))
                    second += sign * row[word[place], word[other]] * moment(rest)
            assert np.isclose(left - mean * moment(word), len(word) * moment(word) - second)


def check_scale():
    """(26)-(27): the scaling identity for a two-point function b |u|^{-6} (c + log 1/|u|)^{-2}."""
    rng = np.random.default_rng(2)
    y1 = rng.uniform(-1, 1, size=(400, 4)) * .2 + np.array([.5, 0, 0, 0])
    y2 = rng.uniform(-1, 1, size=(400, 4)) * .2 - np.array([.5, 0, 0, 0])

    def value(r):
        u = np.linalg.norm(y1 - y2, axis=1) * r
        return r**8 * np.mean(u**-6. * (3 - np.log(u))**-2.)               # G(r), with dy = r^8 dy'

    for r in (.3, .05):
        h = 1e-5
        rdr = (value(r * (1 + h)) - value(r * (1 - h))) / (2 * h)
        hat = lambda t: value(np.exp(-t)) * np.exp(2 * t)
        t = -np.log(r)
        dt = (hat(t + h) - hat(t - h)) / (2 * h)
        assert np.isclose(rdr / r**2, 2 * hat(t) - dt, rtol=1e-6)          # last line of the proof
        # -sum_i d_i(y_i F_r) integrates to -8 G + r d_r G: use a smooth F in one variable per point
    tail = [value(np.exp(-t)) * np.exp(2 * t) * (3 + t)**2 for t in (20., 60.)]
    assert np.isclose(tail[0], tail[1], rtol=.05)                          # (16)
    x = np.linspace(-6, 6, 4001)
    f = np.exp(-(x - 1)**2)
    for r in (.7, 1.3):
        fr = lambda s: np.exp(-(x / s - 1)**2)
        eps = 1e-5
        lhs = x * np.gradient(fr(r), x, edge_order=2)
        rhs = -r * (fr(r * (1 + eps)) - fr(r * (1 - eps))) / (2 * r * eps)
        assert np.max(np.abs(lhs - rhs)) < 1e-4
    assert f.max() <= 1


def trajectory(delta, levels, start=0, amp=1.):
    """beta_s = x + s b0 log L + delta + sum of small holomorphic corrections."""
    x, ell = 60., B0 * LOGL
    xs = x + ell * np.arange(levels + 1)
    rad = xs / (1 + np.log(xs))**2
    beta = np.zeros(levels + 1, complex)
    beta[:] = xs + delta
    dsize = amp * np.exp(-np.log(np.log(xs))**2) / 40
    for _ in range(60):
        eta = (beta - xs) / rad
        corr = dsize[1:] * np.sin(eta[1:]) * np.cos(np.arange(levels))
        new = xs + delta
        new = new + np.concatenate([[0], np.cumsum(corr)])
        new[:start] = beta[:start]
        if np.max(np.abs(new - beta)) < 1e-13:
            break
        beta = new
    return beta


def check_trajectory():
    """(18), (19), (31)-(32) in a model of the recursion."""
    n = 6000
    h = 1e-3
    for delta in (0., .4):
        b = trajectory(delta, n).real
        db = ((trajectory(delta + h, n) - trajectory(delta - h, n)) / (2 * h)).real
        tail = np.array([np.max(np.abs(db[q:] - db[q])) for q in (0, 100, 1000)])
        assert np.all(db > .9) and np.all(db < 1.1) and tail[0] > tail[1] > tail[2]
        binf = db[-1]
        assert abs(db[0] - 1) < 1e-9 and abs(binf - 1) > 1e-5
        t = LOGL * np.arange(n + 1)
        for q in (1000, 2900):
            window = slice(q, 2 * q)
            left = np.sum(-2 * db[window] / b[window]) * LOGL
            kap = np.pi**2 / 3 * binf
            right = kap * (-2) * np.log(b[2 * q] / b[q])
            assert abs(left - right) < 2e-3 * abs(left)
            assert abs(np.log(b[2 * q] / b[q]) - np.log(2)) < 60. / (B0 * LOGL * q)
        assert np.isclose(B0 * t[-1] / b[-1], 1, atol=.06)
    # derivative of log G in the coupling: 2 b_N'/b_N - 2 b_q'/b_q for G = (b_N/b_q)^2 at fixed normalization
    up, down = trajectory(h, n).real, trajectory(-h, n).real
    mid = trajectory(0., n).real
    q = 50
    num = (2 * np.log(up[-1] / up[q]) - 2 * np.log(down[-1] / down[q])) / (2 * h)
    d = (up - down) / (2 * h)
    assert np.isclose(num, 2 * d[-1] / mid[-1] - 2 * d[q] / mid[q], rtol=1e-5)
    # the constants 398/399 and 400/399 from a Lipschitz constant 1/400
    lip = Q(1, 400)
    assert 1 / (1 - lip) == Q(400, 399)
    assert 1 - lip * Q(400, 399) == Q(398, 399) and 1 + lip * Q(400, 399) == Q(400, 399)
    # (17): the disk of radius r_q/2 is mapped into the disks of radius r_s
    for rq, rs in ((1., 1.), (1., 3.), (2., 50.)):
        assert rq / 2 + (rs - rq) / 4 <= rs
        assert Q(1, 8) * 1 + Q(1, 4) * Q(int(rq * 4) - 4, 4) <= Q(1, 4) * Q(int(rq * 4), 4)


def check_two_constants():
    """Lemma 6: the harmonic measure of the arc, and (20) on an example."""
    for kappa in (.02, .1, .3, .5):
        z = kappa * np.exp(1j * np.linspace(0, np.pi, 2001))
        w = 2 / np.pi * np.angle((1 + z) / (1 - z))
        assert np.all(w >= -1e-12) and np.max(w) <= 4 / np.pi * np.arctan(kappa) + 1e-12
        assert np.max(w) <= 2 * kappa
    arc = np.exp(1j * np.linspace(.01, np.pi - .01, 99))
    assert np.allclose(2 / np.pi * np.angle((1 + arc) / (1 - arc)), 1)
    x = np.linspace(-.99, .99, 199)
    assert np.allclose(np.angle((1 + x + 0j) / (1 - x)), 0)
    # f = eps sin(n z): small on the axis, of size eps e^{n} / 2 in the disk
    for n in (5, 20):
        eps = 1e-6
        big = eps * np.cosh(n)
        for kappa in (.05, .2, .5):
            assert eps * n <= eps**(1 - 2 * kappa) * big**(2 * kappa) / kappa


def check_uniqueness():
    """Proposition 1: b/t^2 solves no equation y' = c y + O(e^{-27t/10}), and (32) determines c and kappa."""
    t = np.linspace(20, 400, 2001)
    y = t**-2.
    dy = -2 * t**-3.
    ratio = dy / y
    assert ratio[0] < ratio[-1] < 0 and abs(ratio[-1]) < .01      # no constant c
    for kap, cc in ((3.3, 0.), (3.3, .01), (2.9, 0.)):
        val = []
        for big in (1e3, 1e4, 1e5):
            val.append(kap * (-2 * np.log(2)) + cc * big)
        target = -2 * np.pi**2 / 3 * np.log(2)
        good = np.isclose(kap, np.pi**2 / 3, rtol=5e-3) and cc == 0
        assert good == (max(abs(v - target) for v in val) < .02)


def check_exponents():
    """The arithmetic of (4), (14), (24), (25)."""
    assert 4 - 2 * Q(29, 10) == Q(-9, 5)                                     # two labels in different sets
    assert Q(29, 10) - Q(27, 10) > 0
    assert -Q(1, 3) + 1 - 1 == -Q(1, 3) and Q(1, 3) - 1 == -Q(2, 3)          # (14)
    # (14): the recursions with the forcing f_s = L^{-(1/3) N - (2/3) s}
    big = 3.**7
    eps = .01
    for n in (20, 60):
        force = lambda s: -(1 / 3 - eps) * n - (2 / 3 - 2 * eps) * s         # exponents of L
        z = np.zeros(n)
        carry = -np.inf
        for s in range(n - 1, -1, -1):
            carry = np.logaddexp((carry - .4) * np.log(big), force(s) * np.log(big)) / np.log(big)
            z[s] = carry
        assert np.all(z <= np.array([force(s) for s in range(n)]) + .1)
        four = [np.max(z[s:] + (.1 + eps) * (np.arange(s, n) - s)) for s in range(n)]
        three = [np.max(z[:s] - (1 - eps) * (s - np.arange(s))) for s in range(1, n)]
        assert max(four + three) <= -(1 / 3 - 3 * eps) * n + .2
        assert max(four + three) < -n / 4
    # (25): x_q e_q -> 0 faster than powers of log x_q; S = exp((log log x)^2)
    def size(lx, power):
        return (31 + 1 + power) * np.log(1 + lx) - np.log(lx)**2
    assert size(1e20, 5) < 0 and size(1e30, 5) < size(1e25, 5) < size(1e20, 5)
    # one loop: d(4/g^2)/dlog(1/a) = 3/pi^2 is dg/dlog(1/a) = -3 N g^3/(16 pi^2), N = 2
    g = .7
    assert np.isclose(-g**3 / 8 * 3 / np.pi**2, -3 * 2 * g**3 / (16 * np.pi**2))


if __name__ == '__main__':
    check_parity()
    check_scalars()
    check_motion()
    check_scale()
    check_trajectory()
    check_two_constants()
    check_uniqueness()
    check_exponents()
    print('PASS')

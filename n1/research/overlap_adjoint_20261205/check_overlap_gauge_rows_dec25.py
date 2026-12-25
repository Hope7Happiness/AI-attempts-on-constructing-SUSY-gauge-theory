"""Finite checks for overlap_gauge_rows_dec25.md.

Exact alias formulas of the flat gauge step against a direct minimization, and the sizes of the
rows for some sides, depths and smoothing indices. The bounds are proved in the note and are not
proved here. Claude Opus 5.6 (Anthropic) under Li Botao, 25 December 2026 UTC.
"""
import itertools
import math

import numpy as np

np.seterr(divide="ignore", over="ignore", invalid="ignore")     # spurious flags of matmul on macOS
COUNT = {}


def ok(name, good):
    if not bool(good):
        raise AssertionError(name)
    COUNT[name] = COUNT.get(name, 0) + 1


def reject(name, good):
    if bool(good):
        raise AssertionError("control not rejected: " + name)
    COUNT["control: " + name] = COUNT.get("control: " + name, 0) + 1


# --- symbols; momenta are arrays (..., 4) ---------------------------------------------------------

def v(z):
    return np.expm1(1j * z)


def sq(f, z):                                 # the continuation f(z) f(-z) of |f|^2
    return f(z) * f(-z)


def rail(L, z):                               # average of exp(ikz), 0 <= k < L, componentwise
    return sum(np.exp(1j * k * z) for k in range(L)) / L


def g(L, z):                                  # centered box average in four dimensions
    h = (L - 1) // 2
    return np.prod(sum(np.exp(1j * k * z) for k in range(-h, h + 1)) / L, axis=-1)


def aliases(L):
    h = (L - 1) // 2
    return np.array(list(itertools.product(range(-h, h + 1), repeat=4)))


def alias_sum(W, p, f, skip_zero=False):      # sum of f((p + 2 pi l) / W) over the aliases l
    al, tot = aliases(W), 0
    if skip_zero:
        al = al[al.any(axis=1)]
    size = max(1, 200000 // max(1, p.size))
    for i in range(0, len(al), size):
        l = al[i:i + size].reshape((-1,) + (1,) * (p.ndim - 1) + (4,))
        tot = tot + f((p + 2 * np.pi * l) / W).sum(axis=0)
    return tot


def pull(L, J, z):                            # q(z) without the factor L
    return rail(L, z) * g(L, z)[..., None] ** J


def step(L, J, k, D, p):                      # the recursion (3)
    return 1 / k + alias_sum(L, p, lambda z: sq(lambda y: pull(L, J, y), z) * D(z)) / L ** 2


def D0(z):
    return np.repeat(1 / np.sum(sq(v, z), axis=-1, keepdims=True), 4, axis=-1)


class Level:
    """The symbols of a level that has integrated the finer widths M = L^n."""

    def __init__(s, L, n, J, k):
        s.L, s.n, s.J, s.k, s.M = L, n, J, k, L ** n

    def noise(s, p):
        tot = np.zeros(p.shape, complex)
        for i in range(s.n):
            W = s.L ** i
            tot = tot + alias_sum(W, p, lambda z: sq(lambda y: pull(W, s.J, y), z)) / W ** 2
        return tot / s.k

    def Delta(s, p):
        return s.M ** 2 * np.sum(sq(v, p / s.M), axis=-1, keepdims=True)

    def lid(s, p):
        return sq(lambda y: pull(s.M, s.J, y), p / s.M)

    def drain(s, p):
        return s.noise(p) + alias_sum(
            s.M, p, lambda z: sq(lambda y: pull(s.M, s.J, y), z) * D0(z), True) / s.M ** 2

    def bulb(s, p):
        return s.lid(p) + s.Delta(p) * s.drain(p)

    def D(s, p):
        return s.lid(p) / s.Delta(p) + s.drain(p)

    def bend(s, p):
        halo = sq(lambda y: g(s.M, y), p / s.M) ** s.J
        return 1 / halo - np.sum(sq(v, p) * s.drain(p) / (s.lid(p) * s.bulb(p)), axis=-1)

    def lam(s, p):                            # (8)
        b = s.bulb(p)
        x, y = v(p) / b, v(-p) / b
        return (np.eye(4) * (s.Delta(p) / b)[..., None]
                - x[..., :, None] * y[..., None, :] / s.bend(p)[..., None, None])


class Rows:
    """The row (5), (10), (11) from level `fine` to level `coarse`."""

    def __init__(s, L, n, J, k):
        s.L, s.J, s.k = L, J, k
        s.f, s.c, s.al = Level(L, n, J, k), Level(L, n + 1, J, k), aliases(L)
        s.zero = [i for i, l in enumerate(s.al) if not l.any()][0]

    def q(s, z):
        return s.L * pull(s.L, s.J, z)

    def mu(s, p):
        Lm2 = s.L ** -2.0
        z = p / s.L
        tot = (sq(lambda y: g(s.L, y), z) ** s.J
               * np.mean(s.f.lid(z) + s.f.Delta(z) * s.f.drain(z), axis=-1))
        tot = tot + Lm2 * s.c.Delta(p)[..., 0] * alias_sum(
            s.L, p, lambda y: sq(lambda x: g(s.L, x), y) ** s.J * np.mean(s.f.D(y), axis=-1), True)
        s.last_s = tot
        return Lm2 * v(-p) / s.c.bulb(p) / (s.c.bend(p) * tot)[..., None]

    def plain(s, p, l, lam, mu):              # the formula (5), singular for l = 0 at p = 0
        z = (p + 2 * np.pi * l) / s.L
        d = s.f.D(z)
        return (s.L ** -4.0 * (d * s.q(-z))[..., :, None] * lam
                + (v(z) * (g(s.L, -z) ** s.J * np.mean(d, axis=-1))[..., None])[..., :, None]
                * mu[..., None, :])

    def all(s, p):
        lam, mu = s.c.lam(p), s.mu(p)
        A = [None if i == s.zero else s.plain(p, l, lam, mu) for i, l in enumerate(s.al)]
        rest = sum(s.q((p + 2 * np.pi * l) / s.L)[..., :, None] * A[i]
                   for i, l in enumerate(s.al) if i != s.zero)
        A[s.zero] = (np.eye(4) - lam / s.k - rest) / s.q(p / s.L)[..., :, None]
        return A, lam, mu


rng = np.random.default_rng(20261225)
PL = list(itertools.combinations(range(4), 2))


def curl(z):
    x, m = v(z), np.zeros((6, 4), complex)
    for i, (a, b) in enumerate(PL):
        m[i, b], m[i, a] = x[a], -x[b]
    return m


def gauge_form(D, z):                         # (4)
    E, x, y = 1 / D(z), v(z), v(-z)
    return np.diag(E) - np.outer(E * x, y * E) / np.sum(x * E * y)


# 1. The closed form (7) of the recursion.
for L, n, J, k in ((3, 1, 2, 2.0), (3, 2, 1, 0.7), (5, 1, 3, 1.3), (3, 1, 6, 5.0)):
    low, up = Level(L, n - 1, J, k), Level(L, n, J, k)
    p = rng.uniform(-3, 3, (3, 4)) + 0.05j * rng.uniform(-1, 1, (3, 4))
    ok("(7) solves the recursion", np.allclose(step(L, J, k, low.D, p), up.D(p), rtol=1e-11))
    ok("(8) is the form (4)", np.allclose(up.lam(p)[0], gauge_form(up.D, p[0]), rtol=1e-9))
    ok("(8) is transverse", abs(np.einsum("ij,ijk->ik", v(-p), up.lam(p))).max() < 1e-9)
z = rng.uniform(-3, 3, 4)
ok("the bare form is the curl", np.allclose(gauge_form(D0, z), curl(-z).T @ curl(z), rtol=1e-11))

for n in (1, 2):                               # the metric on two-forms, `pulse` in section 6
    up, p = Level(3, n, 2, 0.7), rng.uniform(-3, 3, (1, 4))
    b, e = up.bulb(p)[0], up.bend(p)[0]
    pulse = np.diag([1 / (e * b[i] * b[j]) for i, j in PL])
    ok("(8) is the curl form of pulse", np.allclose(curl(-p[0]).T @ pulse @ curl(p[0]), up.lam(p)[0], rtol=1e-10))

# 2. The row against a direct minimization over all fine potentials, in a random averaging.
def direct(R, p, tau):
    n = len(R.al)
    M, q, qs = np.zeros((4 * n, 4 * n), complex), [], []
    for i, l in enumerate(R.al):
        zl = (p + 2 * np.pi * l) / R.L
        M[4 * i:4 * i + 4, 4 * i:4 * i + 4] = R.L ** 4 * gauge_form(R.f.D, zl)
        q.append(np.diag(R.q(zl)) + np.outer(v(p), tau(zl, i)))
        qs.append(np.diag(R.q(-zl)) + np.outer(np.conj(tau(zl, i)), v(-p)))
    q, qs = np.hstack(q), np.vstack(qs)
    sol = np.linalg.lstsq(M + R.k * qs @ q, R.k * qs, rcond=1e-13)[0]
    return [sol[4 * i:4 * i + 4] for i in range(n)], R.k * (np.eye(4) - q @ sol)


for n, J, k in ((0, 2, 2.0), (1, 2, 0.8)):
    R = Rows(3, n, J, k)
    for p in (rng.uniform(-3, 3, 4), 0.2 * rng.uniform(-1, 1, 4)):
        A, lam, mu = R.all(p)
        coef = [rng.normal(size=4) + 1j * rng.normal(size=4) for _ in R.al]
        for tau in (lambda zl, i: np.zeros(4, complex), lambda zl, i: 0.1 * coef[i]):
            B, dual = direct(R, p, tau)
            ok("(8) is the coarse gradient of the minimum", np.allclose(dual, lam, atol=1e-7))
            err = max(abs(curl((p + 2 * np.pi * l) / 3) @ (A[i] - B[i])).max()
                      for i, l in enumerate(R.al))
            ok("the curl of the row is that of the minimizer", err * 9 < 1e-7)
        zs = [(p + 2 * np.pi * l) / 3 for l in R.al]
        ok("the constraint", np.allclose(sum(np.diag(R.q(y)) @ A[i] for i, y in enumerate(zs)),
                                         np.eye(4) - lam / k, atol=1e-10))
        ok("(5) holds for the principal alias too",
           np.allclose(A[R.zero], R.plain(p, np.zeros(4), lam, mu), rtol=1e-7))
        e = np.array([1, 0, 0, 0])
        P = p + 2*np.pi*e
        D = R.c.D(P)
        E, vp, vm = 1/D, v(P), v(-P)
        lam_shift = gauge_form(R.c.D, P)
        sigma_shift = sum(sq(lambda y:g(R.L,y), z)**R.J*np.mean(R.f.D(z)) for z in [(P+2*np.pi*m)/R.L for m in R.al])
        mu_shift = vm*E/(np.sum(vm*E*vp)*sigma_shift)
        C = [R.plain(P, a, lam_shift, mu_shift) for a in R.al]
        i, j = (next(m for m, l in enumerate(R.al) if tuple(l) == t) for t in ((0, 1, 0, -1), (1, 1, 0, -1)))
        ok("the row is periodic", np.allclose(C[i], A[j], rtol=1e-7, atol=1e-12))

# 3. Zero coarse momentum.
for L, n, J in ((3, 0, 3), (3, 1, 2), (5, 0, 4)):
    R = Rows(L, n, J, 1.5)
    A, lam, mu = R.all(np.full(4, 1e-9))
    ok("the principal alias is 1/L at zero", np.allclose(L * A[R.zero], np.eye(4), atol=1e-6))
    dirs = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [1, 1, 0, 0], [0.3, 0.2, -1, 0.5], [0.3, 1.2, -1, 0.5]])
    r = 0.05
    circ = r * np.exp(2j * np.pi * np.arange(16) / 16)[:, None, None] * dirs[None]
    A, lam, mu = R.all(circ)
    turn = np.exp(2j * np.pi * np.arange(16) / 16)[:, None, None, None]
    part = {m: (L * A[R.zero] * turn ** -m).mean(axis=0) for m in (-3, -2, -1, 0, 1)}
    ok("it is analytic there", np.allclose(part[0], np.eye(4), atol=1e-7)
       and all(abs(part[m]).max() < 1e-7 for m in (-3, -2, -1)))
    ok("its derivative is linear in the direction", abs(part[1]).max() > 1e-3 and np.allclose(
        [part[1][0] + part[1][1], part[1][1] + part[1][3]], [part[1][2], part[1][4]], atol=1e-7))
    raw = L ** -4.0 * (R.f.D(circ / L) * R.q(-circ / L))[..., :, None] * lam
    reject("the first term of (5) is analytic", np.allclose(raw.mean(axis=0)[0], raw.mean(axis=0)[1], atol=1e-3 / L))
    big, _, _ = R.all(np.array([0.08, 0.05, -0.06, 0.07]))
    small, _, _ = R.all(np.array([0.04, 0.025, -0.03, 0.035]))
    for i, l in enumerate(R.al):
        if l.any() and abs(l).sum() <= 2:
            order = math.log2(abs(big[i]).max() / abs(small[i]).max())
            ok("nonprincipal aliases vanish with order J+1", order > J * np.count_nonzero(l) + 0.9)

# 3b. Rooted averages: Lemma 7 for paths along the axes in the order 0, 1, 2, 3.
def path(L, J, z):                             # the row of tau
    w = np.ones(1)
    for _ in range(J):
        w = np.convolve(w, np.ones(L) / L)
    h, out, done = (len(w) - 1) // 2, [], 1
    for m in range(4):
        e = lambda t: np.exp(1j * z[..., m] * t)
        out.append(done * sum(a * (sum(e(t) for t in range(x)) - sum(e(t) for t in range(x, 0)))
                              for x, a in zip(range(-h, h + 1), w)))
        done = done * sum(a * e(x) for x, a in zip(range(-h, h + 1), w))
    return np.stack(np.broadcast_arrays(*out), axis=-1)


def rooted(R, p, A, spread=True):              # (17), or the phi that is zero away from the roots
    zs = [(p + 2 * np.pi * l) / R.L for l in R.al]
    psi = sum(np.einsum("...i,...ij->...j", path(R.L, R.J, z), a) for z, a in zip(zs, A))
    m = [g(R.L, z) ** (2 * R.J + 2) for z in zs]
    tot = sum(m)
    m = [x / tot if spread else R.L ** -4.0 + 0 * x for x in m]
    return [a + (v(z) * x[..., None])[..., :, None] * psi[..., None, :] for a, z, x in zip(A, zs, m)], psi


for L, J, k in ((3, 1, 1.5), (3, 2, 0.8), (5, 1, 2.0)):
    R = Rows(L, 0, J, k)
    p = rng.uniform(-3, 3, 4)
    zs = [(p + 2 * np.pi * l) / L for l in R.al]
    Q = [np.diag(R.q(z)) - np.outer(v(p), path(L, J, z)) for z in zs]
    A, lam, mu = R.all(p)
    new, psi = rooted(R, p, A)
    ok("Lemma 7: the constraint", np.allclose(sum(q @ a for q, a in zip(Q, new)), np.eye(4) - lam / k, atol=1e-10))
    reject("Lemma 7 without the gradient", np.allclose(sum(q @ a for q, a in zip(Q, A)), np.eye(4) - lam / k, atol=1e-3))
    f = rng.normal(size=len(zs)) + 1j * rng.normal(size=len(zs))
    ok("(16)", np.allclose(sum(x * q @ v(z) for x, q, z in zip(f, Q, zs)), v(p) * f.sum(), atol=1e-9))
    if L == 3:
        B, dual = direct(R, p, lambda z, i: -path(L, J, z))
        err = max(abs(curl(z) @ (a - b)).max() for z, a, b in zip(zs, new, B))
        ok("Lemma 7: it is a minimizer", np.allclose(dual, lam, atol=1e-7) and err * 9 < 1e-7)
    near = np.array([0.08, 0.05, -0.06, 0.07])
    pair = {}
    for spread in (True, False):
        far = 1 if spread else 64             # the first order of the control dominates closer to zero
        pair[spread] = [rooted(R, x, R.all(x)[0], spread)[0] for x in (near / far, near / far / 2)]
    for i, l in enumerate(R.al):
        if l.any() and abs(l).sum() <= 2:
            order = [math.log2(abs(pair[s][0][i]).max() / abs(pair[s][1][i]).max()) for s in (True, False)]
            ok("Lemma 7: the zeros have order J+1", order[0] > J + 0.9)
            ok("zeros of order one for the other gradient", 0.8 < order[1] < 1.2)
    t = np.array([1e-4, 0, 0, 0])
    A = R.all(t)[0]
    new, psi = rooted(R, t, A)
    ok("(18)", abs(psi[0] / 1e-4j - J * (L ** 2 - 1) / (24 * L ** 2)) < 1e-4)
    ok("Lemma 7: the value at zero", np.allclose(L * new[R.zero], np.eye(4), atol=1e-3))

# 4. Uniform sizes: the bound (13) and the rows (2). The same momenta are used for all sides.
POINTS = rng.uniform(-np.pi, np.pi, (12, 4)) + 0.03j * rng.uniform(-1, 1, (12, 4))
for L, n, pts in ((3, 0, 12), (5, 0, 12), (7, 0, 12), (3, 1, 12), (5, 1, 1)):
    R = Rows(L, n, 3, 2.0)
    A, _, _ = R.all(POINTS[:pts])
    w = [L * (1 + abs(l).sum()) * np.prod(1.0 + abs(l)) ** 3 for l in R.al]
    size = np.max([abs(a).max(axis=(1, 2)) * x for a, x in zip(A, w)], axis=0)
    if (L, n) == (3, 0):
        first, dens = size, abs(R.last_s)
    ok("(13) is uniform in the side and the depth", np.all(size < 2 * first[:pts]))
    ok("the denominator s is uniform", np.all(abs(R.last_s) > dens[:pts] / 3))

for L, J in ((15, 2), (15, 3)):                # the decay in the alias, along one axis
    R, p = Rows(L, 0, J, 2.0), np.array([1.1, -0.7, 0.4, 2.0])
    lam, mu = R.c.lam(p), R.mu(p)
    m = np.arange(1, (L + 1) // 2)
    size = L * np.array([abs(R.plain(p, np.array([i, 0, 0, 0]), lam, mu)).max() for i in m])
    spread = [np.ptp(np.log(size * (1.0 + m) ** e)) for e in (J, J + 1, J + 2)]
    ok("the exponent of (13) along an axis", spread[1] < math.log(3))
    reject("one power more in (13)", spread[2] < math.log(4))
    reject("one power less in (13)", spread[0] < math.log(4))


def row_sum(L, J, orders, n=4, c=0.05, root=False):
    """max over some fine u and pairs of indices of the weighted sum over v of |Delta^j A(u,v)|."""
    R = Rows(L, 0, J, 2.0)
    grid = 2 * np.pi * (np.arange(n) - n // 2) / n
    p = np.stack(np.meshgrid(*[grid] * 4, indexing="ij"), axis=-1) + 1e-7
    A, _, _ = R.all(p)
    if root:
        A, _ = rooted(R, p, A)
    out = {}
    pos = np.arange(n)
    for order in orders:
        best = 0.0
        for u in ((0, 0, 0, 0), ((L - 1) // 2, 1, 0, -1)):
            tot = 0
            for a, l in zip(A, R.al):
                y = (p + 2 * np.pi * l) / L
                tot = tot + a * (np.exp(1j * (y @ np.array(u))) * v(y)[..., 0] ** order)[..., None, None]
            ker = tot
            for ax in range(4):
                F = np.exp(-1j * np.outer(pos, grid)) / n
                ker = np.moveaxis(np.tensordot(F, ker, axes=(1, ax)), 0, ax)
            dist = np.minimum(pos, n - pos)
            d = sum(np.meshgrid(*[dist] * 4, indexing="ij"))
            best = max(best, (np.exp(c * d)[..., None, None] * abs(ker)).sum(axis=(0, 1, 2, 3)).max())
        out[order] = best * L ** (1 + order)
    return out


for J, sides, factor, root in ((2, (3, 5, 7), 2.5, False), (2, (3, 5, 7), 2.5, True), (4, (5, 7), 2, False)):
    table = {L: row_sum(L, J, range(J), root=root) for L in sides}
    for L in sides:
        print("rooted" if root else "plain ", "J", J, "L", L, {j: round(float(x), 1) for j, x in table[L].items()})
    for j in range(J):
        vals = [table[L][j] for L in sides]
        ok("(2): L^(1+j) times the row sum is comparable", max(vals) < factor * min(vals))
        if J == 2:
            reject("(2) with one power less", vals[-1] / sides[-1] > 0.95 * vals[0] / sides[0])
for name, n in COUNT.items():
    print(f"{n:5d}  {name}")
print("PASS")

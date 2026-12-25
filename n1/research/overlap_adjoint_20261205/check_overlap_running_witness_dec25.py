"""Finite checks for overlap_running_witness_dec25.md.

They test identities and finite models. They do not test an estimate of the packets.
Claude Opus 5.6 (Anthropic) under Li Botao, 25 December 2026 UTC.
"""
from itertools import permutations, product
import math

import numpy as np

# matmul on some platforms raises false floating point flags; every result is compared below
np.seterr(divide="ignore", over="ignore", invalid="ignore")
COUNT = {}


def ok(name, value, tol):
    value = float(np.max(np.abs(value)))
    if not value <= tol:  # also catches nan
        raise AssertionError(f"{name}: {value:.3e} > {tol:.1e}")
    COUNT[name] = COUNT.get(name, 0) + 1


def reject(name, value, tol):
    value = float(np.max(np.abs(value)))
    if not value > tol:
        raise AssertionError(f"control not rejected, {name}: {value:.3e} <= {tol:.1e}")
    COUNT["control: " + name] = COUNT.get("control: " + name, 0) + 1


PAULI = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]),
         np.array([[1, 0], [0, -1]], complex)]
I2, O2 = np.eye(2), np.zeros((2, 2))
J2 = np.array([[0, 1], [-1, 0]])
# direction 0 is the direction of the insertion
GAM = [np.block([[O2, I2], [I2, O2]]).astype(complex)]
GAM += [np.block([[O2, -1j * s], [1j * s, O2]]) for s in PAULI]
G5 = np.diag([1, 1, -1, -1]).astype(complex)
ONE = np.eye(4).astype(complex)
CH = -np.block([[J2, O2], [O2, J2]]) @ G5          # words §1: C = -J_spin Gamma
CI = np.linalg.inv(CH)
PP, PM = (ONE + G5) / 2, (ONE - G5) / 2
MP, MM = CH @ PP, CH @ PM
AX = [CH @ x @ G5 for x in GAM]
INS = 0.5j * GAM[0] @ G5                           # the matrix g of (8)


def slash(p):
    return sum(p[m] * GAM[m] for m in range(4))


def algebra(rng):
    """The six singlets, equation (8), and the three values of the test (9)."""
    for m, x in enumerate(GAM):
        ok("Clifford", x @ x - ONE, 1e-13)
        ok("chirality anticommutes", x @ G5 + G5 @ x, 1e-13)
        ok("C gamma symmetric", (CH @ x).T - CH @ x, 1e-13)
        ok("C gamma gamma5 antisymmetric", AX[m].T + AX[m], 1e-13)
        reject("C gamma antisymmetric", (CH @ x).T + CH @ x, 1e-3)
    ok("C antisymmetric", CH.T + CH, 1e-13)
    ok("C commutes with gamma5", CH @ G5 - G5 @ CH, 1e-13)
    basis = np.array([b.ravel() for b in [MP, MM] + AX])
    ok("six independent fields", np.linalg.matrix_rank(basis) - 6, 0)
    ok("insertion matrix", CI @ (0.5j * CH @ GAM[0] @ G5) - INS, 1e-13)
    for _ in range(5):
        p = rng.normal(size=4)
        dinv = np.linalg.inv(0.5j * slash(p))
        ok("free graph", dinv + 2j * slash(p) / (p @ p), 1e-12)
        da = -dinv @ INS @ dinv
        dp = -dinv @ (0.5j * GAM[0]) @ dinv
        ok("(8): dK/da = -dK/dp0 gamma5", da + dp @ G5, 1e-11)
        reject("(8) without gamma5", da + dp, 1e-3)

    def test(change, h=1e-5):
        """(9) for R(p,a) = -D dK D, from central differences at zero."""
        def r(p0, a):
            return change(0.5j * p0 * GAM[0] + a * INS, a)
        ra = (r(0, h) - r(0, -h)) / (2 * h)
        rp = (r(h, 0) - r(-h, 0)) / (2 * h)
        return np.trace(np.linalg.inv(INS) @ ra + 2j * GAM[0] @ rp) / 4

    ok("test on the insertion", test(lambda d, a: 0.7 * a * INS) - 0.7, 1e-9)
    ok("test on a wave", test(lambda d, a: -0.4 * d), 1e-9)
    for _ in range(5):
        u, v, b = (rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)) for _ in range(3))
        ok("test on U K + K V + B", test(lambda d, a: -d @ u - v @ d - d @ b @ d), 1e-7)
        reject("test on U K alone, first term",
               np.trace(np.linalg.inv(INS) @ (INS @ u)) / 4, 1e-6)


def fock(rng):
    """Pole (1)-(2) with an axial pair, on one color and four modes."""
    dim = 16
    create = []
    for i in range(4):
        x = np.zeros((dim, dim), complex)
        for s in range(dim):
            if not (s >> i) & 1:
                x[s | (1 << i), s] = (-1) ** bin(s % (1 << i)).count("1")
        create.append(x)
    remove = [x.conj().T for x in create]
    spin = np.block([[J2, O2], [O2, J2]])
    lett = [sum((PP @ spin)[i, k] * create[k] + PM[i, k] * remove[k] for k in range(4))
            for i in range(4)]
    bra = np.zeros(dim)
    bra[3] = 1                                      # both plus modes are filled
    for i in range(4):
        ok("X^dagger kills the plus bra", bra @ lett[i].conj().T, 1e-13)
        for k in range(4):
            ok("CAR", lett[i] @ lett[k].conj().T + lett[k].conj().T @ lett[i]
               - (i == k) * np.eye(dim), 1e-13)
    for _ in range(4):
        th = rng.uniform(0.2, 1.2)
        w = rng.normal(size=4)
        w /= np.linalg.norm(w)
        su2 = w[0] * I2 + 1j * sum(w[m + 1] * PAULI[m] for m in range(3))
        fr = np.vstack([math.cos(th) * I2, math.sin(th) * su2])      # a paired filled plane
        proj = fr @ fr.conj().T
        a1 = sum(fr[k, 0] * create[k] for k in range(4))
        a2 = sum(fr[k, 1] * create[k] for k in range(4))
        vac = np.zeros(dim)
        vac[0] = 1
        ket = a1 @ a2 @ vac
        big = -((ONE - proj) @ PM + proj @ PP)
        n0 = ONE - (ONE - proj) @ PM - proj @ PP
        for sb in (0.5j * CH @ GAM[0] @ G5, CH):
            pair = -0.5 * sum(sb[i, k] * lett[i] @ lett[k] for i in range(4) for k in range(4))
            for i in range(4):
                cc = lett[i].conj().T @ pair - pair @ lett[i].conj().T
                ok("commutator with the pair", cc + sum(sb[i, k] * lett[k] for k in range(4)), 1e-12)

            def graph(a):
                psi = ket + a * pair @ ket + a * a / 2 * pair @ pair @ ket
                m = np.array([[bra @ lett[i] @ lett[k] @ psi for k in range(4)] for i in range(4)])
                return m / (bra @ psi) @ CH
            ok("M K = N", big @ graph(0) - n0, 1e-12)
            h = 1e-5
            fd = (graph(h) - graph(-h)) / (2 * h)
            ok("dK for M -> M + a N C^-1 b",
               big @ fd + n0 @ CI @ sb @ graph(0), 1e-8)


def wilson(k):
    s = np.einsum("...m,mab->...ab", np.sin(k), np.array(GAM))
    return 1j * s + ((1 - np.cos(k)).sum(-1) - 1.0)[..., None, None] * ONE


def height(k):
    return np.sqrt((np.sin(k) ** 2).sum(-1) + ((1 - np.cos(k)).sum(-1) - 1.0) ** 2)


def free(k):
    return 0.5 * (ONE + wilson(k) / height(k)[..., None, None])


def vertex(q, p):
    wq, wp, xq, xp, half = height(q), height(p), wilson(q), wilson(p), (q + p) / 2
    out = []
    for n in range(4):
        v = (1j * np.cos(half[..., n])[..., None, None] * GAM[n]
             + np.sin(half[..., n])[..., None, None] * ONE)
        vd = np.conj(np.swapaxes(v, -1, -2))
        out.append(0.5 * (v - xq @ vd @ xp / (wq * wp)[..., None, None])
                   / (wq + wp)[..., None, None])
    return out


def paired(p, k, matrix, e):
    """The paired term of gauge (2) for a free overlap operator, with the insertion e*matrix."""
    q = p + k
    np_, nq = ONE - free(p), ONE - free(q)
    g = e * matrix
    mp, mq = free(p) + np_ @ g, free(q) + nq @ g
    dd = np.linalg.solve(np_, mp)
    mi, ni = np.linalg.inv(mq), np.linalg.inv(np_)
    out = 0
    for x, y in zip(vertex(q, p), vertex(p, q)):
        out = out - ni @ (y - y @ g) @ mi @ (x - x @ g + x @ dd)
    return out / (4 * (np.sin(k / 2) ** 2).sum(-1))[..., None, None]


def shell(d, matrix, dirs):
    x, w = np.polynomial.legendre.leggauss(4)
    lo, hi = math.log(d), math.log(2 * d)
    ins = kin = 0
    for r, ww in zip(np.exp((x + 1) / 2 * (hi - lo) + lo), w * (hi - lo) / 2):
        k = r * dirs
        zero, h = np.zeros_like(k), 1e-4 * r
        da = (paired(zero, k, matrix, h) - paired(zero, k, matrix, -h)) / (2 * h)
        e0 = np.array([h, 0, 0, 0])
        dp = (paired(zero + e0, k, matrix, 0.) - paired(zero - e0, k, matrix, 0.)) / (2 * h)
        tr = lambda m: np.trace(m, axis1=-2, axis2=-1).real.mean() / 4
        ins += ww * r ** 4 * tr(np.linalg.inv(matrix) @ da)
        kin += ww * r ** 4 * tr(np.linalg.inv(0.5j * GAM[0]) @ dp)
    c = 8 * 2 * math.pi ** 2 / (2 * math.pi) ** 4
    return c * ins, c * kin


def loop(rng):
    """The logarithm of one shell for the mass and for the axial insertion."""
    q, p = rng.normal(size=(3, 4)), rng.normal(size=(3, 4))
    ward = sum(2 * np.sin((q - p)[:, n] / 2)[:, None, None] * v for n, v in enumerate(vertex(q, p)))
    ok("Ward identity of the vertex", ward - free(q) + free(p), 1e-12)
    v = rng.normal(size=(150, 4))
    v /= np.linalg.norm(v, axis=1)[:, None]
    dirs = np.concatenate([np.roll(v, c, axis=1) * np.array(s) for c in range(4)
                           for s in ((1, 1, 1, 1), (-1, 1, 1, 1), (1, -1, -1, -1), (-1, -1, -1, -1))])
    target = 3 / math.pi ** 2 * math.log(2)
    for d in (0.1, 0.05):
        a, b = shell(d, ONE, dirs)
        ok("mass logarithm 3/pi^2", (a - b) / target - 1, 0.02)
        reject("mass logarithm without the wave", a / target - 1, 0.2)
    old = None
    for d in (0.2, 0.1, 0.05):
        a, b = shell(d, INS, dirs)
        if old is not None:
            ok("axial shells decrease", abs(a - b) / old, 0.4)
        old = abs(a - b)
        reject("axial logarithm without the wave", a / target, 0.2)
    ok("no axial logarithm", old / target, 1.5e-3)


def pfaffian4(m):
    return m[0, 1] * m[2, 3] - m[0, 2] * m[1, 3] + m[0, 3] * m[1, 2]


def wick(b1, b2, s):
    return -1.5 * np.einsum("ac,rs,ar,cs->", b1, b2, s, s)


def witness(rng):
    """(21), (26), (27), (28) and the recovery of the mixed function."""
    x = rng.normal(size=4)
    r2 = x @ x
    s = slash(x) @ CI
    ok("free covariance antisymmetric", (slash(-x) @ CI).T + s, 1e-12)
    ok("(21) mass", wick(MP, MM, s) - 3 * r2, 1e-10)
    ok("(21) equal charges", [wick(MP, MP, s), wick(MM, MM, s)], 1e-10)
    tab = np.array([[wick(a, b, s) for b in AX] for a in AX])
    ok("(21) axial", tab - 6 * (2 * np.outer(x, x) - r2 * np.eye(4)), 1e-10)
    # (27) against the full Wick rule with three colors and a general covariance
    sg = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
    b1, b2 = MP + 0.3 * AX[1], MM - 0.7 * AX[2]
    tot = 0
    for a, b in product(range(3), repeat=2):
        for i, j, k, l in product(range(4), repeat=4):
            c = b1[i, j] * b2[k, l] / 4
            if c == 0 or a != b:
                continue
            cov = np.zeros((4, 4), complex)          # Wick ordering: no pairing inside a field
            cov[0, 2], cov[0, 3], cov[1, 2], cov[1, 3] = sg[i, k], sg[i, l], sg[j, k], sg[j, l]
            tot += c * pfaffian4(cov)
    ok("(27) from the Pfaffian rule", tot - wick(b1, b2, sg), 1e-10)
    for _ in range(6):
        q, t = (rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)) for _ in range(2))
        one = np.block([[O2, q], [q.T, O2]])
        two = np.block([[O2, q], [t, O2]])
        for cov, fn in ((one, ok), (two, reject)):
            fn("(26) Fierz identity, class I", sum(wick(a, a, cov) for a in AX) + 4 * wick(MP, MM, cov),
               1e-10 if fn is ok else 1e-3)
        ok("(26) both charge orders", wick(MP, MM, one) - wick(MM, MP, one), 1e-10)
        # class II
        x = rng.normal(size=4)
        f, mp, mm = (rng.normal() + 1j * rng.normal() for _ in range(3))
        cov = (slash(x) * f + mp * PP + mm * PM) @ CI
        neg = (slash(-x) * f + mp * PP + mm * PM) @ CI
        ok("class II covariance", neg.T + cov, 1e-12)
        r2 = x @ x
        ok("(28) mass", wick(MP, MM, cov) - 3 * r2 * f * f, 1e-9)
        ok("(28) equal charges", [wick(MP, MP, cov) + 3 * mp * mp, wick(MM, MM, cov) + 3 * mm * mm],
           1e-9)
        table = np.array([[wick(a, b, cov) for b in AX] for a in AX])
        ok("(28) axial", table - 6 * f * f * (2 * np.outer(x, x) - r2 * np.eye(4))
           - 6 * mp * mm * np.eye(4), 1e-9)
        ratio = 4 * np.outer(x, x) / r2 * wick(MP, MM, cov)
        ok("(26) class II, off the diagonal", (table - ratio)[~np.eye(4, dtype=bool)], 1e-9)
        reject("(26) class II on the diagonal", np.diag(table - ratio), 1e-3)
        reject("class I identity with a mass", np.trace(table) + 4 * wick(MP, MM, cov), 1e-3)
        # (29): the function of opposite charges from the fields with a general matrix Z
        z = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
        k = np.array([[wick(a, b, cov) for b in (MP, MM)] for a in (MP, MM)])
        w = np.array([[wick(a, b, cov) for b in (z[0, 0] * MP + z[0, 1] * MM, z[1, 0] * MP + z[1, 1] * MM)]
                      for a in (z[0, 0] * MP + z[0, 1] * MM, z[1, 0] * MP + z[1, 1] * MM)])
        zi = np.linalg.inv(z)
        ok("recovery of K from Z K Z^T", zi @ w @ zi.T - k, 1e-8)
        reject("K without undoing Z", w - k, 1e-3)


def prescriptions(rng):
    """Proof of Theorem 3 (b): no matrix Z' turns the free axial function into one of a class."""
    pairs = [(i, j) for i in range(4) for j in range(i, 4)]
    rows = []
    for i, j in pairs:
        n = np.zeros((4, 4))
        n[i, j] = n[j, i] = 1
        rows.append((2 * n - np.trace(n) * np.eye(4)).ravel())
    ok("class I: N is determined by the form", np.linalg.matrix_rank(np.array(rows)) - 10, 0)
    for _ in range(4):
        zi = np.linalg.inv(rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)))
        for m, n in ((0, 1), (1, 3)):
            left = np.outer(zi[m], zi[n]) + np.outer(zi[n], zi[m])
            ok("class II: rank two", np.linalg.matrix_rank(left) - 2, 0)
        u = rng.normal(size=(6, 4))
        big = [zi @ (2 * np.outer(x, x) - x @ x * np.eye(4)) @ zi.T for x in u]
        ok("trace of the pulled back function", [np.trace(b) - (2 * x @ zi.T @ zi @ x - x @ x
           * np.trace(zi.T @ zi)) for b, x in zip(big, u)], 1e-9)
        reject("class I for a general matrix", [np.trace(b) for b in big], 1e-3)
        reject("class II for a general matrix", [b[0, 1] for b in big], 1e-3)


def pfaffian(m):
    if not len(m):
        return 1
    out = 0
    for j in range(1, len(m)):
        if m[0, j] != 0:
            keep = [k for k in range(1, len(m)) if k != j]
            out += (-1) ** (j - 1) * m[0, j] * pfaffian(m[np.ix_(keep, keep)])
    return out


def fourpoint():
    """Theorem 4: the connected function of four free bilinears at one configuration."""
    pts = [np.array(v, float) for v in ((0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 1))]
    mats = [MP, MM, MP, MM]

    def s(i, j):
        u = pts[i] - pts[j]
        return slash(u) @ CI / (u @ u) ** 2
    chains = 0
    for o in ((0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 1, 3)):
        m = ONE
        for a in range(4):
            m = m @ mats[o[a]] @ s(o[a], o[(a + 1) % 4])
        chains -= 3 * np.trace(m)
    entries = [[(i, k, b[i, k] / 2) for i in range(4) for k in range(4) if b[i, k] != 0] for b in mats]
    full = 0
    for col in product(range(3), repeat=4):
        for e in product(*entries):
            legs = [(n, col[n], e[n][h]) for n in range(4) for h in range(2)]
            m = np.zeros((8, 8), complex)
            for a in range(8):
                for b in range(a + 1, 8):
                    if legs[a][0] != legs[b][0] and legs[a][1] == legs[b][1]:
                        m[a, b] = s(legs[a][0], legs[b][0])[legs[a][2], legs[b][2]]
            full += np.prod([x[2] for x in e]) * pfaffian(m)

    def two(i, j):
        return wick(mats[i], mats[j], s(i, j))
    parts = two(0, 1) * two(2, 3) + two(0, 2) * two(1, 3) + two(0, 3) * two(1, 2)
    ok("Theorem 4: three traces", chains + 1 / 12, 1e-12)
    ok("Theorem 4: Pfaffian minus pairs", full - parts + 1 / 12, 1e-12)
    reject("Theorem 4: a Gaussian field", full - parts, 1e-2)


def symmetry():
    """Lemma 1: the vector representation is irreducible, and the pair flips have no fixed vector."""
    mats = []
    for perm in permutations(range(4)):
        for sg in product((1, -1), repeat=4):
            m = np.zeros((4, 4))
            for i in range(4):
                m[perm[i], i] = sg[i]
            if round(np.linalg.det(m)) == 1:
                mats.append(m)
    ok("order of the group", len(mats) - 192, 0)
    ok("commutant of dimension one", np.mean([np.trace(m) ** 2 for m in mats]) - 1, 1e-12)
    flips = [np.diag(s) for s in product((1, -1), repeat=4) if np.prod(s) == 1]
    ok("no vector fixed by pair flips", sum(flips), 0)
    small = [m for m in mats if m[0, 0] == 1]
    fixed = sum(small) / len(small)
    ok("one vector fixed by the stabilizer of an axis", np.trace(fixed) - 1, 1e-12)


def summation(rng):
    """§3: summation by parts for sample histories, and the tail (6)."""
    ell, b0 = 1.3, 0.9
    for x in (1e4, 1e6):
        s = lambda y: math.exp(math.log(math.log(y)) ** 2)
        grid = np.linspace(math.log(math.log(x)), math.log(math.log(x)) + 12, 200001)
        f = np.exp(-grid ** 2 + grid)
        v0, tail = grid[0], np.trapezoid(f, grid)
        ok("(6) tail", max(0, tail * (2 * v0 - 1) * s(x) / math.log(x) - 1), 0)
        ok("(6) tail has this size", 1 - tail * (2 * v0 - 1) * s(x) / math.log(x), 0.25)
        n = 40000
        xs = x + ell * np.arange(n + 2)
        ss = np.exp(np.log(np.log(xs)) ** 2)
        bounded = rng.uniform(-1, 1, n + 3)
        e = np.diff(bounded)[:n + 1] + rng.choice([-1, 1], n + 1) / ss[:n + 1]
        beta = x + np.concatenate([[0], np.cumsum(b0 + e)])
        u = b0 + np.diff(rng.uniform(-1, 1, n + 2))
        partial = np.cumsum(u / beta[1:]) - np.log(beta[1:] / beta[0])
        allowed = 8 / x + np.sum(1 / (xs * ss)) + np.sum(3 / xs ** 2)
        ok("(7) ratio of the couplings", np.max(np.abs(partial)) / allowed, 1)
        wrong = np.cumsum((u - 0.1 * b0) / beta[1:]) - np.log(beta[1:] / beta[0])
        reject("(7) with another coefficient", np.max(np.abs(wrong)) / allowed, 1)
        axial = np.cumsum((u - b0) / beta[1:])
        ok("(12) no main term", np.max(np.abs(axial)) / allowed, 1)


def readings(rng):
    """§5: two normalizations of one tangent, and (15)-(20) for two mixing charges."""
    n, depth, big = 6, 60, 9.0
    rho = np.zeros(n)
    rho[0] = 1                                       # the reading at zero momentum
    maps = []
    for j in range(depth):
        t = np.zeros((n, n))
        t[1:, 1:] = rng.normal(size=(n - 1, n - 1)) / big / 3
        t[1:, 0] = 0.1 * rng.normal(size=n - 1)
        t[0, 0] = 1 + 0.5 / (20 + j)
        maps.append(t)
    first, second = rho.copy(), rho.copy()
    first[1:] = 0.2 * rng.normal(size=n - 1)
    second[1:] = 0.2 * rng.normal(size=n - 1)
    start = np.zeros(n)
    start[0] = 1
    vals = []
    for read in (first, second):
        col, prod, seq = start / (read @ start), 1 / (1 / (read @ start)), []
        for j in reversed(range(depth)):
            new = maps[j] @ col
            lam = read @ new
            col, prod = new / lam, prod * lam
            seq.append((prod, rho @ col))
        vals.append(seq)
    for (p1, r1), (p2, r2) in zip(*vals):
        ok("(13) product times intrinsic reading", p1 * r1 - p2 * r2, 1e-10)
    eps = 0.3 * np.exp(-0.5 * np.arange(depth))
    lam = 1 + 0.5 / (20 + np.arange(depth))
    sx = np.array([[0, 1], [1, 0]])
    full = np.eye(2)
    for l, e in zip(lam, eps):
        full = full @ ((l - e) * np.eye(2) + e * sx) / l
    part, dist = np.eye(2), []
    for l, e in zip(lam, eps):
        part = part @ ((l - e) * np.eye(2) + e * sx) / l
        dist.append(np.max(np.abs(np.linalg.solve(part, full) - np.eye(2))))
    ok("(15) fixes the mass operator", full @ np.ones(2) - 1, 1e-12)
    ok("(20) pure chirality at short distance", dist[-20], 1e-6)
    reject("(20) without the matrix G", np.linalg.inv(full)[0, 1], 1e-2)


def main():
    rng = np.random.default_rng(20261225)
    algebra(rng)
    fock(rng)
    witness(rng)
    prescriptions(rng)
    fourpoint()
    symmetry()
    summation(rng)
    readings(rng)
    loop(rng)
    for name in sorted(COUNT):
        print(f"{COUNT[name]:5d}  {name}")
    print("PASS")


if __name__ == "__main__":
    main()

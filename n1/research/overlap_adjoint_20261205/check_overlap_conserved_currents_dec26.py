"""Finite checks for overlap_conserved_currents_dec26.md.

Run: python3 -I -B -W error check_overlap_conserved_currents_dec26.py

Free amplitudes are polynomials in independent spinors (la, lt) and (mu, mt) of two particles.
Their ranks are computed at random points over prime fields.  A rank at a point is a lower bound of the
rank over the rational functions, so the kernels found are upper bounds; explicit currents attain them.
"""
from fractions import Fraction as Q
from itertools import permutations, product
import random

import numpy as np

COUNT = 0


def check(ok, text):
    global COUNT
    COUNT += 1
    if not ok:
        raise SystemExit("FAILED: " + text)


PRIMES = (2**61 - 1, 998244353)
I = (0, 1)
S3 = ((0, 0), (0, 1), (1, 1))
SECTORS = ("++", "--", "+-", "-+")
VEC = [(d, e) for d in I for e in I]          # vector index: undotted, dotted
EPS = ((0, 1), (-1, 0))


def rank(rows, p):
    """Rank over the field with p elements."""
    m = [[x % p for x in r] for r in rows]
    r = 0
    ncol = len(m[0])
    for c in range(ncol):
        piv = next((i for i in range(r, len(m)) if m[i][c]), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        inv = pow(m[r][c], p - 2, p)
        m[r] = [x * inv % p for x in m[r]]
        for i in range(r + 1, len(m)):
            f = m[i][c]
            if f:
                row = m[r]
                m[i] = [(x - f * y) % p for x, y in zip(m[i], row)]
        r += 1
        if r == len(m):
            break
    return r


def spinors(p):
    return [[random.randrange(1, p) for _ in I] for _ in range(4)]


def mom(la, lt):
    return [la[d] * lt[e] for d, e in VEC]


# ---------------------------------------------------------------- amplitudes of the fields
def letter(a, la, lt, hel):
    """Gluino letter a = 0,1 (undotted) or 2,3 (dotted) on a particle of helicity hel."""
    if a < 2:
        return la[a] if hel == "+" else 0
    return lt[a - 2] if hel == "-" else 0


def curv(a, la, lt, hel):
    """Six components of F: a < 3 undotted, a >= 3 dotted."""
    i, j = S3[a % 3]
    if a < 3:
        return la[i] * la[j] if hel == "+" else 0
    return lt[i] * lt[j] if hel == "-" else 0


BILINEARS = [(0, 1), (2, 3), (0, 2), (0, 3), (1, 2), (1, 3)]


def bilin(ab, s, h):
    a, b = ab
    la, lt, mu, mt = s
    return letter(a, la, lt, h[0]) * letter(b, mu, mt, h[1]) - letter(a, mu, mt, h[1]) * letter(b, la, lt, h[0])


def f_half(s, h):
    """24 fields F X; particle 1 is the gluon, particle 2 the gluino."""
    la, lt, mu, mt = s
    return [curv(a, la, lt, h[0]) * letter(b, mu, mt, h[1]) for a in range(6) for b in range(4)]


def f_three(s, h):
    return [bilin(ab, s, h) for ab in BILINEARS]


def f_ff(s, h):
    la, lt, mu, mt = s
    return [curv(a, la, lt, h[0]) * curv(b, mu, mt, h[1]) + curv(a, mu, mt, h[1]) * curv(b, la, lt, h[0])
            for a in range(6) for b in range(a, 6)]


def kxx(a, b, m, s, h):
    """X_a . d_m X_b"""
    la, lt, mu, mt = s
    return (letter(a, la, lt, h[0]) * letter(b, mu, mt, h[1]) * mom(mu, mt)[m]
            - letter(a, mu, mt, h[1]) * letter(b, la, lt, h[0]) * mom(la, lt)[m])


def total(s):
    la, lt, mu, mt = s
    return [x + y for x, y in zip(mom(la, lt), mom(mu, mt))]


def f_xx(s, h):
    out = [kxx(a, b, m, s, h) for a in range(4) for b in range(4) for m in range(4)]
    k = total(s)
    return out + [bilin(ab, s, h) * k[m] for ab in BILINEARS for m in range(4)]


# The divergence of j with components j^{d,e} is sum k_{d,e} j^{d,e}; the vector index of j is up.
def field_rank(fields, p, n):
    rows = []
    for h in SECTORS:
        for _ in range(n):
            rows.append(fields(spinors(p), h))
    return rank(rows, p)


def conserved(fields, p, n, sectors=SECTORS):
    rows = []
    for h in sectors:
        for _ in range(n):
            s = spinors(p)
            k = total(s)
            a = fields(s, h)
            rows.append([x * y % p for x in k for y in a])
    return len(rows[0]) - rank(rows, p)


def check_counts():
    for p in PRIMES:
        random.seed(11)
        # dimension three
        check(field_rank(f_three, p, 12) == 6, "six bilinears")
        check(conserved(f_three, p, 30) == 1, "one conserved bilinear current")
        # dimension seven halves
        check(field_rank(f_half, p, 20) == 24, "24 independent currents")
        check(conserved(f_half, p, 60) == 4, "four conserved currents of dimension 7/2")
        # dimension four
        nf = len(f_ff(spinors(p), "++"))
        nx = len(f_xx(spinors(p), "++"))
        rf, rx = field_rank(f_ff, p, 30), field_rank(f_xx, p, 40)
        check((nf, rf) == (21, 21), "21 fields F F")
        check((nx, rx) == (88, 48), "88 fields X dX with 40 null fields")
        cf = conserved(f_ff, p, 60) - 4 * (nf - rf)
        cx = conserved(f_xx, p, 110) - 4 * (nx - rx)
        check(cf == 4 and cx == 46, "conserved currents of dimension four: 4 + 46")


def check_half_by_sector():
    """The hand count in Theorem 1: F_{ab} X_c none, F_{ab} X_{dotted c} two."""
    p = PRIMES[0]
    random.seed(12)

    def part(cols):
        def fields(s, h):
            a = f_half(s, h)
            return [a[c] for c in cols]
        return fields
    same = [4 * a + b for a in range(3) for b in range(2)]
    mixed = [4 * a + b for a in range(3) for b in (2, 3)]
    check(conserved(part(same), p, 60, ("++",)) == 0, "F+ X+ : no conserved current")
    check(conserved(part(mixed), p, 60, ("+-",)) == 2, "F+ X- : two conserved currents")
    # explicit solution v = (eps^{a d} c^b + eps^{b d} c^a) eps^{dotted c, dotted d}
    for _ in range(5):
        la, lt, mu, mt = spinors(p)
        c = [random.randrange(p) for _ in I]
        k = total((la, lt, mu, mt))
        amp = [0] * 4
        for a, b, g in product(I, I, I):
            for m, (d, e) in enumerate(VEC):
                amp[m] += (EPS[a][d] * c[b] + EPS[b][d] * c[a]) * EPS[g][e] * la[a] * la[b] * mt[g]
        check(sum(x * y for x, y in zip(amp, k)) % p == 0, "explicit conserved current of dimension 7/2")
        check(all(x % p for x in amp), "its amplitude is not zero")


# ---------------------------------------------------------------- the explicit basis in dimension four
def upper(v):
    """Raise a vector index (d,e) with the two epsilon tensors, so that k_{de} v^{de} is the pairing."""
    out = [0] * 4
    for m, (d, e) in enumerate(VEC):
        for n, (dd, ee) in enumerate(VEC):
            out[m] += EPS[d][dd] * EPS[e][ee] * v[n]
    return out


def basis_dim4(s, h):
    """Components (4 values) of all explicit conserved currents."""
    la, lt, mu, mt = s
    k = total(s)
    out = []
    # improvements d_rho Sigma^{[mu rho]}
    for ab in BILINEARS:
        b = bilin(ab, s, h)
        for m in range(4):
            for r in range(m + 1, 4):
                v = [0] * 4
                v[m] = k[r] * b
                v[r] = -k[m] * b
                out.append(v)
    # Theta^F_{mu nu} = F_{(ab)} F_{(dotted ab)}, one current for each nu
    for d, e in VEC:
        v = []
        for a, c in VEC:
            fu = lambda x, y, hh, i, j: x[i] * x[j] if hh == "+" else 0
            fd = lambda x, y, hh, i, j: y[i] * y[j] if hh == "-" else 0
            v.append(fu(la, lt, h[0], a, d) * fd(mu, mt, h[1], c, e) + fd(la, lt, h[0], c, e) * fu(mu, mt, h[1], a, d))
        out.append(upper(v))
    # Theta^X_{mu nu}: symmetrised X_a (d - d) X_{dotted} in both index pairs
    for d, e in VEC:
        v = []
        for a, c in VEC:
            t = 0
            for (x, y) in ((a, d), (d, a)):
                for (u, w) in ((c, e), (e, c)):
                    m = VEC.index((y, w))
                    t += kxx(x, 2 + u, m, s, h) + kxx(2 + u, x, m, s, h)
            v.append(t)
        out.append(upper(v))
    # Phi^+ and Phi^-
    for off in (0, 2):
        for a, b in S3:
            v = [kxx(off + a, off + b, m, s, h) + kxx(off + b, off + a, m, s, h) for m in range(4)]
            out.append(upper(v))
    return out


def check_basis():
    for p in PRIMES:
        random.seed(13)
        rows, imp = [], []
        for h in SECTORS:
            for _ in range(40):
                s = spinors(p)
                k = total(s)
                b = basis_dim4(s, h)
                check(all(sum(x * y for x, y in zip(k, v)) % p == 0 for v in b), "explicit currents are conserved")
                swapped = basis_dim4(s[2:] + s[:2], h[::-1])
                sign = [-1] * 36 + [1] * 4 + [-1] * 10
                check(all((x - e * y) % p == 0 for v, w, e in zip(b, swapped, sign) for x, y in zip(v, w)),
                      "statistics of the two particles")
                for m in range(4):
                    rows.append([v[m] for v in b])
                    imp.append([v[m] for v in b[:36]])
        check(len(rows[0]) == 50 and rank(rows, p) == 50, "50 independent explicit currents")
        check(rank(imp, p) == 36, "36 independent improvements modulo null fields")


# ---------------------------------------------------------------- symmetric conserved tensors
PAIRS = [(i, j) for i in range(4) for j in range(i, 4)]


def symmetric_count(fields, nullity, p, n):
    rows = []
    for h in SECTORS:
        for _ in range(n):
            s = spinors(p)
            k = total(s)
            a = fields(s, h)
            for nu in range(4):
                row = []
                for i, j in PAIRS:
                    c = (k[i] if j == nu else 0) + (k[j] if i == nu and i != j else 0)
                    row += [c * x % p for x in a]
                rows.append(row)
    return len(rows[0]) - rank(rows, p) - 10 * nullity


def check_symmetric():
    p = PRIMES[0]
    random.seed(14)
    check(symmetric_count(f_ff, 0, p, 60) == 1, "one symmetric conserved tensor for F")
    check(symmetric_count(f_xx, 40, p, 55) == 7, "seven symmetric conserved tensors for X")
    # sum_rho c_{[mu rho] nu; i} d_rho O_i symmetric in mu, nu.  Unknown c: 6*4 for each label i.
    asym = [(m, r) for m in range(4) for r in range(m + 1, 4)]

    def comp(col, m, r, nu, sig):
        (a, b), n0, s0 = col
        if n0 != nu or s0 != sig:
            return 0
        return 1 if (m, r) == (a, b) else -1 if (m, r) == (b, a) else 0
    # one scalar label
    cols = [(ab, nu, 0) for ab in asym for nu in range(4)]
    rows = [[comp(c, m, r, nu, 0) - comp(c, nu, r, m, 0) for c in cols] for m in range(4) for nu in range(4) for r in range(4)]
    check(len(cols) - rank(rows, p) == 0, "no symmetric improvement with a scalar")
    # the vector label R_sigma, with d_rho R_sigma independent, and modulo the trace d.R
    cols = [(ab, nu, sg) for ab in asym for nu in range(4) for sg in range(4)]
    full, traceless = [], []
    for m in range(4):
        for nu in range(4):
            diff = {(r, sg): [comp(c, m, r, nu, sg) - comp(c, nu, r, m, sg) for c in cols]
                    for r in range(4) for sg in range(4)}
            full += diff.values()
            for (r, sg), row in diff.items():
                if r != sg:
                    traceless.append(row)
                elif r:
                    traceless.append([x - y for x, y in zip(row, diff[(0, 0)])])
    check(len(cols) - rank(full, p) == 0, "no symmetric improvement if d.R is not zero")
    check(len(cols) - rank(traceless, p) == 6, "six symmetric improvements if d.R vanishes")
    # b Theta' = Theta' b^T for all traceless symmetric Theta' only for b = number
    rows = []
    for i, j in PAIRS:
        for sign in ((1,) if i != j else (0,)):
            th = np.zeros((4, 4), dtype=int)
            if i != j:
                th[i, j] = th[j, i] = 1
            elif i < 3:
                th[i, i], th[i + 1, i + 1] = 1, -1
            for m in range(4):
                for nu in range(4):
                    row = np.zeros((4, 4), dtype=int)
                    row[nu, :] += th[m, :]
                    row[m, :] -= th[nu, :]
                    rows.append([int(x) for x in row.ravel()])
    check(16 - rank(rows, p) == 1, "b is a number")


# ---------------------------------------------------------------- two-point functions
def two_point_rows(u, p):
    """Rows: 24 fields at 0; columns: v in C^4 x V_{7/2}.  Entry: d_m <O(x) O'(0)> at x = u, up to a common
    power of det u.  <X_a X_{db}> = u_{a db}/D^2, <F_{ab} F_{dc dd}> = (u_{a dc} u_{b dd} + u_{a dd} u_{b dc})/D^3."""
    uu = {VEC[i]: u[i] for i in range(4)}
    det = (uu[0, 0] * uu[1, 1] - uu[0, 1] * uu[1, 0]) % p
    dd = {(0, 0): uu[1, 1], (1, 1): uu[0, 0], (0, 1): -uu[1, 0], (1, 0): -uu[0, 1]}    # d det / d u_{de}

    def glu(a, b):                      # value and gradient of the numerator; degree of the denominator is 3
        if (a < 3) == (b < 3):
            return 0, [0] * 4
        if a >= 3:
            a, b = b, a
        i, j = S3[a]
        c, d = S3[b - 3]
        val = uu[i, c] * uu[j, d] + uu[i, d] * uu[j, c]
        grad = []
        for m in VEC:
            g = 0
            for (x, y) in (((i, c), (j, d)), ((i, d), (j, c))):
                g += (x == m) * uu[y] + (y == m) * uu[x]
            grad.append(g)
        return val, grad

    def fer(a, b):
        if (a < 2) == (b < 2):
            return 0, [0] * 4
        if a >= 2:
            key = (b, a - 2)
        else:
            key = (a, b - 2)
        return uu[key], [int(m == key) for m in VEC]
    rows = []
    for a2 in range(6):
        for b2 in range(4):
            row = []
            for i, m in enumerate(VEC):
                for a in range(6):
                    g, dg = glu(a, a2)
                    for b in range(4):
                        f, df = fer(b, b2)
                        # numerator of the gradient of g f / det^5, times det^6
                        row.append(((dg[i] * f + g * df[i]) * det - 5 * g * f * dd[m]) % p)
            rows.append(row)
    return rows


def check_two_point():
    for p in PRIMES:
        random.seed(15)
        rows = []
        for _ in range(6):
            rows += two_point_rows([random.randrange(1, p) for _ in range(4)], p)
        check(len(rows[0]) == 96 and rank(rows, p) == 92, "two-point functions leave four currents")
        # the kernel is the span of the supercurrent and its mirror; d/du_{de} carries an upper index,
        # so the vector index of the solution is lowered
        sols = []
        for g0 in I:
            v = [0] * 96
            w = [0] * 96
            for (a, b), g, (m, (d, e)) in product(S3, I, enumerate(VEC)):
                mult = 1 if a == b else 2
                sym = EPS[a][d] * (b == g0) + EPS[b][d] * (a == g0)
                v[24 * m + 4 * S3.index((a, b)) + 2 + g] += mult * sym * EPS[g][e]
                sym = EPS[a][e] * (b == g0) + EPS[b][e] * (a == g0)
                w[24 * m + 4 * (3 + S3.index((a, b))) + g] += mult * sym * EPS[g][d]
            for x in (v, w):
                cols = [upper([x[24 * m + r] for m in range(4)]) for r in range(24)]
                sols.append([cols[r][m] for m in range(4) for r in range(24)])
        check(rank(sols, p) == 4, "four explicit supercurrent components")
        check(all(sum(x * y for x, y in zip(r, v)) % p == 0 for r in rows for v in sols), "they solve all tests")


def check_eigenvectors():
    """Corollary 3 in a model: the exact tests are perturbed, the four lowest eigenvectors converge."""
    rng = np.random.default_rng(16)
    rows = []
    for _ in range(6):
        u = rng.normal(size=4) + 1j * rng.normal(size=4)
        u /= np.linalg.norm(u)
        rows.append(np.array(two_point_complex(u)))
    tests = np.concatenate(rows)
    tests /= np.linalg.norm(tests, axis=1).max()
    s = np.linalg.svd(tests, compute_uv=False)
    check(s[-5] > 1e-4 and s[-4] < 1e-13, "gap of the two-point form")
    kernel = np.linalg.svd(tests)[2][-4:].conj().T
    proj = np.einsum("ij,kj->ik", kernel, kernel.conj())
    noise = rng.normal(size=tests.shape) + 1j * rng.normal(size=tests.shape)
    noise /= np.linalg.norm(noise, 2)
    dist = []
    for eps in (1e-5, 1e-6, 1e-7):
        k = np.linalg.svd(tests + eps * noise)[2][-4:].conj().T
        dist.append(np.linalg.norm(np.einsum("ij,kj->ik", k, k.conj()) - proj, 2))
        check(dist[-1] <= 2 * eps / s[-5], "perturbation bound of the lowest space")
    check(dist[0] > 5 * dist[1] > 25 * dist[2] > 0, "linear convergence of the lowest space")


def two_point_complex(u):
    class Field:                         # reuse the exact routine with complex numbers
        def __rmod__(self, x):
            return x
    return two_point_rows(list(u), Field())


# ---------------------------------------------------------------- fluxes on letters
def check_fluxes():
    p = PRIMES[0]
    random.seed(17)
    # a quadrature that is exact for polynomials of degree 11: the 120 icosians
    pts = icosians()
    check(len(pts) == 120, "120 points")
    mean = np.einsum("ij,ik->jk", pts, pts) / 120
    check(np.abs(mean - np.eye(4) / 4).max() < 1e-14, "second moments")
    sigma = sigma_vectors()
    rng = np.random.default_rng(18)
    la, lt = rng.normal(size=2) + 1j * rng.normal(size=2), rng.normal(size=2) + 1j * rng.normal(size=2)
    # null vector k with k_{a da} = la_a lt_da
    kk = np.einsum("a,b->ab", la, lt)
    k = np.linalg.solve(np.array([s.ravel() for s in sigma]).T, kk.ravel())
    check(abs(np.sum(k * k)) < 1e-12, "null momentum")
    for rad in (0.7, 1.3):
        val = np.zeros((2, 2, 2), dtype=complex)
        for n in pts:
            x = rad * n
            phase = series(np.sum(k * x))
            xs = sum(x[m] * sigma[m] for m in range(4))
            r2 = np.sum(x * x)
            s = xs / r2**2
            ds = sum(n[m] * sigma[m] for m in range(4)) / r2**2 - 4 * np.sum(n * x) * xs / r2**3
            dx = np.sum(n * k)
            val += np.einsum("a,bc->abc", la * phase, ds) - np.einsum("b,ac->abc", la * dx * phase, s)
        val *= rad**3 / 120
        val = (val + np.swapaxes(val, 0, 1)) / 2
        check(np.abs(val + np.einsum("a,bc->abc", la, kk)).max() < 1e-11, "flux of Phi+ on a dotted letter")
    # amplitudes (5): flux on B_2 is the T_+ part of the curl of R, trace of the flux on R is d B_1
    for _ in range(5):
        la, lt, mu, mt = spinors(p)
        br = lt[0] * mt[1] - lt[1] * mt[0]
        an = mu[0] * la[1] - mu[1] * la[0]
        k = total((la, lt, mu, mt))
        for a, b in S3:
            curl = 0
            for e, f in product(I, I):
                curl += EPS[e][f] * (k[VEC.index((a, e))] * la[b] * mt[f] + k[VEC.index((b, e))] * la[a] * mt[f])
            check((curl - 2 * la[a] * la[b] * br) % p == 0, "curl of R")
        for b, e in VEC:
            tr = sum(EPS[d][a] * (mu[d] * la[a] * la[b] * lt[e] - la[d] * mu[a] * mu[b] * mt[e]) for d, a in product(I, I))
            check((tr - an * k[VEC.index((b, e))]) % p == 0, "vector part of the flux on R")
            check(an % p != 0 and br % p != 0, "nonzero")


def check_centred():
    """Translation and centred fluxes of Theta^F, Theta^X and R^0 on one letter, by the same quadrature."""
    pts, sigma = icosians(), sigma_vectors()
    rng = np.random.default_rng(20)
    la, lt = [rng.normal(size=2) + 1j * rng.normal(size=2) for _ in range(2)]
    k = np.linalg.solve(np.array([s.ravel() for s in sigma]).T, np.einsum("a,b->ab", la, lt).ravel())
    d = np.eye(4)
    # curvature letter F = k ^ e with k.e = 0
    e, w = rng.normal(size=4) + 0j, rng.normal(size=4)
    e = e - w * np.sum(k * e) / np.sum(k * w)
    curv0 = np.einsum("a,b->ab", k, e) - np.einsum("a,b->ab", e, k)
    down = np.array([s.conj() for s in sigma])       # X_a down[m]_{ab} X_db is a vector

    def tensors(x, plane=series):
        """Theta^F with F(0); Theta^X and R^0 with an undotted (0) or dotted (1) letter at 0, contracted once."""
        r2 = np.sum(x * x)
        wave = plane(np.sum(k * x))
        q = (d * r2 - 4 * np.einsum("a,b->ab", x, x)) / r2**3
        prop = (np.einsum("ac,bd->abcd", q, d) - np.einsum("ad,bc->abcd", q, d)
                - np.einsum("bc,ad->abcd", q, d) + np.einsum("bd,ac->abcd", q, d))
        t = np.einsum("ml,nlcd->mncd", curv0 * wave, prop)
        t = t + np.swapaxes(t, 0, 1)
        t = t - np.einsum("mn,llcd->mncd", d, t) / 4
        xs = np.einsum("m,mab->ab", x, np.array(sigma))
        s = xs / r2**2
        ds = np.array([sigma[m] / r2**2 - 4 * x[m] * xs / r2**3 for m in range(4)])
        # undotted letter at 0: X_db is contracted with it.  Dotted: X_a, with one exchange of letters
        cur = [np.einsum("mab,a,ncb->mnc", down, la, ds) - np.einsum("mab,n,a,cb->mnc", down, k, la, s),
               -(np.einsum("mab,n,b,ac->mnc", down, k, lt, s) - np.einsum("mab,b,nac->mnc", down, lt, ds))]
        vec = [np.einsum("mab,a,cb->mc", down, la, s) * wave, -np.einsum("mab,b,ac->mc", down, lt, s) * wave]
        return t, [(c + np.swapaxes(c, 0, 1)) * wave for c in cur], vec

    def flux(centre, rad, plane=series):
        """Integrals over the sphere of n_m T_mn, x_n n_m T_mn and n_m R_m."""
        out = None
        for n in pts:
            x = centre + rad * n
            t, cur, vec = tensors(x, plane)
            f = [np.einsum("m,m...->...", n, y) * rad**3 / 120 for y in [t] + cur + vec]
            f = f + [np.einsum("n,n...->...", x, y) for y in f[:3]]
            out = f if out is None else [y + z for y, z in zip(out, f)]
        return out
    # conservation: no flux through a small sphere away from the letter
    away = np.array([1.0, 0.3, -0.2, 0.4])
    size = min(np.abs(y).max() for y in [tensors(away)[0]] + tensors(away)[1] + tensors(away)[2])
    check(size > 0.1, "nonzero tensors")
    check(max(np.abs(y).max() for y in flux(away, 0.06, np.exp)) < 1e-13, "conservation away from the letter")
    ratio = []
    for rad in (0.7, 1.3):
        tr, trx0, trx1, ax0, ax1, ce, cex0, cex1 = flux(np.zeros(4), rad)
        trx, ax, cex = (trx0, trx1), (ax0, ax1), (cex0, cex1)
        unit = np.einsum("n,cd->ncd", k, curv0)
        lam = np.vdot(unit, tr) / np.vdot(unit, unit)
        check(abs(lam) > 0.1 and np.abs(tr - lam * unit).max() < 1e-11, "flux of Theta^F is a translation")
        check(np.abs(ce - 2 * lam * curv0).max() < 1e-11, "centred weight 2 of F")
        for kind, amp in ((0, la), (1, lt)):
            unit = np.einsum("n,c->nc", k, amp)
            lam = np.vdot(unit, trx[kind]) / np.vdot(unit, unit)
            check(abs(lam) > 0.1 and np.abs(trx[kind] - lam * unit).max() < 1e-11, "flux of Theta^X is a translation")
            check(np.abs(cex[kind] - 1.5 * lam * amp).max() < 1e-11, "centred weight 3/2 of X")
            c = np.vdot(amp, ax[kind]) / np.vdot(amp, amp)
            check(np.abs(ax[kind] - c * amp).max() < 1e-11, "flux of R on a letter is a number")
            ratio.append((c, lam))
    check(abs(ratio[0][0]) > 0.1 and all(abs(ratio[i][0] + ratio[i + 1][0]) < 1e-11 for i in (0, 2)), "opposite charges of R")
    check(all(abs(ratio[i][1] - ratio[0][1]) < 1e-11 for i in range(4)), "one normalization of Theta^X")
    check(all(abs(ratio[i][0] - ratio[i - 2][0]) < 1e-11 for i in (2, 3)), "no dependence on the radius")


def series(z):
    """exp(z) through order seven.  Order n is a harmonic polynomial of degree n if z = k.x with k.k = 0.  The other
    factors have degree at most four, so orders above four integrate to zero, and the quadrature is exact below."""
    t, out = 1.0, 1.0
    for n in range(1, 8):
        t = t * z / n
        out = out + t
    return out


def sigma_vectors():
    one = np.eye(2, dtype=complex)
    pauli = [np.array([[0, 1], [1, 0]], dtype=complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], dtype=complex)]
    return [1j * s for s in pauli] + [one]


def icosians():
    g = (1 + 5**0.5) / 2
    pts = set()
    for i in range(4):
        for s in (1.0, -1.0):
            v = [0.0] * 4
            v[i] = s
            pts.add(tuple(v))
    for s in product((0.5, -0.5), repeat=4):
        pts.add(s)
    for perm in permutations(range(4)):
        inv = sum(perm[i] > perm[j] for i in range(4) for j in range(i + 1, 4))
        if inv % 2:
            continue
        for s in product((1, -1), repeat=3):
            base = (s[0] * g / 2, s[1] * 0.5, s[2] / (2 * g), 0.0)
            pts.add(tuple(base[perm[i]] for i in range(4)))
    return np.array(sorted(pts))


# ---------------------------------------------------------------- representations of the finite group
def check_group():
    group = []
    for perm in permutations(range(4)):
        inv = sum(perm[i] > perm[j] for i in range(4) for j in range(i + 1, 4))
        for s in product((1, -1), repeat=4):
            if (-1) ** inv * s[0] * s[1] * s[2] * s[3] == 1:
                m = np.zeros((4, 4))
                for i in range(4):
                    m[perm[i], i] = s[i]
                group.append(m)
    check(len(group) == 192, "192 proper signed permutations")
    two = [(0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2)]
    basis = {1: [], -1: []}
    for sg in (1, -1):
        for a, b, c, d in two:
            f = np.zeros((4, 4))
            f[a, b], f[b, a], f[c, d], f[d, c] = 1, -1, sg, -sg
            basis[sg].append(f / 2)
    chars = []
    for m in group:
        v = np.trace(m)
        t = {}
        for sg in (1, -1):
            t[sg] = sum(np.sum(f * np.einsum("ij,jk,lk->il", m, f, m)) for f in basis[sg])
        chars.append((v, t[1], t[-1]))
    v, tp, tm = np.array(chars).T
    m2 = np.array([np.einsum("ij,ji->", m, m) for m in group])

    def mult(a, b):
        x = np.sum(a * b) / 192
        check(abs(x - round(x)) < 1e-9, "integral multiplicity")
        return round(x)
    one = np.ones(192)
    check([mult(x, x) for x in (v, tp, tm)] == [1, 1, 1], "V, T+, T- irreducible")
    check([mult(v, tp), mult(v, tm), mult(tp, tm), mult(tp, one), mult(tm, one), mult(v, one)] == [0] * 6, "inequivalent")
    sym0 = (v * v + m2) / 2 - 1                                  # (1,1)
    check(mult(sym0, sym0) == 2 and mult(sym0, one) == 0, "(1,1) has two parts, no invariant")
    check(mult(sym0, tp) == mult(sym0, tm) == 0, "(1,1) has no two-form")
    check(mult(v * v, one) == 1 and mult(tp * v, v) == 1 and mult(tm * v, v) == 1, "couplings")
    # (2,0), (0,2): symmetric traceless squares of T+-
    t2 = {1: [], -1: []}
    for m in group:
        for sg in (1, -1):
            r = np.array([[np.sum(f * np.einsum("ij,jk,lk->il", m, g, m)) for g in basis[sg]] for f in basis[sg]])
            t2[sg].append((np.trace(r) ** 2 + np.einsum("ij,ji->", r, r)) / 2 - 1)
    for sg in (1, -1):
        w = np.array(t2[sg])
        check([mult(w, one), mult(w, tp), mult(w, tm), mult(w, v)] == [0] * 4, "(2,0) has no scalar, two-form or vector")
    # (3/2,1/2) + (1/2,3/2) = T+ x V + T- x V - 2 V
    for t in (tp, tm):
        w = t * v - v
        check(mult(w, w) == 1 and mult(w, v) == 0 and mult(w, one) == 0, "(3/2,1/2) irreducible of dimension 8")
    # V0/N and V2/N of (9) of the algebra note
    v0 = 2 * one + np.array(t2[1]) + np.array(t2[-1]) + 3 * sym0 + tp + tm
    v2 = 2 * v + (tp * v - v) + (tm * v - v)
    check(round(v0.max()) == 45 and round(v2.max()) == 24, "dimensions 45 and 24")
    check([mult(v0, one), mult(v0, tp), mult(v0, tm), mult(v2, v), mult(v2, one)] == [2, 1, 1, 2, 0], "multiplicities used")
    # the six symmetric improvements that exist if d.R vanishes are T+ + T-, with no invariant tensor
    asym = [(m, r) for m in range(4) for r in range(m + 1, 4)]
    full = np.zeros((4, 4, 4, 4, 96))
    for i, (m, r) in enumerate(asym):
        for nu in range(4):
            for sg in range(4):
                full[m, r, nu, sg, 16 * i + 4 * nu + sg], full[r, m, nu, sg, 16 * i + 4 * nu + sg] = 1, -1
    diff = full - np.swapaxes(full, 0, 2)
    diff = diff - np.einsum("rs,mtntc->mrnsc", np.eye(4), diff) / 4
    sing, right = np.linalg.svd(diff.reshape(256, 96))[1:]
    kernel = np.einsum("mrnsc,kc->mrnsk", full, right[-6:]) / 2**0.5
    check(sing[-7] > 0.1 and sing[-6] < 1e-12, "six tensors")
    ch = np.array([np.einsum("mrnsk,ma,rb,nc,sd,abcdk->", kernel, g, g, g, g, kernel, optimize=True) for g in group])
    check(np.abs(ch - tp - tm).max() < 1e-9 and mult(ch, one) == 0, "they are the two kinds of two-forms")
    v3 = v + 2 * one
    check(mult(v * v3, one) == 1, "one invariant line in C^4 x V_3")


# ---------------------------------------------------------------- eigenvalues and exponents
def check_arithmetic():
    rng = random.Random(19)
    cases = [tuple(Q(rng.randrange(-30, 31), rng.randrange(1, 9)) for _ in range(3)) for _ in range(20)]
    content = {"phi": (0, 2, 0), "bar": (0, 0, 2), "lam": (1, 1, 0), "lbar": (1, 0, 1), "X": (2, 0, 0)}
    for kc, xi, up in cases + [(Q(2), Q(1), Q(0)), (Q(-2), Q(1), Q(0)), (Q(0), Q(1), Q(0))]:
        # weights of the letters F, X_a, X_da under the centred flux of xi Theta^F + up Theta^X - c R
        weight = (2 * xi, Q(3, 2) * up - kc / 2, Q(3, 2) * up + kc / 2)
        eig = {n: sum(m * w for m, w in zip(c, weight)) for n, c in content.items()}
        check((eig["phi"], eig["bar"], eig["X"]) == (3 * up - kc, 3 * up + kc, 4 * xi), "(10) from the letters")
        check((eig["lam"], eig["lbar"]) == (2 * xi + Q(3, 2) * up - kc / 2, 2 * xi + Q(3, 2) * up + kc / 2), "(10) for Lambda")
        check(eig["phi"] + eig["bar"] - 8 * up == -2 * up, "equation (12)")
        # selection rules: left minus right of the double contraction, with up = 0, xi = 1
        weight = (Q(2), -kc / 2, kc / 2)
        eig = {n: sum(m * w for m, w in zip(c, weight)) for n, c in content.items()}
        for first, second, value in (("phi", "phi", Q(4)), ("phi", "bar", 4 - 2 * kc), ("bar", "phi", 4 + 2 * kc)):
            check(eig["X"] + eig[first] - eig[second] == value, "factors in Lemma 9")
        if abs(kc) == 2:
            check(eig["phi"] * eig["bar"] == -4, "the exceptional channel has a charge")
        else:
            check(eig["X"] + eig["phi"] - eig["bar"] != 0 != eig["X"] + eig["bar"] - eig["phi"], "no exception")
    # exponents of L^K relative to a_q^2, and of a_q
    outer_main = Q(101, 100) - 4
    outer_err = -Q(1, 3) - 4
    inner_err = -1 - Q(1, 3)
    check(max(outer_main, outer_err) < -2 and inner_err < -Q(1, 3) + Q(1, 10**9), "powers of L^K")
    check(2 + Q(14, 5) - Q(1, 8) > 2 + Q(5, 2), "middle term, power of a_q")
    check(Q(14, 5) - Q(1, 10) > Q(5, 2), "Lemma 5 and Lemma 6")
    check(1 - Q(1, 10) > Q(1, 2) and Q(5, 4) > Q(1, 2), "Lemma 9")
    # components of dimension w' in Lemma 4: sizes a_q^{w'-w-1/8} tend to zero for w' > w
    for w in (Q(3), Q(7, 2)):
        check(min(wp - w for wp in (Q(3), Q(7, 2), Q(4)) if wp > w) > Q(1, 8), "higher components vanish")
    # (22) with B' = 4 gives tau^{-3}, which is smaller than tau^{-2}
    taus = [10.0**k for k in range(2, 7)]
    check(all(1 / (3 * t**3) < 0.01 * t**-2 for t in taus), "contradiction with the logarithm")


def main():
    check_counts()
    check_half_by_sector()
    check_basis()
    check_symmetric()
    check_two_point()
    check_eigenvectors()
    check_fluxes()
    check_centred()
    check_group()
    check_arithmetic()
    print("PASS", COUNT, "comparisons")


if __name__ == "__main__":
    main()

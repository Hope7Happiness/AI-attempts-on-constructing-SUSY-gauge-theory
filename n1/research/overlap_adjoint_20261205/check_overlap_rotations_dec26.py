#!/usr/bin/env python3
"""Finite checks for overlap_rotations_dec26.md.

Characters, exponents, matrices and explicit free examples.  No limit, no estimate of the cited
packets and no interacting correlation function is tested.
"""
import itertools
import math
from fractions import Fraction as Q

import numpy as np

RNG = np.random.default_rng(20261226)
N_OK = 0


def ok(cond, name):
    global N_OK
    if not bool(cond):
        raise SystemExit("FAIL " + name)
    N_OK += 1


def close(a, b, tol=1e-10):
    a, b = np.asarray(a), np.asarray(b)
    return np.max(np.abs(a - b)) <= tol * (1 + np.max(np.abs(b)))


# ---------------------------------------------------------------- characters: K >= 4 (section 2)
def qmul(p, q):
    a, b, c, d = p
    e, f, g, h = q
    return np.array([a*e - b*f - c*g - d*h, a*f + b*e + c*h - d*g,
                     a*g - b*h + c*e + d*f, a*h + b*g - c*f + d*e])


def octahedral():
    out = []
    for i in range(4):
        for s in (1, -1):
            v = np.zeros(4); v[i] = s; out.append(v)
    out += [np.array(s) / 2 for s in itertools.product((1, -1), repeat=4)]
    for i, j in itertools.combinations(range(4), 2):
        for s, t in itertools.product((1, -1), repeat=2):
            v = np.zeros(4); v[i], v[j] = s, t; out.append(v / math.sqrt(2))
    return out


def chi(two_j, c):
    """Character of spin j at the unit quaternion with real part c (Chebyshev recursion)."""
    a, b = 1.0, 2 * c
    if two_j == 0:
        return a
    for _ in range(two_j - 1):
        a, b = b, 2 * c * b - a
    return b


def lattice_cover():
    conj = np.array([1, -1, -1, -1])
    elems = []
    for p in octahedral():
        for q in octahedral():
            m = np.array([qmul(qmul(p, e), q * conj) for e in np.eye(4)]).T
            if close(np.abs(m).max(axis=0), 1, 1e-9):
                elems.append((p[0], q[0], m))
    return elems


def characters():
    G = lattice_cover()
    ok(len(octahedral()) == 48 and len(G) == 384, "double cover has 384 elements")
    ok(all(abs(np.linalg.det(m) - 1) < 1e-9 for _, _, m in G), "proper")
    ok(all(abs(np.trace(m) - 4 * a * b) < 1e-9 for a, b, m in G), "vector character")
    dim = {}
    for t1, t2 in itertools.product(range(0, 9), repeat=2):
        if (t1 + t2) % 2 == 0:
            n = sum(chi(t1, a) * chi(t2, b) for a, b, _ in G) / len(G)
            ok(abs(n - round(n)) < 1e-8, "multiplicity is an integer")
            dim[t1, t2] = round(n)
    ok(dim[0, 0] == 1, "trivial representation")
    low = [k for k, n in dim.items() if n and k != (0, 0)]
    Kmin = Q(min(sum(k) for k in low), 2)
    ok(Kmin == 4, "lowest spin with an invariant vector is K=4")
    ok(all(dim[k] == 0 for k in dim if 0 < sum(k) <= 6), "none for K=1,2,3")
    ok(dim[4, 4] == 1, "the quartic harmonic occurs in (2,2)")
    # without the permutations K=2 is allowed: the example of a constant gradient
    signs = [(a, b) for a, b, m in G if close(np.abs(np.diag(m)), 1, 1e-9)]
    n2 = sum(chi(2, a) * chi(2, b) for a, b in signs) / len(signs)
    ok(round(n2) == 3, "even sign changes alone allow K=2")
    return Kmin


# ---------------------------------------------------------------- Lemma 1: tubes and rotation angles
def delta(z, mu, sign=1):
    perp = np.delete(z, mu)
    return sign * z[mu].real - np.linalg.norm(perp.imag)


def tubes():
    for _ in range(4000):
        x = RNG.normal(size=4)
        mu, nu = RNG.choice(4, 2, replace=False)
        al, be = RNG.uniform(-7, 7), RNG.uniform(-4, 4)
        z = x.astype(complex)
        c, s = np.cos(al + 1j * be), np.sin(al + 1j * be)
        z[mu], z[nu] = c * x[mu] - s * x[nu], s * x[mu] + c * x[nu]
        best = max(delta(z, k, sg) for k in range(4) for sg in (1, -1))
        rho = math.hypot(x[mu], x[nu])
        ok(best >= rho * math.exp(-abs(be)) / math.sqrt(2) * (1 - 1e-9), "(3)")
        two = max(delta(z, k, sg) for k in (mu, nu) for sg in (1, -1))
        ok(two <= rho * math.exp(-abs(be)) * (1 + 1e-9), "(3) has the right exponent")
    # Casimir: sum of X^2 over six planes is -j(j+2) on harmonics; test on (x1+i x2)^j and x1x2x3x4
    ok(casimir({(1, 1, 1, 1): Q(1)}) == {(1, 1, 1, 1): Q(-24)}, "Casimir j=4")
    p = {(2, 0, 0, 0): Q(1), (0, 2, 0, 0): Q(-1)}
    ok(casimir(p) == {k: -8 * v for k, v in p.items()}, "Casimir j=2")
    p = {(3, 0, 0, 0): Q(1), (1, 2, 0, 0): Q(-3)}
    ok(casimir(p) == {k: -15 * v for k, v in p.items()}, "Casimir j=3")


# exact polynomials in four variables: {exponents: coefficient}
def padd(*ps):
    out = {}
    for c, p in ps:
        for k, v in p.items():
            out[k] = out.get(k, 0) + c * v
    return {k: v for k, v in out.items() if v != 0}


def pmul(p, q):
    out = {}
    for k, v in p.items():
        for l, w in q.items():
            m = tuple(a + b for a, b in zip(k, l))
            out[m] = out.get(m, 0) + v * w
    return {k: v for k, v in out.items() if v != 0}


def pd(p, i):
    out = {}
    for k, v in p.items():
        if k[i]:
            m = list(k); m[i] -= 1
            out[tuple(m)] = v * k[i]
    return out


def var(i):
    return {tuple(int(j == i) for j in range(4)): Q(1)}


def rot(p, r, s):
    return padd((1, pmul(var(r), pd(p, s))), (-1, pmul(var(s), pd(p, r))))


def casimir(p):
    return padd(*[(1, rot(rot(p, r, s), r, s)) for r, s in itertools.combinations(range(4), 2)])


# ---------------------------------------------------------------- Step 3: the extremal vector is cyclic
def spin(two_j):
    j = two_j / 2
    m = np.arange(j, -j - 1, -1)
    jp = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1)
    return np.diag(m), jp


def rank_orbit(ops, v, nmax):
    span = [v / np.linalg.norm(v)]
    i = 0
    while i < len(span) and len(span) <= nmax:
        for o in ops:
            w = o.dot(span[i])
            for _ in range(2):
                for u in span:
                    w = w - u * u.dot(w)
            n = np.linalg.norm(w)
            if n > 1e-7:
                span.append(w / n)
        i += 1
    return len(span)


def extremal():
    for t1, t2 in itertools.product(range(0, 6), repeat=2):
        if (t1 + t2) % 2 or t1 + t2 == 0:
            continue
        d1, d2 = t1 + 1, t2 + 1
        z1, p1 = spin(t1)
        z2, p2 = spin(t2)
        I1, I2 = np.eye(d1), np.eye(d2)
        Jz = np.kron(z1, I2) + np.kron(I1, z2)
        Jp = np.kron(p1, I2) + np.kron(I1, p2)
        boost = np.kron(z1, I2) - np.kron(I1, z2)
        v = np.zeros(d1 * d2); v[d2 - 1] = 1                # |j1,j1>|j2,-j2>
        ok(close(boost.dot(v), (t1 + t2) / 2 * v), "extremal eigenvalue is j1+j2")
        ok(np.sum(np.abs(np.diag(boost) - (t1 + t2) / 2) < 1e-9) == 1, "extremal vector is unique")
        ok(rank_orbit([Jz, Jp, Jp.T], v, d1 * d2) == d1 * d2, "rotations of the extremal vector span")
    # not every vector is cyclic: a vector of one total spin is not
    z, p = spin(2)
    J = np.kron(p, np.eye(3)) + np.kron(np.eye(3), p)
    Jz = np.kron(z, np.eye(3)) + np.kron(np.eye(3), z)
    v = np.zeros(9); v[0] = 1
    ok(rank_orbit([Jz, J, J.T], v, 9) == 5, "highest vector spans only J=2")


# ---------------------------------------------------------------- Steps 4 and 5: null rotations, exponents
def mink(p, q):                      # coordinates (p+, p-, p1, p2), m^2 = p+p- - pperp^2
    return (p[0] * q[1] + p[1] * q[0]) / 2 - p[2] * q[2] - p[3] * q[3]


def null_rot(v):
    v = np.asarray(v, float)
    m = np.eye(4)
    m[2, 0], m[3, 0] = v
    m[1, 0] = v.dot(v)
    m[1, 2], m[1, 3] = 2 * v
    return m


def boost(b):
    return np.diag([math.exp(-b), math.exp(b), 1, 1])


def measure_and_exponents(Kmin):
    for _ in range(50):
        p, q = RNG.normal(size=(2, 4))
        n = null_rot(RNG.normal(size=2))
        b = RNG.uniform(-2, 2)
        ok(close(mink(n.dot(p), n.dot(q)), mink(p, q), 1e-9), "(10) preserves the metric")
        ok(close(mink(boost(b).dot(p), boost(b).dot(q)), mink(p, q), 1e-9), "boost preserves the metric")
        v = RNG.normal(size=2)
        ok(close(boost(b).dot(null_rot(v)).dot(boost(-b)), null_rot(math.exp(b) * v), 1e-9),
           "(10) raises the boost eigenvalue by one")
        # Jacobian of (p+, pperp) at fixed m^2: dp+/p+ d^2pperp is invariant
        jac = np.linalg.det(np.array([[1, 0, 0], [v[0], 1, 0], [v[1], 0, 1]]))
        ok(close(jac, 1), "invariant measure")
    # vector components: the eigenvalues of the boost are 1, 0, 0, -1, and null rotations only raise
    D = np.diag([-1, 1, 0, 0])
    for v in ((1, 0), (0, 1)):
        Y = (null_rot(1e-5 * np.array(v)) - null_rot(-1e-5 * np.array(v))) / 2e-5
        ok(close(D.dot(Y) - Y.dot(D), Y, 1e-6), "[B,Y]=Y")
    uv = 6 - Q(14, 5)
    ok(uv == Q(16, 5), "(8)")
    for a in (1, 0, -1):
        ok(Kmin + 2 * a + 2 > uv, "(13) fails for K>=4, a=%d" % a)
        ok(Kmin + 2 * a > 0, "no mass on p+=0")
    ok(2 + 2 * -1 + 2 <= uv and 2 + 2 * 0 + 2 > uv, "K=2 would leave the component a=-1")
    ok(3 + 2 * -1 + 2 <= uv, "K=3 would not be excluded")
    # (12): the integral has the power t^{-(K+2a+2)}
    for n in (2, 4, 6):
        f = [integral12(n, t, 1.0) for t in (0.004, 0.002)]
        ok(abs(math.log(f[1] / f[0]) / math.log(2) - (n + 2)) < 2e-3, "(12) power")
        # direct integral over the plane perpendicular to the boost
        t = 1.3
        ok(close(direct12(n, t, 0.7), integral12(n, t, 0.7), 1e-6), "(12) transverse integral")


def integral12(n, t, m):
    u = np.linspace(-14, 14, 20001) - math.log(t)
    p = np.exp(u)
    return 2 * math.pi / t * np.sum(p ** (n + 1) * np.exp(-t / 2 * (p + m * m / p))) * (u[1] - u[0])


def direct12(n, t, m):
    u = np.linspace(-9, 6, 1501)
    s = np.linspace(-18, 9, 1801)                            # log of pperp^2
    P, R2 = np.exp(u)[:, None], np.exp(s)[None, :]
    f = P ** n * np.exp(-t / 2 * (P + (m * m + R2) / P)) * math.pi * R2
    return f.sum() * (u[1] - u[0]) * (s[1] - s[0])


# ---------------------------------------------------------------- Lemma 3
def tensor_lemma():
    # (15) from a boost to the rest frame
    for _ in range(100):
        m = RNG.uniform(0.2, 2)
        p = RNG.normal(size=3)
        E = math.sqrt(m * m + p.dot(p))
        ph = p / np.linalg.norm(p)
        L = np.eye(4)                                        # coordinates (E, p); maps the rest frame to p
        L[0, 0], L[0, 1:], L[1:, 0] = E / m, p / m, p / m
        L[1:, 1:] = np.eye(3) + (E / m - 1) * np.outer(ph, ph)
        ok(close(L.dot([m, 0, 0, 0]), np.r_[E, p]), "boost")
        s2, s0 = RNG.uniform(0, 1, 2)
        T = np.einsum("ik,jl->ijkl", np.eye(3), np.eye(3))
        tr = np.einsum("ij,kl->ijkl", np.eye(3), np.eye(3)) / 3
        P2 = (T + T.transpose(0, 1, 3, 2)) / 2 - tr
        M0 = np.zeros((4,) * 4)
        M0[1:, 1:, 1:, 1:] = s2 * P2 + s0 * tr
        M = np.einsum("ai,bj,ck,dl,ijkl->abcd", L, L, L, L, M0)
        val = (2 * s2 / 3 + s0 / 3) * (1 + (E * E / m / m - 1) * ph[2] ** 2) ** 2
        ok(close(M[3, 3, 3, 3], val, 1e-9), "(15)")
        ok(np.max(np.abs(M)) <= 4 * (s2 + s0) * (E / m) ** 4, "bound of all components")
        k = np.r_[E, -p]
        ok(close(np.einsum("a,abcd->bcd", k, M), 0, 1e-8), "conservation")
    # mass zero: invariant symmetric tensors under the null rotations that fix k=(p+ only)
    gens = []
    k = np.array([0., 1, 0, 0])                              # fixed by (10): p+ = pperp = 0
    for v in ((1, 0), (0, 1)):
        Y = (null_rot(1e-5 * np.array(v)) - null_rot(-1e-5 * np.array(v))) / 2e-5
        ok(close(Y.dot(k), 0), "k is fixed")
        gens.append(np.kron(Y, np.eye(4)) + np.kron(np.eye(4), Y))
    swap = np.eye(16) - np.eye(16).reshape(4, 4, 4, 4).transpose(1, 0, 2, 3).reshape(16, 16)
    A = np.vstack(gens + [swap])
    ok(16 - np.linalg.matrix_rank(A, 1e-6) == 2, "invariant symmetric tensors: kk and the metric")
    met = np.array([[0, .5, 0, 0], [.5, 0, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]])
    div = np.kron(k.dot(met)[None, :], np.eye(4))
    ok(16 - np.linalg.matrix_rank(np.vstack([A, div]), 1e-6) == 1, "conservation leaves kk")
    # (16): powers. int E^4 e^{-tE} d^3p/E ~ t^{-6}; int e^{-2tp} d^3p/p = pi t^{-2}
    p = np.linspace(0, 60, 200001)
    h = p[1] - p[0]
    ok(close(np.sum(4 * math.pi * p * np.exp(-2 * p)) * h, math.pi, 1e-6), "norm of pi(t)")
    f = [np.sum(4 * math.pi * p ** 5 * np.exp(-t * p)) * h for t in (1., 2.)]
    ok(close(f[0] / f[1], 64, 1e-6), "t^{-6}")


# ---------------------------------------------------------------- Proposition 2: rate of clustering
def prop(x):
    return 1 / np.sum(x * x, axis=-1)


def wick(ws, zs, x):
    """G(x) for sums of words c phi(y1)phi(y2)+c0 of a free massless field; fields commute."""
    tot = 0.
    for c, y1, y2, c0 in ws:
        for d, z1, z2, d0 in zs:
            tot = tot + (c0 + c * prop(y1 - y2)) * (d0 + d * prop(z1 - z2)) + c * d * (
                prop(z1 + x - y1) * prop(z2 + x - y2) + prop(z1 + x - y2) * prop(z2 + x - y1))
    return tot


def sym_word(ch):
    """The word symmetrized with a character ch of the even sign changes (ch: signs of R^(4 mu))."""
    y1, y2 = RNG.uniform(-.4, .4, (2, 4))
    c0 = RNG.normal()
    out = []
    for s in itertools.product((1, -1), repeat=4):
        if np.prod(s) == 1:
            s = np.array(s)
            chi_s = np.prod([ch[m] for m in range(3) if s[m] < 0])
            out.append((chi_s / 8, s * y1, s * y2, c0 * chi_s / 8))
    return out


def refl(w, mu):
    e = np.ones(4); e[mu] = -1
    return [(c, e * a, e * b, c0 * 1.) for c, a, b, c0 in w]


def on_circle(g, r, mu, nu):
    """Averages at +-e_mu of g and of its second derivative in the angle to e_nu."""
    n = 64
    th = 2 * math.pi * np.arange(n) / n
    vals = np.array([g(r * (math.cos(t) * np.eye(4)[mu] + math.sin(t) * np.eye(4)[nu])) for t in th])
    c = np.fft.fft(vals) / n
    k = np.fft.fftfreq(n, 1 / n)
    ev = (k % 2 == 0)
    return (np.sum(c[ev]).real, -np.sum(k[ev] ** 2 * c[ev]).real, c, k)


def clustering():
    # Independent ordered crossing fixture: preserve all three Wick pairings.
    e = np.eye(4)
    ws = [(1., np.zeros(4), e[0], 0.)]
    zs = [(1., e[1], 2 * e[1], 0.)]
    x = 3 * e[2]
    ok(close(wick(ws, zs, x), 1 + 1/140 + 1/143, 1e-12),
       "both crossing Wick contractions")
    for ch in ((1, 1, 1), (-1, 1, 1), (1, -1, -1)):
        W = sym_word(ch)
        T4 = refl(W, 3)
        g = lambda x: wick(T4, W, x)
        full = list(ch) + [1]
        for mu in range(4):
            Tm = refl(W, mu)
            x = RNG.normal(size=4) * 4
            ok(close(wick(Tm, W, x), full[mu] * wick(T4, W, x), 1e-9), "Theta_mu W = chi_mu Theta_4 W")
        rs = (6., 12.)
        rem, gn = [], []
        for r in rs:
            m = np.zeros(4)
            d2 = np.zeros((4, 4))
            for mu in range(4):
                for sg in (1, -1):
                    ok(full[mu] * g(sg * r * np.eye(4)[mu]) >= -1e-14, "(18) positive")
                for nu in range(4):
                    if nu != mu:
                        m[mu], d2[mu, nu], c, k = on_circle(g, r, mu, nu)
                        for q in (2, 4, 6):
                            gn.append((r, q, abs(c[q])))
            err = max(abs(d2[a, b] + 2 * (m[a] - m[b])) for a in range(4) for b in range(4) if a != b)
            rem.append(err)
            ok(abs(d2.sum()) <= 12 * err + 1e-13, "the terms with n=2 cancel in the sum")
        ok(rem[1] <= rem[0] / 15 or rem[0] < 1e-12, "(20) remainder is O(r^-4)")
        for q in (2, 4, 6):
            a = max(v for r, s, v in gn if r == rs[0] and s == q)
            b = max(v for r, s, v in gn if r == rs[1] and s == q)
            ok(b <= a * 2.1 ** (-q) * 1.3 or a < 1e-13, "(19)")
    # the slowest case that (19) allows: n=2 at the order r^-2, n=4 at the order r^-4
    q2, q4 = RNG.normal(size=(2, 4))
    g = lambda x: 1 + x.dot(q2 * x) / x.dot(x) ** 2 + np.sum(q4 * x ** 4) / x.dot(x) ** 4
    err = []
    for r in (5., 10.):
        ax = [on_circle(g, r, a, b)[:2] for a, b in itertools.permutations(range(4), 2)]
        m = {a: v[0] for (a, b), v in zip(itertools.permutations(range(4), 2), ax)}
        err.append(max(abs(v[1] + 2 * (m[a] - m[b])) for (a, b), v in zip(itertools.permutations(range(4), 2), ax)))
        ok(max(abs(v[1]) for v in ax) > 20 * err[-1], "the second derivative is of the order r^-2")
        ok(abs(sum(v[1] for v in ax)) <= 12 * err[-1], "it cancels in the sum")
    ok(14 < err[0] / err[1] < 18, "(20) remainder has the power r^-4")
    # polar Laplacian on an axis
    f = lambda x: x[0] ** 4 + 2 * x[0] ** 2 * x[1] ** 2 - x[2] ** 4 + 3 * x[0] ** 2 * x[3] ** 2
    x, h = np.array([1.7, 0, 0, 0]), 1e-3
    lap = sum((f(x + h * e) + f(x - h * e) - 2 * f(x)) / h ** 2 for e in np.eye(4))
    r = x[0]
    fr = (f(x * (1 + h / r)) - f(x * (1 - h / r))) / (2 * h)
    frr = (f(x * (1 + h / r)) + f(x * (1 - h / r)) - 2 * f(x)) / h ** 2
    ang = 0.
    for nu in (1, 2, 3):
        e = np.eye(4)
        v = [f(r * (math.cos(t) * e[0] + math.sin(t) * e[nu])) for t in (h, 0, -h)]
        ang += (v[0] + v[2] - 2 * v[1]) / h ** 2
    ok(close(lap, frr + 3 / r * fr + ang / r ** 2, 1e-4), "polar Laplacian")
    # (21): S''+3S'/r >= -C r^-6 with S -> 4l gives S-4l <= C r^-2; powers on the boundary of the bound
    for n in (Q(1), Q(3, 2), Q(2), Q(5, 2), Q(4)):
        lap_coeff = n * (n + 1) - 3 * n                      # of r^{-n-2} for S = r^{-n}
        slow = n < 2
        ok((lap_coeff < 0) == slow, "S=r^-n with n<2 violates (21)")
    # boundary terms: rate of phi and phi^2
    ok(close(prop(np.array([0, 0, 0, 8.])) / prop(np.array([0, 0, 0, 4.])), 1 / 4), "phi: norm^2 ~ r^-2")


# ---------------------------------------------------------------- section 4: the flux
def divergence_identity():
    r2 = padd(*[(1, pmul(var(i), var(i))) for i in range(4)])
    f = padd((Q(2), r2), (Q(-1, 3), pmul(r2, r2)), (Q(5, 7), pmul(r2, pmul(r2, r2))))
    for _ in range(4):
        P = {tuple(int(a) for a in RNG.integers(0, 3, 4)): Q(int(RNG.integers(1, 9)), 5) for _ in range(6)}
        for rho, sig in ((0, 1), (2, 3), (3, 1)):
            lhs = padd(*[(1, pmul(pd(f, m), padd((1, pmul(var(rho), pd(pd(P, m), sig))),
                                                 (-1, pmul(var(sig), pd(pd(P, m), rho)))))) for m in range(4)])
            dot = padd(*[(1, pmul(pd(f, m), pd(P, m))) for m in range(4)])
            mid = padd((1, rot(dot, rho, sig)), (1, pmul(pd(f, sig), pd(P, rho))),
                       (-1, pmul(pd(f, rho), pd(P, sig))))
            Vs = padd((1, pmul(var(rho), dot)), (-1, pmul(pd(f, rho), P)))
            Vr = padd((1, pmul(var(sig), dot)), (-1, pmul(pd(f, sig), P)))
            div = padd((1, pd(Vs, sig)), (-1, pd(Vr, rho)))
            ok(lhs == mid, "(24) first equation")
            ok(lhs == div, "(24) divergence")
    g = pmul(f, var(0))                                      # not radial: the identity fails
    P = {(1, 1, 0, 0): Q(1), (0, 1, 2, 0): Q(1)}
    lhs = padd(*[(1, pmul(pd(g, m), padd((1, pmul(var(0), pd(pd(P, m), 1))),
                                         (-1, pmul(var(1), pd(pd(P, m), 0)))))) for m in range(4)])
    dot = padd(*[(1, pmul(pd(g, m), pd(P, m))) for m in range(4)])
    div = padd((1, pd(padd((1, pmul(var(0), dot)), (-1, pmul(pd(g, 0), P))), 1)),
               (-1, pd(padd((1, pmul(var(1), dot)), (-1, pmul(pd(g, 1), P))), 0)))
    ok(lhs != div, "f must be radial")


def sphere_rule(n=14):
    """Exact for polynomials of moderate degree on S^3: Hopf coordinates."""
    x, w = np.polynomial.legendre.leggauss(n)
    u = (x + 1) / 2                                          # u = |z1|^2
    a = 2 * math.pi * np.arange(2 * n) / (2 * n)
    U, A, B = np.meshgrid(u, a, a, indexing="ij")
    W = np.broadcast_to((w / 2)[:, None, None], U.shape) / (2 * n) ** 2 * 2 * math.pi ** 2
    c, s = np.sqrt(U), np.sqrt(1 - U)
    X = np.stack([c * np.cos(A), c * np.sin(A), s * np.cos(B), s * np.sin(B)], -1)
    return X.reshape(-1, 4), W.reshape(-1)


def flux(tensor, rho, sig, r):
    n, w = sphere_rule()
    F = tensor(r * n)
    v = np.einsum("im,ims->is", n, F)
    return np.sum(w * r ** 3 * (r * n[:, rho] * v[:, sig] - r * n[:, sig] * v[:, rho]))


def examples():
    S4 = RNG.normal(size=(4, 4)); S4 = S4 - S4.T

    def spinning(x):                                         # conserved, traceless, degree -4
        q = np.einsum("ij,nj->ni", S4, x)
        r2 = np.sum(x * x, -1)
        return (q[:, :, None] * x[:, None, :] + x[:, :, None] * q[:, None, :]) / r2[:, None, None] ** 3

    def massless(x):                                         # d d P with P = 1/x^2
        r2 = np.sum(x * x, -1)[:, None, None]
        return 8 * x[:, :, None] * x[:, None, :] / r2 ** 3 - 2 * np.eye(4)[None] / r2 ** 2

    x0, h = RNG.normal(size=4), 1e-4
    for T in (spinning, massless):
        d = sum((T((x0 + h * e)[None])[0, m] - T((x0 - h * e)[None])[0, m]) / (2 * h) for m, e in enumerate(np.eye(4)))
        ok(np.max(np.abs(d)) < 1e-5 * np.max(np.abs(T(x0[None]))), "conserved")
        ok(abs(np.trace(T(x0[None])[0])) < 1e-10, "traceless")
        ok(close(T(2 * x0[None]), T(x0[None]) / 16), "degree -4")
    fl = [flux(spinning, 0, 1, r) for r in (1., 3.)]
    ok(abs(fl[0]) > .1 and close(fl[0], fl[1], 1e-9), "a tensor of the order |x|^-4 can have a flux")
    ok(close(fl[0] / S4[0, 1], flux(spinning, 2, 3, 1.) / S4[2, 3], 1e-9), "the flux is a multiple of S")
    for a, b in itertools.combinations(range(4), 2):
        ok(abs(flux(massless, a, b, 1.7)) < 1e-10, "a second derivative has none")
    ok(close(np.sum(sphere_rule()[1]), 2 * math.pi ** 2), "area of the sphere")
    # the eight cones cover, and b(x) is in its cone
    n = RNG.normal(size=(20000, 4)); n /= np.linalg.norm(n, axis=1)[:, None]
    ok(np.min(np.max(np.abs(n), axis=1)) >= .5, "max |x_i| >= |x|/2")


# ---------------------------------------------------------------- Lemma 2 and section 6 on spinors
def mm(*ms):
    out = np.asarray(ms[0], complex)
    for m in ms[1:]:
        out = np.einsum("ij,jk->ik", out, m)
    return out


def expm(m):
    out = term = np.eye(len(m), dtype=complex)
    for n in range(1, 60):
        term = mm(term, m) / n
        out = out + term
    return out


def spinors():
    pauli = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
    gam = [np.kron(pauli[1], s) for s in pauli] + [np.kron(pauli[0], np.eye(2))]
    rows = np.concatenate([np.kron(g.T, np.eye(4)) + np.kron(np.eye(4), g.T) for g in gam])
    _, sv, vh = np.linalg.svd(rows)
    ok(sv[-1] < 1e-12 < sv[-2], "the charge matrix is unique")
    c = vh[-1].conj().reshape(4, 4)
    c = c / np.sqrt(np.sum(abs(c) ** 2) / 4)
    cinv = np.linalg.inv(c)
    ok(all(close(g.T, -mm(c, g, cinv)) for g in gam), "gamma^T = -C gamma C^-1")
    s = mm(c, gam[3])
    ok(close(mm(s, s.conj()), np.eye(4)), "S S-bar = 1")
    gen = lambda r, q: (mm(gam[r], gam[q]) - mm(gam[q], gam[r])) / 4
    # the antilinear map psi -> S conj(psi): it reverses the generators with an index 4
    for r, q in itertools.combinations(range(4), 2):
        sign = -1 if q == 3 else 1
        ok(close(mm(s, gen(r, q).conj()), sign * mm(gen(r, q), s)), "Theta X Theta = -X for the planes (4,k)")
        ok(not close(mm(s, gen(r, q).conj()), -sign * mm(gen(r, q), s)), "and with one sign only")
    g5 = mm(*gam)
    for chi_ in (1, -1):
        idx = np.flatnonzero(np.diag(g5).real * chi_ > 0)
        oth = np.flatnonzero(np.diag(g5).real * chi_ < 0)
        spm = s[np.ix_(idx, oth)]
        sig = [1j * mm(mm(gam[k], cinv)[np.ix_(idx, oth)], spm.T) for k in range(3)]
        for k in range(3):
            be = .8
            p, e = RNG.normal(size=3), 2.9
            mat = lambda h, v: h * np.eye(2) + sum(x * y for x, y in zip(v, sig))
            # (26): conjugation by the boost maps H to H cosh - P_k sinh, P_k to P_k cosh - H sinh
            e2 = e * math.cosh(be) - p[k] * math.sinh(be)
            p2 = p.copy(); p2[k] = p[k] * math.cosh(be) - e * math.sinh(be)
            d = expm(1j * be * gen(3, k))[np.ix_(idx, idx)]  # d(theta) = exp(-theta S_4k), theta = -i beta
            ok(close(mm(d, mat(e, p), d.conj().T), mat(e2, p2)), "(27), (28) and the algebra agree")
            p3 = p.copy(); p3[k] = p[k] * math.cosh(be) + e * math.sinh(be)
            ok(not close(mm(d, mat(e, p), d.conj().T), mat(e * math.cosh(be) + p[k] * math.sinh(be), p3), 1e-3),
               "the other sign of the boost fails")
            ok(close(np.linalg.det(d), 1), "SL(2,C)")
            size = np.linalg.norm(p)
            ok(size > e or e2 <= math.exp(be) * e, "domain of H^(1/2)")
    # cone of tilted words: x4 > c|x| stays in x4 > 0 for angles below arctan c
    cc = .7
    x = RNG.normal(size=(4000, 3))
    r = np.linalg.norm(x, axis=1)
    for f, inside in ((.999, True), (1.05, False)):
        th = f * math.atan(cc)
        up = cc * r * 1.0001 * math.cos(th) - r * math.sin(th)
        ok((np.min(up) > 0) == inside, "one neighbourhood for the cone")


def main():
    Kmin = characters()
    tubes()
    extremal()
    measure_and_exponents(Kmin)
    tensor_lemma()
    clustering()
    divergence_identity()
    examples()
    spinors()
    print("PASS check_overlap_rotations_dec26: %d comparisons" % N_OK)


if __name__ == "__main__":
    main()

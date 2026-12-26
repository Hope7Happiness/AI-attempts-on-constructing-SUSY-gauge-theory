#!/usr/bin/env python3
"""Finite checks for overlap_charge_limits_dec26.md.

Exponents, matrices, one explicit conserved field and free examples.  No limit, no estimate of the
cited packets and no interacting correlation function is tested.
"""
import itertools
import math

import numpy as np

RNG = np.random.default_rng(3051226)
N_OK = 0
SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], dtype=complex)


def ok(cond, name):
    global N_OK
    if not bool(cond):
        raise SystemExit("FAIL " + name)
    N_OK += 1


def close(a, b, tol=1e-9):
    a, b = np.asarray(a), np.asarray(b)
    return np.max(np.abs(a - b)) <= tol * (1 + np.max(np.abs(b)))


# ---------------------------------------------------------------- Lemma 1
def comparison():
    """L = d^2 + 3/r d - 3/r^2 on r^p (log r)^k, exactly: returns coefficients of r^{p-2}(log)^j."""
    def L(p, k):
        lead = p * (p - 1) + 3 * p - 3
        out = {k: lead}
        if k >= 1:
            out[k - 1] = out.get(k - 1, 0) + k * (2 * p - 1) + 3 * k
        if k >= 2:
            out[k - 2] = k * (k - 1)
        return {j: c for j, c in out.items() if c}
    ok(L(-3, 0) == {}, "L r^-3 = 0")
    ok(L(1, 0) == {}, "the other solution grows")
    ok(L(-3, 1) == {0: -4}, "L r^-3 log r = -4 r^-5")
    # numerical derivative of the same functions
    for p, k in ((-3, 1), (-3, 0), (-2, 1)):
        f = lambda r: r ** p * math.log(r) ** k
        r, h = 2.3, 1e-4
        num = (f(r + h) + f(r - h) - 2 * f(r)) / h ** 2 + 3 / r * (f(r + h) - f(r - h)) / (2 * h) - 3 / r ** 2 * f(r)
        ex = sum(c * r ** (p - 2) * math.log(r) ** j for j, c in L(p, k).items())
        ok(abs(num - ex) < 1e-6, "operator L")


GAM = np.zeros((4, 4, 4), complex)
for _k in range(3):
    GAM[_k] = np.kron(SIG[1], SIG[_k])
GAM[3] = np.kron(SIG[0], np.eye(2))


def free_spinor():
    """Odd words sum_i c_i.psi(y_i) of a free massless field with <psi-bar psi> = gamma.x/|x|^4."""
    ok(all(close(GAM[a].dot(GAM[b]) + GAM[b].dot(GAM[a]), 2 * (a == b) * np.eye(4)) for a in range(4) for b in range(4)),
       "Clifford")
    refl = np.array([1, 1, 1, -1.])
    for _ in range(4):
        ys = RNG.uniform(-.4, .4, (2, 4))
        cs = RNG.normal(size=(2, 4)) + 1j * RNG.normal(size=(2, 4))

        def G(x):                                            # omega((Theta W) T_x W): c^+ gamma_4 gamma.x c / |x|^4
            tot = 0
            for y, c in zip(ys, cs):
                for z, d in zip(ys, cs):
                    v = z + x - refl * y
                    tot += c.conj().dot(GAM[3]).dot(np.einsum("m,mij->ij", v, GAM)).dot(d) / v.dot(v) ** 2
            return tot
        ok(abs(G(3 * np.eye(4)[3]).imag) < 1e-12, "real on the axis")
        err = []
        for r in (6., 12.):
            ok(G(r * np.eye(4)[3]).real > 0 > G(-r * np.eye(4)[3]).real, "(4) sign")
            m = (G(r * np.eye(4)[3]) - G(-r * np.eye(4)[3])).real / 2
            worst = 0
            for nu in range(3):
                n = 64
                th = 2 * math.pi * np.arange(n) / n
                vals = np.array([G(r * (math.cos(t) * np.eye(4)[3] + math.sin(t) * np.eye(4)[nu])) for t in th])
                c = np.fft.fft(vals) / n
                k = np.fft.fftfreq(n, 1 / n)
                odd = np.abs(k) % 2 == 1
                worst = max(worst, abs(-np.sum(k[odd] ** 2 * c[odd]).real + m))
            err.append(worst / m)
        ok(err[1] < err[0] / 3 or err[0] < 1e-9, "(5) remainder is smaller by two powers")
        lap = lambda s: sum((G(s + 1e-3 * e) + G(s - 1e-3 * e) - 2 * G(s)).real for e in np.eye(4)) / 1e-6
        ok(abs(lap(5 * np.eye(4)[3])) < 1e-6, "massless: harmonic")
        slope = math.log(G(400 * np.eye(4)[3]).real / G(200 * np.eye(4)[3]).real) / math.log(2)
        ok(abs(slope + 3) < .05, "norm^2 ~ r^-3")


# ---------------------------------------------------------------- Lemma 2 and (6)
def boost_vector(p, m):
    E = math.sqrt(m * m + p.dot(p))
    ph = p / np.linalg.norm(p)
    L = np.eye(4)                                            # coordinates (p, E), index 3 is the energy
    L[3, 3], L[3, :3], L[:3, 3] = E / m, p / m, p / m
    L[:3, :3] = np.eye(3) + (E / m - 1) * np.outer(ph, ph)
    return E, L


def boost_spinor(p, m):
    E = math.sqrt(m * m + p.dot(p))
    return ((E + m) * np.eye(2) + np.einsum("k,kij->ij", p, SIG)) / math.sqrt(2 * m * (E + m))


def current_measure():
    P12 = np.einsum("jab,kbc->jakc", SIG, SIG) / 3           # indices (j a),(k c)
    one = np.einsum("jk,ac->jakc", np.eye(3), np.eye(2))
    P32 = one - P12
    mat = lambda X: X.reshape(6, 6)
    ok(close(mat(P12).dot(mat(P12)), mat(P12)) and close(np.trace(mat(P12)), 2), "P_1/2")
    ok(close(mat(P32).dot(mat(P32)), mat(P32)) and close(np.trace(mat(P32)), 4), "P_3/2")
    ok(close(np.einsum("jab,jbkc->akc", SIG, P32), 0), "P_3/2 has no gamma trace")
    for _ in range(60):
        m = RNG.uniform(.3, 2)
        p = RNG.normal(size=3) * RNG.uniform(.2, 4)
        E, L = boost_vector(p, m)
        D = boost_spinor(p, m)
        ok(close(D.dot(D.conj().T), (E * np.eye(2) + np.einsum("k,kij->ij", p, SIG)) / m), "D D^+ = (E+p.sigma)/m")
        s, s1 = RNG.uniform(0, 1, 2)
        M0 = np.zeros((4, 2, 4, 2), complex)
        M0[:3, :, :3, :] = s * P32 + s1 * P12
        M = np.einsum("mj,ab,nk,cd,jbkd->manc", L, D, L, D.conj(), M0)
        ph = p / np.linalg.norm(p)
        tr = lambda mu: np.einsum("aa->", M[mu, :, mu, :]).real
        w = (4 * s / 3 + 2 * s1 / 3) * E / m
        ok(close(tr(2), w * (1 + (E * E / m / m - 1) * ph[2] ** 2)), "(6) mu=3")
        ok(close(tr(3), w * p.dot(p) / m / m), "(6) mu=4")
        ok(np.max(np.abs(M)) <= 6 * (s + s1) * (E / m) ** 3, "all components")
        k = np.r_[-p, E]
        ok(np.max(np.abs(np.einsum("m,manc->anc", k, M))) < 1e-8 * (1 + np.max(np.abs(M))) * E, "conservation")
    # invariant vectors of the null rotations in vector x spinor
    p = np.array([0, 0, 1.])                                 # k = (p, |p|)
    gens = []
    for i, sg in ((0, 1), (1, 1)):
        # null rotation: boost in direction i combined with a rotation in the plane (i,3)
        A = np.zeros((4, 4))
        A[i, 3] = A[3, i] = 1
        A[i, 2] = -1
        A[2, i] = 1
        j = 1 - i
        rot = SIG[j] * (1j if i == 0 else -1j)               # spinor matrix of the same generator
        gens.append((A, (SIG[i] + sg * rot) / 2))
    kv = np.r_[p, 1.]
    for A, B in gens:
        ok(close(A.dot(kv), 0), "k is fixed")
        ok(close(B.dot(B), 0), "nilpotent on spinors")
        # intertwining: [B, X] for X = E + q.sigma transforms by A
        q = RNG.normal(size=4)
        X = q[3] * np.eye(2) + np.einsum("k,kij->ij", q[:3], SIG)
        dq = A.dot(q)
        dX = dq[3] * np.eye(2) + np.einsum("k,kij->ij", dq[:3], SIG)
        ok(close(B.dot(X) + X.dot(B.conj().T), dX), "spinor and vector generators agree")
    tot = np.vstack([np.kron(A, np.eye(2)) + np.kron(np.eye(4), B) for A, B in gens])
    ok(8 - np.linalg.matrix_rank(tot, 1e-9) == 2, "two invariant lines in the index space of J")
    ok(4 - np.linalg.matrix_rank(np.vstack([A for A, _ in gens]), 1e-9) == 1, "one for R")
    # (7): k_{[b|b'} s_{a]} = 0 for null k, not for a massive one
    for mass in (0., 1.):
        p = RNG.normal(size=3)
        E = math.sqrt(mass + p.dot(p))
        K = E * np.eye(2) + np.einsum("k,kij->ij", p, SIG)
        w, U = np.linalg.eigh(K)
        s = U[:, 1]
        eps = np.array([[0, 1], [-1, 0]])
        val = np.max(np.abs(np.einsum("ab,bc,a->c", eps, K, s)))
        ok(val < 1e-12 if mass == 0 else val > 1e-3, "(7) right side")
        ok((abs(np.linalg.det(K)) < 1e-12) == (mass == 0), "rank one")


# ---------------------------------------------------------------- Lemma 3 and Theorem 1
def sphere_grid(n):
    x, w = np.polynomial.legendre.leggauss(n)
    ph = 2 * math.pi * np.arange(2 * n) / (2 * n)
    X, P = np.meshgrid(x, ph, indexing="ij")
    s = np.sqrt(1 - X * X)
    return np.stack([s * np.cos(P), s * np.sin(P), X], -1).reshape(-1, 3), np.repeat(w, 2 * n) * math.pi / n


def field4(x4, x, sources):
    """Fourth component of the conserved field sum q (x-y)/|x-y|^4, flux 2 pi^2 q; complex x4 allowed."""
    tot = 0
    for q, y in sources:
        d4 = x4 - y[3]
        d2 = d4 * d4 + np.sum((x - y[:3]) ** 2, -1)
        tot = tot + q * d4 / d2 ** 2
    return tot


def plane_charge(x4, R, sources):
    n, w = sphere_grid(12)
    u, wu = np.polynomial.legendre.leggauss(400)
    lo, hi = math.log(1e-3), math.log(2 * R)
    s = np.exp((u + 1) / 2 * (hi - lo) + lo)
    ws = wu * (hi - lo) / 2 * s ** 3
    t = np.clip(s / R - 1, 0, 1)
    chi = 1 - t ** 3 * (10 - 15 * t + 6 * t * t)             # one for |x|<R, zero for |x|>2R
    X = s[:, None, None] * n[None]
    return np.einsum("i,j,ij->", ws * chi, w, field4(x4, X, sources))


def two_sources():
    y, y1 = np.array([.1, -.2, .1, .8]), np.array([-.2, .1, .2, -.7])
    full = 2 * math.pi ** 2
    for x4 in (0., .3, -.2, 0.4j, -1.5j, .2 - 3j):
        val = [plane_charge(x4, R, [(1., y), (-1., y1)]) for R in (40., 80., 160.)]
        # flux upwards through the plane: minus the charge above
        e = [abs(v + full) for v in val]
        ok(e[2] < .1 and 1.6 < e[0] / e[1] < 4.6 and 1.6 < e[1] / e[2] < 4.6, "(9) full flux, error R^-1 or better")
    one = plane_charge(0., 4000., [(1., y)])
    ok(abs(one + full / 2) < 2e-2, "one source, order |x|^-3: half of the flux")
    c = plane_charge(0., 40., [(1., y), (-1., y1)]) - plane_charge(.3, 40., [(1., y), (-1., y1)])
    d = plane_charge(0., 80., [(1., y), (-1., y1)]) - plane_charge(.3, 80., [(1., y), (-1., y1)])
    ok(3 < abs(c / d) < 9, "(11) power of the leakage")


def panels(f, lo, hi, n):
    x, w = np.polynomial.legendre.leggauss(24)
    e = np.linspace(lo, hi, n + 1)
    mid, half = (e[1:] + e[:-1]) / 2, (e[1:] - e[:-1]) / 2
    return np.sum(f(mid[:, None] + half[:, None] * x) * w * half[:, None])


def chiral(s, R, chi, top, a=.8, b=.7):
    """int chi(x/R) <J_4(-i s, x) phi(b e_4) psi-bar(-a e_4)> dx for J_mu = d_nu phi-bar gamma_nu gamma_mu psi: the
    coefficient of gamma_4 in (u.gamma) gamma_4 (v.gamma) / (u^2 v^2)^2 after the mean over angles."""
    u, v = -1j * s - b, -1j * s + a
    f = lambda r: 4 * math.pi * r * r * chi(r / R) * (u * v - r * r) / ((r * r + u * u) * (r * r + v * v)) ** 2
    cuts = sorted({0., max(s - 20, 0.), s + 20., top * R})
    return sum(panels(f, lo, hi, 150) for lo, hi in zip(cuts, cuts[1:]) if hi <= top * R)


def plateau(x):
    t = np.clip(x - 1, 0, 1)
    return 1 - t ** 3 * (10 - 15 * t + 6 * t * t)


def no_plateau(x):
    return np.where(x < 1, 1 - np.minimum(x, 1.) ** 2, 0.) ** 4


def chiral_multiplet():
    full = chiral(0., 3000., plateau, 2.)
    for a, b in ((.5, .6), (1.1, .4)):
        ok(close(chiral(0., 3000., plateau, 2., a, b) * (a + b) ** 3, full * 1.5 ** 3, 1e-6), "the flux is the spinor function")
    for s in (0., 1 / 8):
        e = [abs(chiral(s * R, R, plateau, 2.) / full - 1) for R in (50., 100.)]
        ok(e[1] < 1e-5 and e[1] < e[0] / 1.9, "(9) at the times 0 and R/8")
    e = [abs(chiral(5., R, no_plateau, 1.) / full - 1) for R in (100., 200., 400.)]
    ok(e[2] < 1e-2 and 3.5 < e[0] / e[1] < 4.5 and 3.5 < e[1] / e[2] < 4.5, "even cutoff at a fixed time")
    for lam in (.2, .4):
        v = chiral(lam * 800, 800., no_plateau, 1.) / full
        ok(abs(v - no_plateau(lam)) < 2e-3 and abs(v - 1) > .1, "general cutoff at the time lambda R")


# ---------------------------------------------------------------- Proposition 1
def norm2(R, tau, m, c0=0.):
    """Direct integral in p for Gaussian chi and h (profiles chi=e^{-x^2/2}, h=e^{-t^2/2}/sqrt(2 pi))."""
    p = np.linspace(1e-6, 14 / R, 20001)
    E = np.sqrt(p * p + m * m)
    chi = (2 * math.pi) ** 1.5 * R ** 3 * np.exp(-(R * p) ** 2 / 2)
    h = np.exp(-(tau * E) ** 2 / 2)
    dens = E * p ** 2 / m ** 3 if m else c0 * E ** 3
    return np.sum(4 * math.pi * p ** 2 / E * dens * chi ** 2 * h ** 2) * (p[1] - p[0])


def formula(R, tau, m, c0=0.):
    k = np.linspace(0, 14, 20001)
    chi2 = (2 * math.pi) ** 3 * np.exp(-k * k)
    h2 = np.exp(-tau ** 2 * (m * m + k * k / R ** 2))
    return R * np.sum(4 * math.pi * k ** 4 * chi2 * h2) * (k[1] - k[0]) * (1 / m ** 3 if m else c0)


def norms():
    for R, tau, m, c0 in ((3., 1., .7, 0), (10., 2., .3, 0), (5., 1., 0., 1.3)):
        ok(close(norm2(R, tau, m, c0), formula(R, tau, m, c0), 1e-4), "(13)")
    ok(abs(formula(2e3, 1., .5) / formula(1e3, 1., .5) - 2) < 1e-3, "growth R^{1/2} of the norm")
    ok(abs(formula(2e3, 1., 0., 1.) / formula(1e3, 1., 0., 1.) - 2) < 1e-3, "also with mass zero")
    v = [formula(R, R ** .5, .5) for R in (50., 100., 200.)]
    ok(v[1] / v[0] < 1e-4 and v[2] / v[1] < 1e-8, "gap and tau=R^delta: fast decrease")
    v = [formula(R, R ** .5, 0., 1.) for R in (50., 100., 200.)]
    ok(v[2] > v[1] > v[0], "no decrease with mass zero")
    # one mass with hat h(tau m) = 0, hat h(E) = exp(-E^2/2) cos E

    def zero(R, tau, m):
        k = np.linspace(0, 14, 20001)
        E = tau * np.sqrt(m * m + k * k / R ** 2)
        return R * np.sum(4 * math.pi * k ** 4 * np.exp(-k * k) * (np.exp(-E * E / 2) * np.cos(E)) ** 2) * (k[1] - k[0]) / m ** 3
    v = [zero(R, math.pi / 1.4, .7) for R in (200., 400.)]
    ok(abs(v[0] / v[1] - 8) < .1, "exceptional tau: the norm tends to zero")
    v = [zero(R, 1., .7) for R in (200., 400.)]
    ok(abs(v[1] / v[0] - 2) < .01, "another tau: it grows")


def smooth_vectors():
    """Corollary 1 for one mass: the pairing with |p|^(-3/2+delta) exp(-|p|) in the direction of J_4."""
    for m in (.5, 1.):
        for delta in (.1, .3):
            size, pair = 0, []
            for lo, hi in ((1e-12, 1e-6), (1e-6, 1e-2), (1e-2, 1.), (1., 40.)):
                f = lambda y: math.pi * 4 * np.exp(y * 2 * delta - 2 * np.exp(y)) / np.sqrt(m * m + np.exp(2 * y))
                size += panels(f, math.log(lo), math.log(hi), 60)
            ok(size < 60 / delta, "a vector, with all powers of H")
            for R in (1e3, 1e4):
                def g(y):                                    # p = e^y, measure p^2 dp / E, density of J_4: E p^2
                    p = np.exp(y)
                    E = np.sqrt(m * m + p * p)
                    vector = p ** (delta - 1.5) * np.exp(-p)
                    charge = np.sqrt(E) * p * R ** 3 * np.exp(-(R * p) ** 2 / 2 - E * E / 2)
                    return 4 * math.pi * p ** 3 / E * vector * charge
                pair.append(panels(g, -14. - math.log(R), 3. - math.log(R), 80))
            ok(abs(math.log10(pair[1] / pair[0]) - (.5 - delta)) < 5e-3 and pair[0] > 1, "unbounded pairing")
            # Independent large-R normalization: substitute k=Rp and integrate k^(3/2+delta)e^(-k^2/2).
            coefficient = 4 * math.pi * math.exp(-m * m / 2) / math.sqrt(m) * 2 ** (.25 + delta / 2) * math.gamma(1.25 + delta / 2)
            ok(abs(pair[1] / (1e4 ** (.5 - delta) * coefficient) - 1) < 2e-3, "normalized unbounded pairing")


# ---------------------------------------------------------------- (15): signs in a graded matrix model
def graded_model():
    b, f = 3, 3
    n = b + f
    par = np.diag([1.] * b + [-1.] * f)
    X = RNG.normal(size=(f, b)) + 1j * RNG.normal(size=(f, b))
    X[:, 0] = 0                                              # Q Omega = 0, Omega = e_0
    Y = RNG.normal(size=(b, f)) + 1j * RNG.normal(size=(b, f))
    Y[0] = 0                                                 # Q^* Omega = 0
    q = np.zeros((n, n), complex)
    q[b:, :b], q[:b, b:] = X, Y
    om = np.eye(n)[0]
    ok(close(q.dot(om), 0) and close(q.conj().T.dot(om), 0), "vacuum")

    def rnd(odd):
        m = RNG.normal(size=(n, n)) + 1j * RNG.normal(size=(n, n))
        return (m - par.dot(m).dot(par) if odd else m + par.dot(m).dot(par)) / 2

    def br(a, odd):                                          # q as graded commutator
        return q.dot(a) - (-1) ** odd * a.dot(q)
    for e1, o, e2 in itertools.product((0, 1), repeat=3):
        A, O, B = rnd(e1), rnd(o), rnd(e2)
        ok(close(par.dot(O).dot(par), (-1) ** o * O), "parity")
        lhs = -np.vdot(q.conj().T.dot(A.dot(om)), O.dot(B.dot(om)))
        mid = np.vdot(A.dot(om), br(O, o).dot(B.dot(om)))
        thr = (-1) ** o * np.vdot(A.dot(om), O.dot(br(B, e2).dot(om)))
        ok(abs(lhs + mid + thr) < 1e-9 * (1 + abs(lhs) + abs(mid)), "(15)")
        # the three terms of the flux of the product (Theta E') O E, by Leibniz, against the three terms of (15)
        At, sg = A.conj().T, (-1) ** e1
        t1 = om.dot(br(At, e1)).dot(O).dot(B).dot(om)
        t2 = sg * om.dot(At).dot(br(O, o)).dot(B).dot(om)
        t3 = sg * (-1) ** o * om.dot(At).dot(O).dot(br(B, e2)).dot(om)
        ok(close(t1, sg * lhs) and close(t2, sg * mid) and close(t3, sg * thr), "the signs in (15)")
        P = At.dot(O).dot(B)
        ok(abs(om.dot(br(P, (e1 + o + e2) % 2).dot(om))) < 1e-9, "the flux of a word is zero")
        ok(close(br(O.dot(B), (o + e2) % 2), br(O, o).dot(B) + (-1) ** o * O.dot(br(B, e2))), "Leibniz")


def main():
    comparison()
    free_spinor()
    current_measure()
    two_sources()
    chiral_multiplet()
    norms()
    smooth_vectors()
    graded_model()
    print("PASS check_overlap_charge_limits_dec26: %d comparisons" % N_OK)


if __name__ == "__main__":
    main()

"""W39 (Issue #305, adjoint_overlap, C15 'one-step interface'): certified min_k lambda_min(Re X_K(k)) > mu at V = 1, level b.
usage: python3 -I w39_cert.py ROUTE_DIR b mu [m] [maxdepth] [out.json] [NS]
  ROUTE_DIR = claude_donor_transfer/ (read only; imports blocked_art_uniform_safe/w26_ivl_w11.py: R, rcos, rsin, dn, up).
Rigour: IEEE 754 binary64 basic arithmetic and sqrt, rounded out by nextafter; rational Machin pi and Taylor sine/cosine enclosures.
  Float sums inflated by 2 n 2^-53; numpy eigh produces congruence matrices V only (V^H V certified).
  The alias selection is frozen between each interval derivative and its center matrix; exact requested mu is rounded upward.
Per box of a cover of F = {0 <= k1 <= k2 <= k3 <= k4 <= pi} (note (C.4)): alpha_l - mu > 0 (l not in S) and In K'(k) = (4 NS + 4, 4, 0)
  for all k in the box, by (i) direct interval enclosure of K' or (ii) mean-value form
  K'(k) in K'(k_c) + sum_mu delta_mu dK'/dk_mu(box)  (forward-mode derivatives in interval arithmetic) + Weyl.
"""
import os, sys, json, time, itertools
sys.dont_write_bytecode = True                                    # nothing is written into ROUTE_DIR
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROUTE = os.path.abspath(sys.argv[1])
sys.path.insert(0, os.path.join(ROUTE, "blocked_art_uniform_safe"))
import w26_ivl_w11 as I                                           # noqa: E402
R, dn, up = I.R, I.dn, I.up
sys.path.insert(0, HERE)
from rigorous_trig import install
rsin, rcos, PI, rational_interval, rsincos = install(R, dn, up)
INF = np.inf
TWOPI = 2. * PI
THIRD = R(dn(1 / 3.), up(1 / 3.))
LS = np.array(list(itertools.product(range(3), repeat=4)))      # alias l; index 0 = (0,0,0,0)
U53 = 2.0 ** -53


# ---------------- interval helpers ----------------
def san(x):
    return R(np.where(np.isnan(x.l), -INF, x.l), np.where(np.isnan(x.u), INF, x.u))


def meet(a, b):
    a, b = san(a), san(b)
    return R(np.maximum(a.l, b.l), np.minimum(a.u, b.u))


def fin(x):
    return np.isfinite(x.l) & np.isfinite(x.u) & (x.l <= x.u)


def rsum(x, axis=-1):
    n = x.l.shape[axis]
    gam = 2.0 * n * U53
    lo = np.sum(x.l, axis); hi = np.sum(x.u, axis)
    al = np.sum(np.abs(x.l), axis); au = np.sum(np.abs(x.u), axis)
    return R(dn(lo - gam * al - 1e-300), up(hi + gam * au + 1e-300))


def rsub(x, idx):
    return R(x.l[idx], x.u[idx])


def rwhere(c, x, val=0.):
    return R(np.where(c, x.l, val), np.where(c, x.u, val))


# ---------------- forward-mode derivatives (4 directions k_mu) on intervals ----------------
class A:
    __slots__ = ("v", "d")

    def __init__(s, v, d):
        s.v, s.d = v, d

    def __add__(a, b):
        if isinstance(b, A):
            return A(a.v + b.v, [x + y for x, y in zip(a.d, b.d)])
        return A(a.v + b, a.d)
    __radd__ = __add__

    def __sub__(a, b):
        if isinstance(b, A):
            return A(a.v - b.v, [x - y for x, y in zip(a.d, b.d)])
        return A(a.v - b, a.d)

    def __rsub__(a, b):
        return A(b - a.v, [-x for x in a.d])

    def __neg__(a):
        return A(-a.v, [-x for x in a.d])

    def __mul__(a, b):
        if isinstance(b, A):
            return A(a.v * b.v, [x * b.v + a.v * y for x, y in zip(a.d, b.d)])
        return A(a.v * b, [x * b for x in a.d])
    __rmul__ = __mul__

    def sqr(a):
        return A(a.v.sqr(), [2. * (a.v * x) for x in a.d])

    def inv(a):
        iv = a.v.inv(); i2 = iv.sqr()
        return A(iv, [-(x * i2) for x in a.d])

    def sqrt(a):
        sv = a.v.sqrt(); h = (sv * 2.).inv()
        return A(sv, [x * h for x in a.d])


def const(x):
    x = x if isinstance(x, R) else R(x)
    z = R(np.zeros_like(x.l))
    return A(x, [z, z, z, z])


def amap(f, a):
    return A(f(a.v), [f(x) for x in a.d])


def asan(a):
    return amap(san, a)


def ameet(a, b):
    return A(meet(a.v, b.v), [meet(x, y) for x, y in zip(a.d, b.d)])


def acos(a):
    s, c = rsincos(a.v)
    return A(c, [-(s * x) for x in a.d])


def asin(a):
    s, c = rsincos(a.v)
    return A(s, [c * x for x in a.d])


def adiv_pos(a, d):
    """a/d, requires d > 0 on the box (else value and derivatives unbounded)."""
    ok = d.v.l > 0
    dd = A(rwhere(ok, d.v, 1.), [rwhere(ok, x, 0.) for x in d.d])
    q = a * dd.inv()
    return A(R(np.where(ok, q.v.l, -INF), np.where(ok, q.v.u, INF)),
             [R(np.where(ok, x.l, -INF), np.where(ok, x.u, INF)) for x in q.d])


def asum(a, axis=-1):
    return A(rsum(a.v, axis), [rsum(x, axis) for x in a.d])


def asub(a, idx):
    return A(rsub(a.v, idx), [rsub(x, idx) for x in a.d])


def awhere(c, a, val=0.):
    return A(rwhere(c, a.v, val), [rwhere(c, x, 0.) for x in a.d])


def afin(a):
    ok = fin(a.v)
    for x in a.d:
        ok = ok & fin(x)
    return ok


def adot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3]


# ---------------- symbols ----------------
def gw(t, return_alpha_beta=False):
    """g = sin t/(om+ka), w = sin t/(om-ka); ka = 3 - sum cos t, om = sqrt(ka^2 + S), S = sum sin^2 t;
    om+ka and S/(om-ka) (om^2-ka^2 = S) intersected, same for om-ka."""
    pairs = [rsincos(x.v) for x in t]
    c = [A(cv, [-(sv * y) for y in x.d]) for x, (sv, cv) in zip(t, pairs)]
    s = [A(sv, [cv * y for y in x.d]) for x, (sv, cv) in zip(t, pairs)]
    ka = 3. - (c[0] + c[1] + c[2] + c[3])
    S = s[0].sqr() + s[1].sqr() + s[2].sqr() + s[3].sqr()
    om = (ka.sqr() + S).sqrt()
    opk = om + ka; omk = om - ka
    opk2 = ameet(opk, adiv_pos(S, omk)); omk2 = ameet(omk, adiv_pos(S, opk))
    g = [asan(adiv_pos(x, opk2)) for x in s]; w = [asan(adiv_pos(x, omk2)) for x in s]
    if return_alpha_beta:
        return g, w, adiv_pos(opk, 2.*om), [adiv_pos(x, 2.*om) for x in s]
    return g, w


R6, R120, R5040 = R(dn(1 / 6.), up(1 / 6.)), R(dn(1 / 120.), up(1 / 120.)), R(dn(1 / 5040.), up(1 / 5040.))
R3, R30, R840, R45360 = R(dn(1 / 3.), up(1 / 3.)), R(dn(1 / 30.), up(1 / 30.)), R(dn(1 / 840.), up(1 / 840.)), R(0., up(1 / 45360.))


def asinc(x):
    """sinc = sin x/x: |x| <= 1 alternating series (remainder in [-x^6/5040, 0]) meet sin x/x (x > 0);
    sinc' = (x cos x - sin x)/x^2: series -x/3 + x^3/30 - x^5/840 + x^7 [0, 1/45360] meet closed form (x > 0)."""
    v = x.v; X = v.sqr(); Xl, Xu = R(X.l), R(X.u)
    f = lambda Y: 1. - Y * R6 + Y.sqr() * R120
    okS = X.u <= 1.
    ser = R(np.where(okS, (f(Xu) - Xu * Xu * Xu * R5040).l, -INF), np.where(okS, f(Xl).u, INF))
    okd = v.l > 0
    vi = rwhere(okd, v, 1.).inv()
    sv, cv = rsincos(v)
    svi = sv * vi
    cf = R(np.where(okd, svi.l, -INF), np.where(okd, svi.u, INF))
    val = meet(ser, cf)
    v3 = v * X; v5 = v3 * X; v7 = v5 * X
    dser = (-(v * R3) + v3 * R30) - v5 * R840 + v7 * R45360
    dser = R(np.where(okS, dser.l, -INF), np.where(okS, dser.u, INF))
    dcf = (v * cv - sv) * vi.sqr()
    dcf = R(np.where(okd, dcf.l, -INF), np.where(okd, dcf.u, INF))
    der = meet(dser, dcf)
    return A(val, [san(der * y) for y in x.d])


class Level:
    def __init__(s, b):
        s.b = b; s.h = (b - 1) // 2
        s.theta = R(2.) / R(b + 1.)
        s.tstep = R(b + 1.) / R(3. * b + 1.)
        s.binv = R(1.) / R(float(b))
        s.N = np.array(list(itertools.product(range(-s.h, s.h + 1), repeat=4)))
        s.i0 = int(np.where((s.N == 0).all(1))[0][0])
        s.NS = 1

    def fejer1(s, p, n):
        if n == 0:
            return adiv_pos(asinc(p * 0.5), asinc(p * 0.5 * s.binv)).sqr()
        num = asin(p * 0.5).sqr()
        den = (asin((p + TWOPI * float(n)) * 0.5 * s.binv) * float(s.b)).sqr()
        return adiv_pos(num, den)

    def symbol(s, p):
        """v_b(p) = A g(t_0) + r, g(t_0) = ws/ws^2 ((2.1); b = 1: A = 1, r = 0)."""
        if s.b == 1:
            g, w = gw(p)
            z = const(R(np.zeros_like(p[0].v.l)))
            return const(R(np.ones_like(p[0].v.l))), w, g, [z, z, z, z]
        Nn = len(s.N)
        T = []
        for mu in range(4):
            pm = p[mu]
            rep = lambda x: R(np.repeat(x.l[..., None], Nn, -1), np.repeat(x.u[..., None], Nn, -1))
            T.append((A(rep(pm.v), [rep(x) for x in pm.d]) + TWOPI * s.N[:, mu].astype(float)) * s.binv)
        g, w = gw(T)
        Fn = None
        for mu in range(4):
            F = [s.fejer1(p[mu], n) for n in range(-s.h, s.h + 1)]
            col = s.N[:, mu] + s.h
            st = lambda get: R(np.stack([get(f).l for f in F], -1)[..., col], np.stack([get(f).u for f in F], -1)[..., col])
            f = A(st(lambda f: f.v), [st(lambda f, j=j: f.d[j]) for j in range(4)])
            Fn = f if Fn is None else Fn * f
        mask = np.ones(Nn, bool); mask[s.i0] = False
        r = [asum(asub(Fn * g[mu], (Ellipsis, mask))) * s.theta for mu in range(4)]
        Aa = asub(Fn, (Ellipsis, s.i0)) * s.theta
        return Aa, [asub(x, (Ellipsis, s.i0)) for x in w], [asub(x, (Ellipsis, s.i0)) for x in g], r


def alpha_beta(Aa, ws, g0, r):
    """alpha = 1/(1+v^2), beta = v/(1+v^2); v-form v = A g0 + r; w-form w = u/den, u = A ws + ws^2 r,
    den = A^2 + 2 A ws.r + ws^2 r^2 (v = w/w^2), alpha = 1 - 1/(1+w^2), beta = w/(1+w^2); intersected."""
    v = [asan(Aa * g0[m] + r[m]) for m in range(4)]
    v2 = v[0].sqr() + v[1].sqr() + v[2].sqr() + v[3].sqr()
    al1 = asan((1. + v2).inv())
    be1 = [asan(v[m] * al1) for m in range(4)]
    ws2 = ws[0].sqr() + ws[1].sqr() + ws[2].sqr() + ws[3].sqr()
    r2 = r[0].sqr() + r[1].sqr() + r[2].sqr() + r[3].sqr()
    u = [Aa * ws[m] + ws2 * r[m] for m in range(4)]
    den = Aa.sqr() + 2. * (Aa * adot(ws, r)) + ws2 * r2
    wv = [asan(adiv_pos(u[m], den)) for m in range(4)]
    w2 = wv[0].sqr() + wv[1].sqr() + wv[2].sqr() + wv[3].sqr()
    q = asan((1. + w2).inv())
    al2 = asan(1. - q)
    be2 = [asan(wv[m] * q) for m in range(4)]
    al = ameet(al1, al2)
    al = A(meet(al.v, R(0., 1.)), al.d)
    be = [ameet(be1[m], be2[m]) for m in range(4)]
    return al, be, v


# ---------------- gamma matrices (W28 GAMMA, CHIR) ----------------
i_ = 1j
GAMMA = np.array([np.array(g, complex) for g in (
    [[0, 0, 0, -i_], [0, 0, -i_, 0], [0, i_, 0, 0], [i_, 0, 0, 0]],
    [[0, 0, 0, -1], [0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]],
    [[0, 0, -i_, 0], [0, 0, 0, i_], [i_, 0, 0, 0], [0, -i_, 0, 0]],
    [[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]])])
CHIR = np.diag([1, 1, -1, -1]).astype(complex)
I4 = np.eye(4, dtype=complex)


class CM:
    def __init__(s, re, im):
        s.re, s.im = re, im


def build(terms, B):
    """sum over terms (cre, cim, G): (cre + i cim) G, G in {0, +-1, +-i}^{4x4} (exact)."""
    re = R(np.zeros((B, 4, 4))); im = R(np.zeros((B, 4, 4)))
    for cre, cim, G in terms:
        Gr = G.real[None]; Gi = G.imag[None]
        if cre is not None:
            c = R(cre.l[:, None, None], cre.u[:, None, None]); re = re + c * Gr; im = im + c * Gi
        if cim is not None:
            c = R(cim.l[:, None, None], cim.u[:, None, None]); re = re - c * Gi; im = im + c * Gr
    return CM(re, im)


def assemble(blocks, B):
    nb = len(blocks)
    z = np.zeros((B, 4 * nb, 4 * nb))
    rl, ru, il, iu = z.copy(), z.copy(), z.copy(), z.copy()
    for a in range(nb):
        for c in range(a, nb):
            M = blocks[a][c]
            if M is None:
                continue
            sa, sc = slice(4 * a, 4 * a + 4), slice(4 * c, 4 * c + 4)
            rl[:, sa, sc] = M.re.l; ru[:, sa, sc] = M.re.u; il[:, sa, sc] = M.im.l; iu[:, sa, sc] = M.im.u
            if c != a:
                rl[:, sc, sa] = np.swapaxes(M.re.l, 1, 2); ru[:, sc, sa] = np.swapaxes(M.re.u, 1, 2)
                il[:, sc, sa] = -np.swapaxes(M.im.u, 1, 2); iu[:, sc, sa] = -np.swapaxes(M.im.l, 1, 2)
    return CM(R(rl, ru), R(il, iu))


def kprime(lev, mu, K, aliases=None, return_aliases=False):
    """K: 4 A-arrays of shape (B,). Keep optional aliases fixed over a box.
    Return the original triple, or append its aliases when return_aliases=True.
    """
    B = K[0].v.l.shape[0]
    rep = lambda x: R(np.repeat(x.l[:, None], 81, 1), np.repeat(x.u[:, None], 81, 1))
    P = [(A(rep(K[m].v), [rep(x) for x in K[m].d]) + TWOPI * LS[:, m].astype(float)[None]) * THIRD for m in range(4)]
    if lev.b == 1:
        g0, ws, al, be = gw(P, return_alpha_beta=True)
        Aa = const(R(np.ones_like(P[0].v.l)))
        z = const(R(np.zeros_like(P[0].v.l)))
        r = [z, z, z, z]
        v = g0
    else:
        Aa, ws, g0, r = lev.symbol(P)
        al, be, v = alpha_beta(Aa, ws, g0, r)
    amp = None
    for m in range(4):
        f = (1. + 2. * acos(P[m])) * THIRD
        amp = f if amp is None else amp * f
    a2 = amp.sqr()
    s0_, sr_ = (slice(None), 0), (slice(None), slice(1, None))
    s0 = asub(a2, s0_)
    rc = [asum(asub(a2, sr_) * asub(v[m], sr_)) for m in range(4)]
    tt = lev.tstep
    Ac = (s0 * asub(Aa, s0_)) * tt
    rcf = [(s0 * asub(r[m], s0_) + rc[m]) * tt for m in range(4)]
    alc, bec, _ = alpha_beta(Ac, [asub(x, s0_) for x in ws], [asub(x, s0_) for x in g0], rcf)
    # Select S once from the interval midpoint enclosure; freeze it for the center evaluation.
    NS = lev.NS
    cen = 0.5 * (al.v.l + al.v.u); cen[:, 0] = -INF
    cen = np.where(np.isnan(cen), INF, cen)
    if aliases is None:
        Sidx = np.argsort(cen, 1, kind="stable")[:, :NS]
    else:
        Sidx = np.asarray(aliases, dtype=np.int64)
        if Sidx.shape != (B, NS):
            raise ValueError("alias selection has the wrong shape")
        if not ((Sidx >= 0) & (Sidx < 81)).all():
            raise ValueError("alias index outside 0,...,80")
        if not (Sidx == 0).any(1).all():
            raise ValueError("the regular alias 0 must be retained")
        if NS > 1 and (np.diff(np.sort(Sidx, axis=1), axis=1) == 0).any():
            raise ValueError("retained aliases must be distinct")
    inS = np.zeros(cen.shape, bool); inS[np.arange(B)[:, None], Sidx] = True
    dr = al - mu
    okm = (dr.v.l > 0) | inS
    ok = okm.all(1)
    om = adiv_pos(a2, awhere(okm & ~inS, dr, 1.))
    om = awhere(~inS, om)
    Om0 = asum(om)
    Om1 = asum(om * (2. * al - 1.))
    Bv = [asum(om * be[m]) for m in range(4)]
    tk = lambda x: R(np.take_along_axis(x.l, Sidx, 1), np.take_along_axis(x.u, Sidx, 1))
    gat = lambda x: A(tk(x.v), [tk(d) for d in x.d])
    alS = gat(al); beS = [gat(x) for x in be]; ampS = gat(amp)
    allq = [alc, Om0, Om1] + bec + Bv
    for x in allq:
        ok = ok & afin(x)
    for x in [alS, ampS] + beS:
        ok = ok & afin(x).all(1)
    alc, Om0, Om1 = [awhere(ok, x) for x in (alc, Om0, Om1)]
    bec = [awhere(ok, x) for x in bec]; Bv = [awhere(ok, x) for x in Bv]
    okS = np.repeat(ok[:, None], NS, 1)
    alS, ampS = awhere(okS, alS), awhere(okS, ampS); beS = [awhere(okS, x) for x in beS]
    col = lambda x, i: asub(x, (slice(None), i))
    G = GAMMA
    C = {}
    a1, a2_ = NS, NS + 1
    for i in range(NS):
        ali, ampi, bei = col(alS, i), col(ampS, i), [col(x, i) for x in beS]
        C[(i, i)] = [(ali - mu, None, I4)]
        C[(i, a1)] = [(ampi * (alc - 1.), None, CHIR)] + [(None, ampi * bec[m], CHIR @ G[m]) for m in range(4)]
        C[(i, a2_)] = [(ampi * (2. * ali - 1.), None, CHIR)] + [(None, 2. * (ampi * bei[m]), CHIR @ G[m]) for m in range(4)]
    C[(a1, a1)] = [(-(Om0 * (1. - alc)), None, I4)]
    C[(a2_, a2_)] = [(-Om0, None, I4)]
    # -2 - P,  P = (alc-1) Om1 + i (2 (alc-1) B - Om1 bec)-slash + 2 bec-slash B-slash
    C[(a1, a2_)] = ([(-2. - (alc - 1.) * Om1, None, I4)] +
                    [(None, -(2. * ((alc - 1.) * Bv[m]) - Om1 * bec[m]), G[m]) for m in range(4)] +
                    [(-(2. * (bec[m] * Bv[n])), None, G[m] @ G[n]) for m in range(4) for n in range(4)])
    nb = NS + 2

    def K12(sel):
        blk = [[None] * nb for _ in range(nb)]
        for (a_, c_), terms in C.items():
            blk[a_][c_] = build([(None if x is None else sel(x), None if y is None else sel(y), g_) for x, y, g_ in terms], B)
        return assemble(blk, B)
    Kv = K12(lambda a_: a_.v)
    Kd = [K12(lambda a_, j=j: a_.d[j]) for j in range(4)]
    return (Kv, Kd, ok, Sidx.copy()) if return_aliases else (Kv, Kd, ok)


# ---------------- certified inertia / norms ----------------
def cmul_right(K, V):
    n = V.shape[-1]; Vr, Vi = V.real, V.imag; ar = ai = None
    for j in range(n):
        kr = R(K.re.l[:, :, j, None], K.re.u[:, :, j, None]); ki = R(K.im.l[:, :, j, None], K.im.u[:, :, j, None])
        vr, vi = Vr[:, None, j, :], Vi[:, None, j, :]
        tr = kr * vr - ki * vi; ti = kr * vi + ki * vr
        ar = tr if ar is None else ar + tr; ai = ti if ai is None else ai + ti
    return CM(ar, ai)


def cmul_left(Vh, K):
    n = Vh.shape[-1]; Vr, Vi = Vh.real, Vh.imag; ar = ai = None
    for j in range(n):
        kr = R(K.re.l[:, None, j, :], K.re.u[:, None, j, :]); ki = R(K.im.l[:, None, j, :], K.im.u[:, None, j, :])
        vr, vi = Vr[:, :, j, None], Vi[:, :, j, None]
        tr = kr * vr - ki * vi; ti = kr * vi + ki * vr
        ar = tr if ar is None else ar + tr; ai = ti if ai is None else ai + ti
    return CM(ar, ai)


# Keep the original products for separately attributed regression only.
cmul_right_slow, cmul_left_slow = cmul_right, cmul_left
from interval_congruence_fast import install as install_congruence
cmul_right, cmul_left = install_congruence(R, CM, dn, up)

def mag_up(M):
    a = np.maximum(np.abs(M.re.l), np.abs(M.re.u)); b = np.maximum(np.abs(M.im.l), np.abs(M.im.u))
    return (R(a).sqr() + R(b).sqr()).sqrt().u


def rowsum_up(x):
    return up(np.sum(x, -1) * (1 + 4.0 * x.shape[-1] * U53))


def mid(K):
    Kc = 0.5 * (K.re.l + K.re.u) + 1j * 0.5 * (K.im.l + K.im.u)
    good = np.isfinite(Kc).all((1, 2))
    Kc = np.where(good[:, None, None], Kc, 0.)
    return 0.5 * (Kc + np.conj(np.swapaxes(Kc, 1, 2))), good


def gersh(K):
    """returns (centre interval lo/hi, radius up, eV = ||V^H V - I||_inf up, good) for M = V^H K V, V = eigvecs(mid K)."""
    Kc, good = mid(K)
    _, V = np.linalg.eigh(Kc)
    Vh = np.conj(np.swapaxes(V, 1, 2))
    M = cmul_left(Vh, cmul_right(K, V))
    n = Kc.shape[-1]; dg = np.arange(n)
    mg = mag_up(M); mg[:, dg, dg] = 0.
    E = cmul_left(Vh, CM(R(V.real), R(V.imag)))
    E = CM(E.re - np.eye(n)[None], E.im)
    eV = rowsum_up(mag_up(E)).max(1)
    return M.re.l[:, dg, dg], M.re.u[:, dg, dg], rowsum_up(mg), eV, good & (eV < 0.5)


def inertia_direct(K):
    cl, cu, Rr, eV, good = gersh(K)
    neg = up(cu + Rr) < 0; posd = dn(cl - Rr) > 0
    ok = (neg | posd).all(1) & good
    return np.where(ok, neg.sum(1), -1)


def herm_norm_up(K):
    """||H||_2 for every H in the Hermitian interval matrix K: Gershgorin on V^H mid V, Ostrowski, + || |rad| ||_2."""
    Kc, good = mid(K)
    C = CM(R(Kc.real), R(Kc.imag))
    cl, cu, Rr, eV, g2 = gersh(C)
    lam = up(np.maximum(np.abs(cl), np.abs(cu)) + Rr).max(1)
    nc = up(lam / dn(1. - eV))
    rad = np.maximum(np.maximum(up(K.re.u - Kc.real), up(Kc.real - K.re.l)), 0.)
    radi = np.maximum(np.maximum(up(K.im.u - Kc.imag), up(Kc.imag - K.im.l)), 0.)
    rr = (R(rad).sqr() + R(radi).sqr()).sqrt().u
    r1 = up(np.sum(rr, 1) * (1 + 4 * Kc.shape[-1] * U53)).max(1); ri = up(np.sum(rr, 2) * (1 + 4 * Kc.shape[-1] * U53)).max(1)
    nr = up(np.sqrt(up(r1 * ri)) * (1 + 1e-15))
    out = up(nc + nr)
    return np.where(good & g2 & np.isfinite(out), out, INF)


def coarse_A(lo, hi):
    z = R(np.zeros(len(lo))); o = R(np.ones(len(lo)))
    return [A(R(lo[:, m], hi[:, m]), [o if j == m else z for j in range(4)]) for m in range(4)]


def box_test(lev, mu, lo, hi, direct=True):
    """certified: Re X_K(k) - mu > 0 for all k in prod [lo, hi]."""
    Kv, Kd, okb, aliases = kprime(lev, mu, coarse_A(lo, hi), return_aliases=True)
    nd = inertia_direct(Kv) if direct else np.full(len(lo), -1)
    ok_direct = okb & (nd == 4)
    kc = 0.5 * (lo + hi)
    hw = np.maximum(up(kc - lo), up(hi - kc))
    K0, _, ok0 = kprime(lev, mu, coarse_A(kc, kc), aliases=aliases)
    cl, cu, Rr, eV, good = gersh(K0)
    neg = up(cu + Rr) < 0; posd = dn(cl - Rr) > 0
    dist = np.where(neg, -up(cu + Rr), dn(cl - Rr))
    marg = dn(dist.min(1) / up(1. + eV))
    eps = np.zeros(len(lo)); con = np.zeros((len(lo), 4))
    for j in range(4):
        con[:, j] = up(hw[:, j] * herm_norm_up(Kd[j]))
        eps = up(eps + con[:, j])
    ok_mv = okb & ok0 & good & (neg | posd).all(1) & (neg.sum(1) == 4) & (marg > eps)
    con = np.where(np.isfinite(con), con, 1e300 * hw)
    return ok_direct | ok_mv, dict(marg=np.where(ok0, marg, -1.), eps=eps, direct=ok_direct, mv=ok_mv, con=con, aliases=aliases)


def in_simplex(lo, hi):
    return (np.maximum.accumulate(lo, axis=1) <= hi).all(1)


def implies(mu):
    M = R(mu)
    return {"min_k lambda_min(Re X_K) >": mu, "sup_k ||b_hat|| <": float(M.sqrt().inv().u),
            "sup_k ||H_b|| <": float((M.inv() - 1.).sqrt().u), "delta_free <": float((1. - M).sqrt().u),
            "min_k sigma_min(X_K) >": float(M.sqrt().l)}


def main():
    b = int(sys.argv[2])
    from fractions import Fraction
    requested_mu = Fraction(sys.argv[3])
    mu = float(rational_interval(requested_mu).u)
    m = int(sys.argv[4]) if len(sys.argv) > 4 else 8
    maxd = int(sys.argv[5]) if len(sys.argv) > 5 else 6
    out = sys.argv[6] if len(sys.argv) > 6 else os.path.join(HERE, "cert_b%d.json" % b)
    batch = {1: 256, 3: 8}.get(b, 1)
    lev = Level(b)
    lev.NS = int(sys.argv[7]) if len(sys.argv) > 7 else 1
    t0 = time.time()
    h = float(PI.u) / m
    idx = np.array(list(itertools.combinations_with_replacement(range(m), 4)), float)
    lo = np.where(idx == 0, 0., dn(idx * h)); hi = np.where(idx == m - 1, float(PI.u), up((idx + 1) * h))
    queue = [(lo, hi, 0)]
    st = {"boxes_tested": 0, "certified_direct": 0, "certified_meanvalue_only": 0, "certified_by_depth": {}, "failed_at_maxdepth": 0}
    failed = []
    while queue:
        lo, hi, d = queue.pop(0)
        okall = np.zeros(len(lo), bool); con = np.zeros((len(lo), 4))
        for s_ in range(0, len(lo), batch):
            okb, info = box_test(lev, mu, lo[s_:s_ + batch], hi[s_:s_ + batch], direct=False)
            okall[s_:s_ + batch] = okb; con[s_:s_ + batch] = info["con"]
            st["certified_direct"] += int(info["direct"].sum())
            st["certified_meanvalue_only"] += int((info["mv"] & ~info["direct"]).sum())
        st["boxes_tested"] += len(lo)
        st["certified_by_depth"][str(d)] = st["certified_by_depth"].get(str(d), 0) + int(okall.sum())
        bl, bh = lo[~okall], hi[~okall]
        print("depth %d: tested %d, failed %d, %.1fs" % (d, len(lo), len(bl), time.time() - t0), flush=True)
        if len(bl) == 0:
            continue
        if d >= maxd:
            st["failed_at_maxdepth"] += len(bl)
            failed += [[list(x), list(y)] for x, y in zip(bl[:50], bh[:50])]
            continue
        # split the two directions with the largest mean-value contributions hw_mu ||dK'/dk_mu|| (4 children)
        md = 0.5 * (bl + bh)
        cf = con[~okall]
        top = np.argsort(-cf, 1)[:, :2]
        sel = np.zeros_like(cf, bool); sel[np.arange(len(cf))[:, None], top] = True
        cl_, ch_ = [], []
        for sg in itertools.product((0, 1), repeat=4):
            sg = np.array(sg, bool)[None]
            if (sg & ~sel).any(1).all():
                continue
            okrow = ~(sg & ~sel).any(1)
            nl = np.where(sel & sg, md, bl)[okrow]; nh = np.where(sel & ~sg, md, bh)[okrow]
            keep = in_simplex(nl, nh)
            cl_.append(nl[keep]); ch_.append(nh[keep])
        queue.append((np.concatenate(cl_), np.concatenate(ch_), d + 1))
    res = {"b": b, "mu": mu, "requested_mu_exact": str(requested_mu), "frozen_aliases": True, "meanvalue_only_cover": True, "regular_b1_alpha_beta": True, "interval_congruence": "outward_endpoint_dot_products", "m": m, "maxdepth": maxd, "NS": lev.NS, "certified": st["failed_at_maxdepth"] == 0, "stats": st,
           "failed_boxes_first50": failed, "time_s": time.time() - t0, "implies": implies(mu),
           "rigor": "IEEE 754 binary64 basic arithmetic and sqrt; outward rounding by nextafter (w26_ivl_w11 R); rational Machin pi; Taylor sine/cosine endpoints; frozen alias selection; "
                    "float sums inflated by 2 n 2^-53; eigh only for congruence matrices (V^H V - I certified)"}
    json.dump(res, open(out, "w"), indent=1)
    print(json.dumps({k: res[k] for k in ("b", "mu", "certified", "stats", "time_s", "implies")}))


if __name__ == "__main__":
    main()


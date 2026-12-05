# Closed forms of coupling_flow_exact_sign.md T1 (lines 73-88) in the rescaled variables of T2(b):
#   G_a(lam; x, t) = lam^2 beta_a(lam x, lam t),   lam = None means lam = 1 (direct: G_a = beta_a(x, t)).
# Building blocks (entire in lam):
#   S_v = sin(lam y_v)/lam,  C_v = (1 - cos(lam y_v))/lam^2,  kappa = -1 + lam^2 sum C,
#   omega^2 = 1 + 2 lam^4 sum_{mu<nu} C_mu C_nu,  P = (omega+kappa)/lam^2 = sum C + 2 lam^2 W/(omega+1),
#   lam^2 g = omega/P,  Ms = sin(m_1)/lam,  Mc = cos m_1,  c_2 = cos 2m_1,  s_2 = sin 2m_1.
# Series variable h: t = t0 + h (q = t in direct mode).
from fractions import Fraction
from math import factorial
import numpy as np
from arith import RI, TS, sincos, sinccosc


class FKit:
    """Floating point / mpmath kit (non-rigorous reference). xp provides sin, cos, sqrt."""

    def __init__(self, xp):
        self.xp = xp

    def k(self, r):
        return float(r) if self.xp is np else self.xp.mpf(Fraction(r).numerator) / Fraction(r).denominator

    def inv(self, e):
        return 1 / e

    def sqrt(self, e):
        return self.xp.sqrt(e)

    def sqr(self, e):
        return e * e

    def sc(self, u):
        return self.xp.sin(u), self.xp.cos(u)

    def sinc_cosc(self, u):
        return self.xp.sin(u) / u, (1 - self.xp.cos(u)) / (u * u)


class IKit:
    """Rigorous real-interval kit."""

    def k(self, r):
        return RI.const(r)

    def inv(self, e):
        return e.recip()

    def sqrt(self, e):
        return e.sqrt()

    def sqr(self, e):
        return e.sqr()

    def sc(self, u):
        return sincos(u)

    def sinc_cosc(self, u):
        return sinccosc(u)


def _pow_coef(kit, slope, j):
    """slope^j / j!  (slope: rational or element)."""
    if isinstance(slope, (int, Fraction)):
        return kit.k(Fraction(slope) ** j / factorial(j))
    p = slope
    for _ in range(j - 1):
        p = p * slope
    return p * kit.k(Fraction(1, factorial(j)))


def _is_zero(slope):
    return isinstance(slope, (int, Fraction)) and slope == 0


def sin_aff(kit, u, slope, n):
    s, c = kit.sc(u)
    if _is_zero(slope) or n == 0:
        return TS([s], n), TS([c], n)
    ds = [s, c, -s, -c]
    S = [s] + [ds[j % 4] * _pow_coef(kit, slope, j) for j in range(1, n + 1)]
    C = [c] + [ds[(j + 1) % 4] * _pow_coef(kit, slope, j) for j in range(1, n + 1)]
    return TS(S, n), TS(C, n)


def SC_block(kit, lam, y, c, n):
    """Series in h of S = sin(lam(y + c h))/lam and C = (1 - cos(lam(y + c h)))/lam^2."""
    if lam is None:
        s, co = sin_aff(kit, y, c, n)
        return s, 1 - co
    u = lam * y
    sn, cs = kit.sc(u)
    snc, csc = kit.sinc_cosc(u)
    S0 = y * snc
    C0 = kit.sqr(y) * csc
    if _is_zero(c) or n == 0:
        return TS([S0], n), TS([C0], n)
    ds = [sn, cs, -sn, -cs]          # sin^{(j)}(u)
    dc = [cs, -sn, -cs, sn]          # cos^{(j)}(u)
    Sl = [S0]
    Cl = [C0, y * snc * kit.k(c)]
    lp = [None, None]                # lam^{j}
    lpow = {0: None, 1: lam}
    for j in range(2, n + 1):
        lpow[j] = lpow[j - 1] * lam
    for j in range(1, n + 1):
        cj = kit.k(Fraction(c) ** j / factorial(j))
        t = ds[j % 4] * cj
        if j - 1 >= 1:
            t = t * lpow[j - 1]
        Sl.append(t)
    for j in range(2, n + 1):
        cj = kit.k(Fraction(c) ** j / factorial(j))
        t = -(dc[j % 4] * cj)
        if j - 2 >= 1:
            t = t * lpow[j - 2]
        Cl.append(t)
    return TS(Sl, n), TS(Cl, n)


def trig_m1(kit, lam, m1, cm, n):
    """Ms = sin(m_1)/lam, Mc = cos m_1, c_2 = cos 2m_1, lam*s_2 = lam sin 2m_1 (series in h), m_1 = lam(m1 + cm h)."""
    Ms, _ = SC_block(kit, lam, m1, cm, n)
    if lam is None:
        u = m1; sl = cm
    else:
        u = lam * m1; sl = 0 if cm == 0 else lam * kit.k(cm)
    _, Mc = sin_aff(kit, u, sl, n)
    u2 = u * 2
    sl2 = 0 if _is_zero(sl) else (sl * 2 if not isinstance(sl, Fraction) else 2 * sl)
    s2, c2 = sin_aff(kit, u2, sl2, n)
    lamS2 = s2 if lam is None else s2 * lam
    return Ms, Mc, c2, lamS2


def G_pair(kit, lam, x, t0, n, want=(0, 1)):
    """Returns dict a -> TS of G_a(lam; x, t0+h) up to order n."""
    if hasattr(kit, 'lam2'):
        L2 = kit.lam2(lam); L4 = kit.sqr(L2)
    else:
        L2 = 1 if lam is None else kit.sqr(lam)
        L4 = 1 if lam is None else kit.sqr(L2)
    blk = kit.SC_block if hasattr(kit, 'SC_block') else (lambda l, y, c, n: SC_block(kit, l, y, c, n))
    trig = kit.trig_m1 if hasattr(kit, 'trig_m1') else (lambda l, m, c, n: trig_m1(kit, l, m, c, n))
    one = 1
    blocks = [blk(lam, x[v], 0, n) for v in range(4)]
    S = [b[0] for b in blocks]
    C = [b[1] for b in blocks]

    def scal(Cs):
        sumC = Cs[0] + Cs[1] + Cs[2] + Cs[3]
        W = (Cs[0] * Cs[1] + Cs[0] * Cs[2] + Cs[0] * Cs[3] + Cs[1] * Cs[2] + Cs[1] * Cs[3]
             + Cs[2] * Cs[3])
        om2 = 1 + (W * L4) * 2
        om = om2.sqrt(kit)
        P = sumC + (W * L2) * 2 * (om + 1).recip(kit)
        kap = sumC * L2 - 1
        lg = om.div(P, kit)
        return sumC, om2, om, kap, lg

    sumC, om2, om, kap, lg = scal(C)
    out = {}
    for a in want:
        xa = x[a] + t0
        Sa, Ca = blk(lam, xa, 1, n)
        Sp = list(S); Cp = list(C)
        Sp[a] = Sa; Cp[a] = Ca
        sumCp, om2p, omp, kapp, lgp = scal(Cp)
        if a == 1:
            m1 = x[1] + t0 * kit.k(Fraction(1, 2)) if not _is_zero(t0) else x[1]
            cm = Fraction(1, 2)
        else:
            m1 = x[1]
            cm = 0
        Ms, Mc, c2, lamS2 = trig(lam, m1, cm, n)
        # s.t - s_1 t_1 = lam^2 sum_{v != 1} S_v S'_v
        SSn1 = S[0] * Sp[0] + S[2] * Sp[2] + S[3] * Sp[3]
        S11 = S[1] * Sp[1]
        kk = kap * kapp
        X1 = kap * Sp[1] + kapp * S[1]            # (kappa t_1 + kappa' s_1)/lam
        Y = -(SSn1 * L2) + c2 * (S11 * L2 - kk) + lamS2 * X1
        ssum = om + omp
        Brk = om2 * ssum * (kapp * c2 - lamS2 * Sp[1]) - kap * om2 * omp + (om * 2 + omp) * kap * Y
        den = om2 * om * omp * ssum * ssum
        lt2 = -(lg * Brk).div(den, kit)
        oo = om * omp
        ioo = oo.recip(kit)
        SS = SSn1 + S11
        A = Ms * (1 - (kk - SS * L2) * ioo) - Mc * X1 * ioo
        dk = (C[a] - Cp[a]) * L2                  # kappa - kappa'
        Bs = None
        for mu in (0, 2, 3):
            if mu == a:
                t1 = kap * Sp[mu] - kapp * S[mu]
            else:
                t1 = dk * S[mu]
            if a == 1:
                cr = S[mu] * (S[1] - Sp[1])
            elif mu == 0:
                cr = S[1] * (Sp[0] - S[0])
            else:
                cr = None
            term = Mc * t1
            if cr is not None:
                term = term - Ms * cr * L2
            term = term * term
            Bs = term if Bs is None else Bs + term
        if a == 0:
            d0 = S[0] - Sp[0]
            Bs = Bs + (S[2] * S[2] + S[3] * S[3]) * (d0 * d0) * (Ms * Ms) * L4
        lt3 = (lg * lgp * (A * A + Bs * ioo * ioo)).div(ssum * ssum, kit) * kit.k(Fraction(1, 2))
        out[a] = lt2 + lt3
    return out


def tadpole_f(k, xp=np):
    """tau of T1 (float reference)."""
    kap = -1 + sum(1 - xp.cos(kv) for kv in k)
    s2 = sum(xp.sin(kv) ** 2 for kv in k)
    w = xp.sqrt(kap * kap + s2)
    g = w / (w + kap)
    return -g * (s2 * xp.cos(k[1]) + kap * xp.sin(k[1]) ** 2) / w ** 3


def Ffun(x):
    r2 = x[0] * x[0] + x[1] * x[1] + x[2] * x[2] + x[3] * x[3]
    return 8 * x[1] ** 2 / r2 ** 3 + 16 * x[1] ** 2 * (x[0] ** 2 - x[1] ** 2) / r2 ** 4

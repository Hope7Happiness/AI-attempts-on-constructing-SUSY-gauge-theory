# eps-mode kit: lam^2 = eps, first-order forward derivative in eps (dual numbers over real intervals).
# Every rescaled building block is an entire function of eps through
#   sigma(z) = sin(sqrt z)/sqrt z,  kc(z) = cos(sqrt z),  gam(z) = (1 - cos sqrt z)/z,   z = eps*y^2 >= 0,
#   sigma' (increasing on [0,14]),  kc' = -sigma/2,  gam' (increasing on [0,18]);
#   sigma, kc decreasing on [0, pi^2], gam decreasing on [0, 4 pi^2].
# Used only with z <= 4.5 (checked; z = eps*y^2 <= 4 + rounding), q-order n <= 2.
import numpy as np
from fractions import Fraction
from math import factorial
from arith import RI, TS, _dn, _up

NS = 14
_SIG = [RI.const(Fraction((-1) ** n, factorial(2 * n + 1))) for n in range(NS + 1)]
_KC = [RI.const(Fraction((-1) ** n, factorial(2 * n))) for n in range(NS + 1)]
_GAM = [RI.const(Fraction((-1) ** n, factorial(2 * n + 2))) for n in range(NS + 1)]
_DSIG = [RI.const(Fraction((-1) ** n * n, factorial(2 * n + 1))) for n in range(1, NS + 1)]
_DGAM = [RI.const(Fraction((-1) ** n * n, factorial(2 * n + 2))) for n in range(1, NS + 1)]
# first omitted term magnitudes at z (alternating series with decreasing terms for z <= 4.5)
_TAIL = {
    'sig': lambda z: z ** (NS + 1) / float(factorial(2 * NS + 3)),
    'kc': lambda z: z ** (NS + 1) / float(factorial(2 * NS + 2)),
    'gam': lambda z: z ** (NS + 1) / float(factorial(2 * NS + 4)),
    'dsig': lambda z: (NS + 1) * z ** NS / float(factorial(2 * NS + 3)),
    'dgam': lambda z: (NS + 1) * z ** NS / float(factorial(2 * NS + 4)),
}
_COEF = {'sig': _SIG, 'kc': _KC, 'gam': _GAM, 'dsig': _DSIG, 'dgam': _DGAM}
_INC = {'sig': False, 'kc': False, 'gam': False, 'dsig': True, 'dgam': True}


def _thin(name, z):
    Z = RI(z)
    cs = _COEF[name]
    acc = cs[-1] + RI(np.zeros_like(z))
    for c in reversed(cs[:-1]):
        acc = acc * Z + c
    e = _TAIL[name](np.abs(z)) * (1 + 1e-10) + 1e-300
    return RI(_dn(acc.lo - e), _up(acc.hi + e))


def sfun(name, Z):
    """Exact-range enclosure on an interval Z subset [0, 4.5]."""
    lo = np.maximum(Z.lo, 0.0); hi = Z.hi
    bad = ~((Z.lo >= -1e-300) & (hi <= 4.5))
    lo = np.where(bad, 0.0, lo); hi = np.where(bad, 0.0, hi)
    k = lo.shape[0]
    v = _thin(name, np.concatenate([lo, hi]))
    a, b = RI(v.lo[:k], v.hi[:k]), RI(v.lo[k:], v.hi[k:])
    if _INC[name]:
        out = RI(a.lo, b.hi)
    else:
        out = RI(b.lo, a.hi)
    out.lo = np.where(bad, np.nan, out.lo)
    return out


class Dual:
    __slots__ = ('v', 'd')

    def __init__(s, v, d):
        s.v = v; s.d = d

    @staticmethod
    def _c(o):
        if isinstance(o, Dual):
            return o
        if isinstance(o, (RI, int, float, Fraction)):
            return Dual(o, None)
        return NotImplemented

    def __add__(s, o):
        if isinstance(o, TS):
            return NotImplemented
        o = Dual._c(o)
        d = s.d if o.d is None else (o.d if s.d is None else s.d + o.d)
        return Dual(s.v + o.v if not isinstance(s.v, (int, Fraction)) else o.v + s.v, d)

    def __radd__(s, o):
        return s + o

    def __neg__(s):
        return Dual(-s.v, None if s.d is None else -s.d)

    def __sub__(s, o):
        if isinstance(o, TS):
            return NotImplemented
        return s + (-Dual._c(o))

    def __rsub__(s, o):
        return Dual._c(o) + (-s)

    def __mul__(s, o):
        if isinstance(o, TS):
            return NotImplemented
        o = Dual._c(o)
        v = s.v * o.v
        d = None
        if o.d is not None:
            d = s.v * o.d
        if s.d is not None:
            t = s.d * o.v
            d = t if d is None else d + t
        return Dual(v, d)

    def __rmul__(s, o):
        return s * o

    def sqr(s):
        v = s.v.sqr()
        return Dual(v, None if s.d is None else (s.v * s.d) * 2)

    def recip(s):
        w = s.v.recip()
        return Dual(w, None if s.d is None else -(s.d * w.sqr()))

    def sqrt(s):
        r = s.v.sqrt()
        return Dual(r, None if s.d is None else s.d * (r * 2).recip())


def _fz(name, z):
    """f(z) for a Dual z (v: RI, d: RI or None)."""
    v = sfun(name, z.v)
    if z.d is None:
        return Dual(v, None)
    if name == 'sig':
        dv = sfun('dsig', z.v)
    elif name == 'gam':
        dv = sfun('dgam', z.v)
    elif name == 'kc':
        dv = sfun('sig', z.v) * Fraction(-1, 2)
    return Dual(v, dv * z.d)


class EKit:
    """lam argument = E = Dual(eps interval, 1)."""

    def k(self, r):
        return RI.const(r)

    def inv(self, e):
        return e.recip()

    def sqrt(self, e):
        return e.sqrt()

    def sqr(self, e):
        return e.sqr() if isinstance(e, (RI, Dual)) else e * e

    def lam2(self, E):
        return E

    def SC_block(self, E, y, c, n):
        assert n <= 2
        y2 = y.sqr()
        z = E * y2
        sg = _fz('sig', z)
        S0 = sg * y
        C0 = _fz('gam', z) * y2
        if c == 0:
            return TS([S0], n), TS([C0], n)
        c = Fraction(c)
        kc = _fz('kc', z)
        S = [S0, kc * RI.const(c)]
        C = [C0, sg * y * RI.const(c)]
        if n >= 2:
            S.append(E * sg * y * RI.const(-c * c / 2))
            C.append(kc * RI.const(c * c / 2))
        return TS(S, n), TS(C, n)

    def trig_m1(self, E, m1, cm, n):
        assert n <= 2
        Ms, _ = self.SC_block(E, m1, cm, n)
        m2 = m1.sqr()
        z1 = E * m2
        z2 = E * (m2 * 4)
        kc1 = _fz('kc', z1); kc2 = _fz('kc', z2); sg2 = _fz('sig', z2)
        lamS2_0 = E * sg2 * m1 * 2
        cm = Fraction(cm)
        if cm == 0:
            return Ms, TS([kc1], n), TS([kc2], n), TS([lamS2_0], n)
        sg1 = _fz('sig', z1)
        Mc = [kc1, E * sg1 * m1 * RI.const(-cm)]
        c2 = [kc2, E * sg2 * m1 * RI.const(-4 * cm)]
        lS = [lamS2_0, E * kc2 * RI.const(2 * cm)]
        if n >= 2:
            Mc.append(E * kc1 * RI.const(-cm * cm / 2))
            c2.append(E * kc2 * RI.const(-2 * cm * cm))
            lS.append(E * E * sg2 * m1 * RI.const(-4 * cm * cm))
        return Ms, TS(Mc, n), TS(c2, n), TS(lS, n)

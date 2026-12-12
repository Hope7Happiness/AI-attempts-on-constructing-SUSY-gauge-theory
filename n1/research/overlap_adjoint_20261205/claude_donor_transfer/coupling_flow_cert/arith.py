# Rigorous interval arithmetic (outward rounded, numpy-vectorized),
# truncated Taylor series in one variable.
# Rigor: +,-,*,/,sqrt are IEEE-754 round-to-nearest; every result is widened by one ulp
# (np.nextafter) in the outward direction.  sin, cos, sinc, cosc of thin points are
# evaluated by their Taylor series in interval arithmetic plus an explicit Lagrange/alternating
# remainder; no libm transcendental enters any certified bound.  pi is enclosed by
# [fl(pi), nextafter(fl(pi))].
import numpy as np
from fractions import Fraction
from math import factorial

INF = np.inf
_dn = lambda x: np.nextafter(x, -INF)
_up = lambda x: np.nextafter(x, INF)


def f2i(fr):
    fr = Fraction(fr)
    f = float(fr)  # correctly rounded
    if Fraction(f) == fr:
        return f, f
    return float(np.nextafter(f, -INF)), float(np.nextafter(f, INF))


class RI:
    __slots__ = ('lo', 'hi')
    __array_priority__ = 1000

    def __init__(self, lo, hi=None):
        self.lo = lo
        self.hi = lo if hi is None else hi

    @staticmethod
    def const(c):
        lo, hi = f2i(c)
        return RI(np.float64(lo), np.float64(hi))

    def _c(o):
        if isinstance(o, RI):
            return o
        if isinstance(o, (int, Fraction)):
            return RI.const(o)
        if isinstance(o, float):  # floats used only for exactly representable constants
            return RI(np.float64(o), np.float64(o))
        return NotImplemented

    def __add__(s, o):
        if not isinstance(o, (RI, int, float, Fraction)):
            return NotImplemented
        o = RI._c(o)
        return RI(_dn(s.lo + o.lo), _up(s.hi + o.hi))
    __radd__ = __add__

    def __sub__(s, o):
        if not isinstance(o, (RI, int, float, Fraction)):
            return NotImplemented
        o = RI._c(o)
        return RI(_dn(s.lo - o.hi), _up(s.hi - o.lo))

    def __rsub__(s, o):
        o = RI._c(o)
        return RI(_dn(o.lo - s.hi), _up(o.hi - s.lo))

    def __neg__(s):
        return RI(-s.hi, -s.lo)

    def __mul__(s, o):
        if not isinstance(o, (RI, int, float, Fraction)):
            return NotImplemented
        if isinstance(o, float) or (isinstance(o, (int, Fraction)) and Fraction(o) == Fraction(float(o))):
            c = float(o)
            if c >= 0:
                return RI(_dn(s.lo * c), _up(s.hi * c))
            return RI(_dn(s.hi * c), _up(s.lo * c))
        o = RI._c(o)
        a = s.lo * o.lo; b = s.lo * o.hi; c = s.hi * o.lo; d = s.hi * o.hi
        lo = np.minimum(np.minimum(a, b), np.minimum(c, d))
        hi = np.maximum(np.maximum(a, b), np.maximum(c, d))
        return RI(_dn(lo), _up(hi))
    __rmul__ = __mul__

    def sqr(s):
        a = s.lo * s.lo; b = s.hi * s.hi
        mn = np.minimum(a, b); mx = np.maximum(a, b)
        mn = np.where((s.lo <= 0) & (s.hi >= 0), 0.0, mn)
        return RI(np.maximum(_dn(mn), 0.0), _up(mx))

    def recip(s):
        with np.errstate(divide='ignore', invalid='ignore'):
            ok = (s.lo > 0) | (s.hi < 0)
            lo = np.where(ok, _dn(1.0 / s.hi), np.nan)
            hi = np.where(ok, _up(1.0 / s.lo), np.nan)
        return RI(lo, hi)

    def __truediv__(s, o):
        if not isinstance(o, (RI, int, float, Fraction)):
            return NotImplemented
        if isinstance(o, (int, float, Fraction)):
            return s * RI.const(Fraction(1) / Fraction(o))
        return s * o.recip()

    def __rtruediv__(s, o):
        return RI._c(o) * s.recip()

    def sqrt(s):
        lo = np.where(s.lo >= 0, _dn(np.sqrt(np.maximum(s.lo, 0.0))), np.nan)
        lo = np.maximum(lo, 0.0)
        return RI(lo, _up(np.sqrt(s.hi)))

    def mag(s):  # upper bound of |x|
        return np.maximum(np.abs(s.lo), np.abs(s.hi))

    def __getitem__(s, i):
        return RI(s.lo[i], s.hi[i])

    def __repr__(s):
        return 'RI(%r, %r)' % (s.lo, s.hi)


def hull(a, b):
    return RI(np.minimum(a.lo, b.lo), np.maximum(a.hi, b.hi))


PI = RI(np.float64(np.pi), _up(np.float64(np.pi)))     # fl(pi) < pi < nextafter
TWO_PI = RI(2 * PI.lo, 2 * PI.hi)
_PI_F = float(np.pi)

M_SER = 15
_C_SIN = [RI.const(Fraction((-1) ** j, factorial(2 * j + 1))) for j in range(M_SER + 1)]
_C_COS = [RI.const(Fraction((-1) ** j, factorial(2 * j))) for j in range(M_SER + 1)]
_C_COSC = [RI.const(Fraction((-1) ** j, factorial(2 * j + 2))) for j in range(M_SER + 1)]


def _horner(coefs, z):
    acc = coefs[-1] + RI(np.zeros_like(z.lo))
    for c in reversed(coefs[:-1]):
        acc = acc * z + c
    return acc


def _rem(rmax, power, fact):
    # rmax^power / fact, rounded up generously (relative 1e-10 margin) ; valid for rmax >= 0
    return rmax ** power / float(fact) * (1 + 1e-10) + 1e-300


def _reduce(x):
    n = np.round(x / (2 * _PI_F))
    r = RI(x) - TWO_PI * RI(n)
    return r


def sincos_thin(x):
    """x: float array. Returns RI enclosures of sin(x), cos(x)."""
    r = _reduce(np.asarray(x, dtype=np.float64))
    z = r.sqr()
    rm = r.mag()
    assert np.all(rm[np.isfinite(rm)] < 3.3)
    s = _horner(_C_SIN, z) * r
    c = _horner(_C_COS, z)
    es = _rem(rm, 2 * M_SER + 3, factorial(2 * M_SER + 3))
    ec = _rem(rm, 2 * M_SER + 2, factorial(2 * M_SER + 2))
    s = RI(_dn(s.lo - es), _up(s.hi + es))
    c = RI(_dn(c.lo - ec), _up(c.hi + ec))
    return s, c


def sinccosc_thin(x):
    """sinc(x)=sin x/x, cosc(x)=(1-cos x)/x^2 for |x|<=3.3 (alternating series)."""
    r = RI(np.asarray(x, dtype=np.float64))
    z = r.sqr()
    rm = r.mag()
    assert np.all(rm[np.isfinite(rm)] < 3.3)
    s = _horner(_C_SIN, z)
    c = _horner(_C_COSC, z)
    es = _rem(rm, 2 * M_SER + 2, factorial(2 * M_SER + 3))
    ec = _rem(rm, 2 * M_SER + 2, factorial(2 * M_SER + 4))
    return RI(_dn(s.lo - es), _up(s.hi + es)), RI(_dn(c.lo - ec), _up(c.hi + ec))


def _contains_crit(X, phase):
    # does [lo,hi] (widened by 1e-9) contain a point phase + 2 pi n ?
    tol = 1e-9
    n = np.ceil((X.lo - tol - phase) / (2 * _PI_F))
    return (phase + 2 * _PI_F * n) <= X.hi + tol


def sincos(X):
    """Real interval sin, cos (exact range up to rounding)."""
    m = X.lo.shape[0] if np.ndim(X.lo) else None
    pts = np.concatenate([np.atleast_1d(X.lo), np.atleast_1d(X.hi)])
    s, c = sincos_thin(pts)
    k = pts.shape[0] // 2
    sa, sb = s[:k], s[k:]
    ca, cb = c[:k], c[k:]
    lo = np.atleast_1d(X.lo); hi = np.atleast_1d(X.hi)
    XX = RI(lo, hi)
    S = hull(sa, sb); C = hull(ca, cb)
    S.hi = np.where(_contains_crit(XX, _PI_F / 2), 1.0, S.hi)
    S.lo = np.where(_contains_crit(XX, -_PI_F / 2), -1.0, S.lo)
    C.hi = np.where(_contains_crit(XX, 0.0), 1.0, C.hi)
    C.lo = np.where(_contains_crit(XX, _PI_F), -1.0, C.lo)
    S.lo = np.maximum(S.lo, -1.0); S.hi = np.minimum(S.hi, 1.0)
    C.lo = np.maximum(C.lo, -1.0); C.hi = np.minimum(C.hi, 1.0)
    # propagate nan
    bad = ~(np.isfinite(lo) & np.isfinite(hi))
    S.lo = np.where(bad, np.nan, S.lo); C.lo = np.where(bad, np.nan, C.lo)
    if m is None:
        S = RI(S.lo[0], S.hi[0]); C = RI(C.lo[0], C.hi[0])
    return S, C


def sinccosc(X):
    """Exact-range sinc, cosc on intervals with max|x| <= 3.1 (both even, decreasing in |x| there)."""
    lo = np.atleast_1d(X.lo); hi = np.atleast_1d(X.hi)
    k = lo.shape[0]
    am = np.maximum(np.abs(lo), np.abs(hi))
    an = np.where((lo <= 0) & (hi >= 0), 0.0, np.minimum(np.abs(lo), np.abs(hi)))
    bad = ~(am <= 3.1)
    am = np.where(bad, 0.0, am); an = np.where(bad, 0.0, an)
    s, c = sinccosc_thin(np.concatenate([am, an]))
    S = RI(np.where(bad, np.nan, s.lo[:k]), s.hi[k:])
    C = RI(np.where(bad, np.nan, c.lo[:k]), c.hi[k:])
    if np.ndim(X.lo) == 0:
        S = RI(S.lo[0], S.hi[0]); C = RI(C.lo[0], C.hi[0])
    return S, C


# ---------------- truncated Taylor series in one variable h ----------------
class TS:
    """c[0..n], entries may be None (exact zero)."""
    __slots__ = ('c', 'n')

    def __init__(self, c, n):
        self.c = list(c) + [None] * (n + 1 - len(c)); self.n = n

    @staticmethod
    def wrap(o, n):
        return o if isinstance(o, TS) else TS([o], n)

    def __add__(s, o):
        o = TS.wrap(o, s.n)
        return TS([a if b is None else (b if a is None else a + b) for a, b in zip(s.c, o.c)], s.n)
    __radd__ = __add__

    def __neg__(s):
        return TS([None if a is None else -a for a in s.c], s.n)

    def __sub__(s, o):
        return s + (-TS.wrap(o, s.n))

    def __rsub__(s, o):
        return TS.wrap(o, s.n) + (-s)

    def __mul__(s, o):
        if not isinstance(o, TS):
            return TS([None if a is None else a * o for a in s.c], s.n)
        out = []
        for k in range(s.n + 1):
            acc = None
            for i in range(k + 1):
                a = s.c[i]; b = o.c[k - i]
                if a is None or b is None:
                    continue
                acc = a * b if acc is None else acc + a * b
            out.append(acc)
        return TS(out, s.n)
    __rmul__ = __mul__

    def sqr(s):
        return s * s

    def recip(s, kit):
        b0i = kit.inv(s.c[0])
        q = [b0i]
        for k in range(1, s.n + 1):
            acc = None
            for j in range(1, k + 1):
                if s.c[j] is None or q[k - j] is None:
                    continue
                t = s.c[j] * q[k - j]
                acc = t if acc is None else acc + t
            q.append(None if acc is None else -(acc * b0i))
        return TS(q, s.n)

    def div(s, o, kit):
        if not isinstance(o, TS):
            return s * kit.inv(o)
        return s * o.recip(kit)

    def sqrt(s, kit):
        r0 = kit.sqrt(s.c[0])
        inv2 = kit.inv(r0 * 2)
        r = [r0]
        for k in range(1, s.n + 1):
            acc = s.c[k]
            for j in range(1, k):
                if r[j] is None or r[k - j] is None:
                    continue
                t = r[j] * r[k - j]
                acc = -t if acc is None else acc - t
            r.append(None if acc is None else acc * inv2)
        return TS(r, s.n)

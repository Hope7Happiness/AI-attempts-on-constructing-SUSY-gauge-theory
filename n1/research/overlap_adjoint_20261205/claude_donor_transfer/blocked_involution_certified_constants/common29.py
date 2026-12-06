"""W29 (Issue #305, adjoint_overlap, C15). Shared rigorous-numerics helpers.

Rigor model (stated once, used everywhere):
 (R1) IEEE-754 binary64, round-to-nearest: fl(x op y) = (x op y)(1+d), |d| <= u = 2^-53 for op in {+,-,*,/,sqrt}
      (plus an absolute 2^-1074 for underflow); numpy elementwise ops on float64 arrays are such ops.
 (R2) np.nextafter(fl(.), -/+inf) encloses the exact result of one such op (outward rounding, inf-sup intervals).
 (R3) BLAS dgemm (np.dot / np.tensordot on float64): every entry is a sum of n products evaluated by some sequence of
      rounded + and * (or fused multiply-add); then |fl(x.y) - x.y| <= gamma_n |x|.|y| + n 2^-1074,
      gamma_n = n u/(1 - n u) (Higham, Accuracy and Stability of Numerical Algorithms, 2nd ed., SIAM 2002, Ch. 3).
 (R4) Transcendental values enter only through mpmath (50 digits) rounded outward / to nearest with a stated bound;
      no libm cos/sin/exp result enters a certified bound.
"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "2")
import sys, json, time, hashlib, itertools
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp

mp.mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
W24DIR = os.path.normpath(os.path.join(HERE, '..', 'blocked_involution_vs_art'))
sys.path.insert(0, W24DIR)
import w24_common as W24C          # gammas, chir (route conventions), not modified

U = 2.0 ** -53
TINY = 2.0 ** -1074
INF = np.inf
dn = lambda x: np.nextafter(x, -INF)
up = lambda x: np.nextafter(x, INF)


def fup(x):
    """smallest double >= x (x: Fraction, int, mpf or float)."""
    if isinstance(x, float):
        return x
    if isinstance(x, (int, Fr)):
        f = float(x)
        return f if Fr(f) >= Fr(x) else float(np.nextafter(f, INF))
    x = x + abs(x) * mp.mpf(10) ** -40          # (R4): mpf results carry relative error << 1e-40 at 50 digits
    f = float(x)
    return f if mp.mpf(f) >= x else float(np.nextafter(f, INF))


def fdn(x):
    if isinstance(x, float):
        return x
    if isinstance(x, (int, Fr)):
        f = float(x)
        return f if Fr(f) <= Fr(x) else float(np.nextafter(f, -INF))
    x = x - abs(x) * mp.mpf(10) ** -40
    f = float(x)
    return f if mp.mpf(f) <= x else float(np.nextafter(f, -INF))


def mpf_of(q):
    """mpf of a Fraction (50 digits; outward handling by fup/fdn)."""
    return mp.mpf(q.numerator) / q.denominator


def gam(n):
    """gamma_n = n u / (1 - n u), as an exact Fraction."""
    return Fr(n) * Fr(U) / (1 - Fr(n) * Fr(U))


def F(x):
    """exact Fraction of a double."""
    return Fr(float(x))


def sum_up(a):
    """upper bound for the exact sum of the (exactly given) nonnegative doubles in array a."""
    a = np.asarray(a, dtype=np.float64).ravel()
    n = a.size
    if n == 0:
        return 0.0
    s = float(np.sum(a))
    return fup(F(s) * (1 + gam(n)) + n * Fr(TINY))


# ---------------------------------------------------------------- intervals (inf-sup, outward)
class IA:
    __slots__ = ('lo', 'hi')

    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, dtype=np.float64)
        s.hi = s.lo if hi is None else np.asarray(hi, dtype=np.float64)

    @staticmethod
    def c(x):
        if isinstance(x, IA):
            return x
        if isinstance(x, (int, Fr)):
            return IA(fdn(Fr(x)), fup(Fr(x)))
        if isinstance(x, float):
            return IA(x, x)
        return IA(x, x)

    def __add__(a, b):
        b = IA.c(b); return IA(dn(a.lo + b.lo), up(a.hi + b.hi))
    __radd__ = __add__

    def __sub__(a, b):
        b = IA.c(b); return IA(dn(a.lo - b.hi), up(a.hi - b.lo))

    def __rsub__(a, b):
        return IA.c(b) - a

    def __neg__(a):
        return IA(-a.hi, -a.lo)

    def __mul__(a, b):
        b = IA.c(b)
        p1 = a.lo * b.lo; p2 = a.lo * b.hi; p3 = a.hi * b.lo; p4 = a.hi * b.hi
        lo = np.minimum(np.minimum(p1, p2), np.minimum(p3, p4))
        hi = np.maximum(np.maximum(p1, p2), np.maximum(p3, p4))
        return IA(dn(lo), up(hi))
    __rmul__ = __mul__

    def sqr(a):
        l2 = a.lo * a.lo; h2 = a.hi * a.hi
        lo = np.where(a.lo >= 0, l2, np.where(a.hi <= 0, h2, 0.0))
        return IA(np.maximum(dn(lo), 0.0), up(np.maximum(l2, h2)))

    def inv(a):
        if np.any((a.lo <= 0) & (a.hi >= 0)):
            raise ZeroDivisionError("interval contains 0")
        return IA(dn(1.0 / a.hi), up(1.0 / a.lo))

    def __truediv__(a, b):
        return a * IA.c(b).inv()

    def __rtruediv__(a, b):
        return IA.c(b) * a.inv()

    def sqrt(a):
        if np.any(a.lo < 0):
            raise ValueError("sqrt of negative interval")
        return IA(np.maximum(dn(np.sqrt(a.lo)), 0.0), up(np.sqrt(a.hi)))

    def mag(a):
        return np.maximum(np.abs(a.lo), np.abs(a.hi))

    def mig(a):
        return np.where((a.lo <= 0) & (a.hi >= 0), 0.0, np.minimum(np.abs(a.lo), np.abs(a.hi)))

    def mid(a):
        return 0.5 * a.lo + 0.5 * a.hi

    def rad_up(a):
        """upper bound of max |x - mid| over the interval, mid as returned by mid()."""
        m = a.mid()
        return np.maximum(up(a.hi - m), up(m - a.lo))


def hull(*xs):
    return IA(np.minimum.reduce([x.lo for x in xs]), np.maximum.reduce([x.hi for x in xs]))


class CI:
    """complex interval (rectangular)."""
    __slots__ = ('re', 'im')

    def __init__(s, re, im=None):
        s.re = IA.c(re); s.im = IA.c(0.0 * s.re.lo) if im is None else IA.c(im)

    def __add__(a, b):
        b = b if isinstance(b, CI) else CI(b); return CI(a.re + b.re, a.im + b.im)
    __radd__ = __add__

    def __sub__(a, b):
        b = b if isinstance(b, CI) else CI(b); return CI(a.re - b.re, a.im - b.im)

    def __rsub__(a, b):
        return (b if isinstance(b, CI) else CI(b)) - a

    def __neg__(a):
        return CI(-a.re, -a.im)

    def __mul__(a, b):
        if not isinstance(b, CI):
            b = IA.c(b); return CI(a.re * b, a.im * b)
        return CI(a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re)
    __rmul__ = __mul__

    def sqr(a):
        return CI(a.re.sqr() - a.im.sqr(), 2.0 * (a.re * a.im))

    def abs2(a):
        return a.re.sqr() + a.im.sqr()

    def absup(a):
        return up(np.sqrt(up(up(a.re.mag() ** 2) + up(a.im.mag() ** 2))))


# ---------------------------------------------------------------- exact trig tables (mpmath)
def _round_out(v):
    f = float(v)
    lo = f if mp.mpf(f) <= v else float(np.nextafter(f, -INF))
    hi = f if mp.mpf(f) >= v else float(np.nextafter(f, INF))
    return lo, hi


def trig_table(N, shift=Fr(0)):
    """outward enclosures of cos, sin at p_n = 2 pi (n + shift)/N, n = 0..N-1."""
    cl, ch, sl, sh = (np.empty(N) for _ in range(4))
    for n in range(N):
        x = 2 * mp.pi * (n + mp.mpf(shift.numerator) / shift.denominator) / N
        cl[n], ch[n] = _round_out(mp.cos(x))
        sl[n], sh[n] = _round_out(mp.sin(x))
    return IA(cl, ch), IA(sl, sh)


def thin(v):
    lo, hi = _round_out(mp.mpf(v)); return IA(lo, hi)


# ---------------------------------------------------------------- half-grid cosine / sine transforms
def half_mats(N, zmax):
    """C[z,n] = w_n cos(2 pi n z/N)/N, S[z,n] = w'_n sin(2 pi n z/N)/N, z = 0..zmax, n = 0..N/2 (N even);
    entries rounded to nearest (|err| <= u |entry| + tiny); returns (C, S, L1C, L1S) with L1 = max_z sum_n |exact entry|
    (upper bound)."""
    assert N % 2 == 0
    H = N // 2
    C = np.empty((zmax + 1, H + 1)); S = np.empty((zmax + 1, H + 1))
    L1C = mp.mpf(0); L1S = mp.mpf(0)
    for z in range(zmax + 1):
        rc = mp.mpf(0); rs = mp.mpf(0)
        for n in range(H + 1):
            w = 1 if n in (0, H) else 2
            ws = 0 if n in (0, H) else 2
            x = 2 * mp.pi * n * z / N
            vc = w * mp.cos(x) / N; vs = ws * mp.sin(x) / N
            C[z, n] = float(vc); S[z, n] = float(vs)
            rc += abs(vc); rs += abs(vs)
        L1C = max(L1C, rc); L1S = max(L1S, rs)
    return C, S, fup(L1C), fup(L1S)


def transform4(X, mats, err0):
    """Y = (M_0 x M_1 x M_2 x M_3) X along axes 0..3 (np.tensordot = dgemm), M_k = (Mhat, L1).
    X: float64 array (exact doubles), err0: uniform bound |X - X_true|.  Returns (Y, err) with |Y - Y_true| <= err
    uniformly, Y_true = exact transform of X_true by exact matrices."""
    e = Fr(err0)
    for ax in range(4):
        Mh, L1 = mats[ax]
        n = Mh.shape[1]
        mx = F(np.abs(X).max())
        X = np.moveaxis(np.tensordot(Mh, X, axes=([1], [ax])), 0, ax)
        X = np.ascontiguousarray(X)
        L1 = Fr(L1)
        # |fl(Mh X) - Mh X| <= gam_n |Mh||X| <= gam_n (1+u) L1 mx ; |(Mh - M) X| <= (u L1 mx + n tiny) ; |M (X - Xt)| <= L1 e
        e = L1 * e + (gam(n) * (1 + Fr(U)) + Fr(U)) * L1 * mx + 2 * n * Fr(TINY) * max(1, mx)
    return X, fup(e)


# ---------------------------------------------------------------- 1D exponential sums (exact, mpmath)
def expsum_box(eta, R, k):
    """sum_{|t|<=R} |t|^k e^{-eta |t|}  (mpf)."""
    return mp.fsum(abs(t) ** k * mp.e ** (-eta * abs(t)) for t in range(-R, R + 1))


def expsum_all(eta, k):
    """sum_{t in Z} |t|^k e^{-eta|t|} closed forms, k = 0,1,2."""
    q = mp.e ** (-eta)
    if k == 0:
        return (1 + q) / (1 - q)
    if k == 1:
        return 2 * q / (1 - q) ** 2
    if k == 2:
        return 2 * q * (1 + q) / (1 - q) ** 3
    raise ValueError


def alias_1d(eta, N, t):
    """a(t) = sum_{m in Z} e^{-eta|t + N m|}, 0 <= |t| <= N (mpf)."""
    t = abs(t)
    q = mp.e ** (-eta * N)
    return (mp.e ** (-eta * t) + mp.e ** (-eta * (N - t))) / (1 - q)


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def dump(obj, name):
    with open(os.path.join(HERE, name), 'w') as f:
        # Fractions / mpf in outputs are upper bounds: rounded up (fup); lower bounds are converted with fdn before dump
        json.dump(obj, f, indent=1, default=lambda o: fup(o) if isinstance(o, (mp.mpf, Fr)) else (float(o) if isinstance(o, np.floating) else str(o)))

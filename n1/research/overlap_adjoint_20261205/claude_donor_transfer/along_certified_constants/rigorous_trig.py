"""Outward sine/cosine enclosures without a libm accuracy assumption.

Only binary64 basic arithmetic, square root, and nextafter are assumed to
follow IEEE 754. Pi is bracketed by rational Machin series. The endpoint
evaluations use Taylor polynomials at x/8, followed by three doublings.
"""
from fractions import Fraction
from math import factorial
import numpy as np


def install(R, dn, up):
    def rational(q):
        f = float(q)
        fq = Fraction.from_float(f)
        return R(dn(f) if fq > q else f, up(f) if fq < q else f)

    def atan_bracket(q, terms):
        total = sum(((-1)**j * q**(2*j+1) / (2*j+1)
                     for j in range(terms)), Fraction())
        nxt = (-1)**terms * q**(2*terms+1) / (2*terms+1)
        return min(total, total+nxt), max(total, total+nxt)

    a, b = atan_bracket(Fraction(1, 5), 24)
    c, d = atan_bracket(Fraction(1, 239), 6)
    pi_lo, pi_hi = 16*a-4*d, 16*b-4*c
    pi = R(rational(pi_lo).l, rational(pi_hi).u)
    sine_exact = [Fraction((-1)**j, factorial(2*j+1)) for j in range(12)]
    cosine_exact = [Fraction((-1)**j, factorial(2*j)) for j in range(12)]
    sine_coeff = [float(q) for q in sine_exact]
    cosine_coeff = [float(q) for q in cosine_exact]
    unit = Fraction(1, 2**53)
    # At |y| <= 1 every Horner term contains at most 40 rounded factors
    # (coefficient conversion, y*y, eleven multiply-add steps, and the
    # final sine multiplication). The sums of absolute coefficients are
    # < 3. The separate 100*2^-1074 term covers gradual underflow. The
    # Taylor remainder is bounded by 1/24! for both polynomials.
    endpoint_error = 2.**-45
    gamma40 = 40*unit/(1-40*unit)
    assert 3*gamma40 + Fraction(100, 2**1074) + Fraction(1, factorial(24)) < Fraction(1, 2**45)
    for exact, rounded in [(sine_exact, sine_coeff), (cosine_exact, cosine_coeff)]:
        assert sum(map(abs, exact)) < 3
        assert all(abs(Fraction.from_float(f)-q) <= unit*abs(q) for q, f in zip(exact, rounded))

    def intersect(a, b):
        return R(np.maximum(a.l, b.l), np.minimum(a.u, b.u))

    def endpoint(x):
        y = x * 0.125
        z = y*y
        s, c = sine_coeff[-1], cosine_coeff[-1]
        for j in range(10, -1, -1):
            s = sine_coeff[j] + z*s
            c = cosine_coeff[j] + z*c
        s = y*s
        s = R(dn(s-endpoint_error), up(s+endpoint_error))
        c = R(dn(c-endpoint_error), up(c+endpoint_error))
        for _ in range(3):
            s, c = 2.*s*c, intersect(2.*c.sqr()-1., 1.-2.*s.sqr())
        return intersect(s, R(-1., 1.)), intersect(c, R(-1., 1.))

    def enclose_both(a):
        safe = np.isfinite(a.l) & np.isfinite(a.u) & (a.l <= a.u) & (a.l >= -8.) & (a.u <= 8.)
        sl, cl = endpoint(np.where(safe, a.l, 0.))
        su, cu = endpoint(np.where(safe, a.u, 0.))
        outputs = []
        for cosine, l, u in [(False, sl, su), (True, cl, cu)]:
            lo, hi = np.minimum(l.l, u.l), np.maximum(l.u, u.u)
            # All stationary points in [-8,8]. An overlap with the rational
            # pi interval suffices to include the relevant exact extremum.
            critical = [(Fraction(k), 1 if k % 2 == 0 else -1) for k in range(-2, 3)] if cosine else [(Fraction(2*k+1, 2), 1 if k % 2 == 0 else -1) for k in range(-3, 3)]
            for multiplier, value in critical:
                p = pi*rational(multiplier)
                hits = (a.l <= p.u) & (a.u >= p.l)
                if value == 1:
                    hi = np.where(hits, 1., hi)
                else:
                    lo = np.where(hits, -1., lo)
            outputs.append(R(np.where(safe, lo, -1.), np.where(safe, hi, 1.)))
        return outputs

    def rsin(a):
        return enclose_both(a)[0]

    def rcos(a):
        return enclose_both(a)[1]

    return rsin, rcos, pi, rational, enclose_both

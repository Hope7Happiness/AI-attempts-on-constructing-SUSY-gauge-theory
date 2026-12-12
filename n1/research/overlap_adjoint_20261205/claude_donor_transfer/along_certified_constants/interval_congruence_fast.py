"""Interval times fixed-matrix products with explicit IEEE rounding bounds.

The exact endpoint dot-product error is bounded by
gamma_(2*n+1)/(1-gamma_n) times the computed absolute dot product.
For 1 <= n <= 4096 this is below 16*n*2**-53.  A separate 1e-300
absolute allowance covers gradual underflow.  Nonfinite operations
return the whole real line.  No transcendental or eigenvalue accuracy
assumption is used.
"""
import numpy as np


def install(R, CM, dn, up):
    def finish(lo, hi, magnitude, n):
        if not 1 <= n <= 4096:
            raise ValueError("uncertified matrix contraction length")
        error = up(up((16*n*2.**-53)*magnitude) + 1e-300)
        lower, upper = dn(lo-error), up(hi+error)
        good = np.isfinite(lower) & np.isfinite(upper) & (lower <= upper)
        return R(np.where(good, lower, -np.inf),
                 np.where(good, upper, np.inf))

    def right(a, b):
        bp, bn = np.maximum(b, 0.), np.minimum(b, 0.)
        lo = a.l @ bp + a.u @ bn
        hi = a.u @ bp + a.l @ bn
        magnitude = np.maximum(np.abs(a.l), np.abs(a.u)) @ np.abs(b)
        return finish(lo, hi, magnitude, a.l.shape[-1])

    def left(b, a):
        bp, bn = np.maximum(b, 0.), np.minimum(b, 0.)
        lo = bp @ a.l + bn @ a.u
        hi = bp @ a.u + bn @ a.l
        magnitude = np.abs(b) @ np.maximum(np.abs(a.l), np.abs(a.u))
        return finish(lo, hi, magnitude, a.l.shape[-2])

    def cmul_right(k, v):
        return CM(right(k.re, v.real)-right(k.im, v.imag),
                  right(k.re, v.imag)+right(k.im, v.real))

    def cmul_left(vh, k):
        return CM(left(vh.real, k.re)-left(vh.imag, k.im),
                  left(vh.real, k.im)+left(vh.imag, k.re))

    return cmul_right, cmul_left

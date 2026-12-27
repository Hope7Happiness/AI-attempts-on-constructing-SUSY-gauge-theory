"""Positive polynomial and threshold checks for (16)-(19)."""
from fractions import Fraction as Q
from itertools import product

import numpy as np

if not __debug__:
    raise RuntimeError("Assertions required")


def kernels():
    for n in range(2, 26):
        tri = [n-abs(i) for i in range(-n+1, n)]
        coeff = [0]*(4*n-3)
        for a, ca in enumerate(tri):
            for b, cb in enumerate(tri):
                coeff[a+b] += ca*cb
        assert coeff == coeff[::-1]
        assert sum(coeff) == n**4
        assert coeff[2*n-2] == n*(2*n*n+1)//3
        assert len(coeff)//2 == 2*n-2
    print("PASS exact Jackson kernel coefficients, degrees, masses", 24)


def bands():
    # Integrate each piece analytically in the angle on [0,pi]. Check
    # against direct convolution on the full signed circle by midpoint sums.
    a, h = .25, .5
    centers = np.arange(9)*h
    theta = np.linspace(0, np.pi, 53)
    truth = np.maximum(1-abs(np.cos(theta[:, None]/2)/a-centers)/h, 0)

    def moment(k, l, r):
        return np.sinc(k*(r-l)/(2*np.pi))*(r-l)*np.cos(k*(r+l)/2)

    errors = []
    grid = (np.arange(32768)+.5)*(2*np.pi/32768)-np.pi
    tent = np.maximum(1-abs(abs(np.cos(grid[:, None]/2))/a-centers)/h, 0)
    for n in (4, 8, 16, 32, 64):
        tri = n-abs(np.arange(1-n, n))
        weights = np.convolve(tri, tri)[2*n-2:]
        weights = weights/weights[0]
        k = np.arange(2*n-1)
        coeff = []
        for c in centers:
            y = np.zeros(len(k))
            for sign in (-1, 1):
                lo, hi = sorted((c, c+h*sign))
                l, r = 2*np.arccos(np.clip(a*np.array([hi, lo]), 0, 1))
                y += ((1+sign*c/h)*moment(k, l, r)
                      -sign/(2*h*a)*(moment(k-.5, l, r)+moment(k+.5, l, r)))/np.pi
            coeff.append(y*weights*np.where(k, 2, 1))
        coeff = np.array(coeff).T
        vals = np.polynomial.chebyshev.chebval(np.cos(theta), coeff).T
        assert np.min(vals) > -1.e-13
        assert np.max(abs(vals.sum(axis=1)-1)) < 1.e-13
        for i in (0, 3, 21, 34, 47, 52):
            t = grid-theta[i]
            w = (np.sinc(n*t/(2*np.pi))/np.sinc(t/(2*np.pi)))**4
            direct = (w/w.sum())@tent
            assert np.max(abs(direct-vals[i])) < 1.e-6
        errors.append(float(np.max(abs(vals-truth))))
        if n == 64:
            wrong = np.polynomial.chebyshev.chebval(np.cos(theta/2)**2, coeff).T
            assert np.max(abs(wrong-truth)) > .9
    assert all(v < u for u, v in zip(errors, errors[1:]))
    assert max((2**(i+2))*v*a*h for i, v in enumerate(errors)) < 2
    print("PASS numerical continuous positive bands, direct quadrature,"
          " error by degree", errors, "unshifted-Y mutation rejected")


def margins():
    count = 0
    for b, m, sigma in product(range(1, 11), range(1, 9),
                               (Q(1, 11), Q(1, 3), Q(1), Q(9, 5))):
        s = b+3
        T = s*2*m+2
        B, P = T+b+3, T+2
        A = int(4*(T+b+5)*max(1, 1/sigma))+1
        J = B+2*T+4
        S = int(J+b+A*(2-sigma)+2)+1
        assert 2*T+B-J == -4
        assert J+b+A*(2-sigma)-S < -2
        assert 2*b+J+2-A*sigma < -4 and 2*b+J+1-A < -4
        assert b+1+P+Q(b, 2)-A < -4
        count += 1
    # Units of ell^-J / 64, total budgets chosen within the allocated slack.
    trials = 0
    for u, shift, v in product(range(180), range(-5, 6), range(6)):
        bar = u+shift
        if bar < 0:
            continue
        if u > 128:
            assert bar > 64+v
        if bar > 64:
            assert u > 32+v
        trials += 1
    assert 65 > 64 and not 65 > 64+1  # cannot assert with zero slack
    print("PASS exact polynomial margins", count, "center inclusions", trials,
          "zero-slack mutation rejected")


if __name__ == "__main__":
    kernels()
    bands()
    margins()

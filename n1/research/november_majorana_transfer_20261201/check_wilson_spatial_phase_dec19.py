"""Finite identities and costs for wilson_spatial_phase_dec19.md."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb

checks = 0


def verify(claim):
    global checks
    if not claim:
        raise AssertionError(checks)
    checks += 1


def chebyshev():
    for i in range(-8, 9):
        x = Q(i, 8)
        values = [Q(1), x]
        for degree in range(2, 333):
            values.append(2*x*values[-1]-values[-2])
            verify(abs(values[-1]) <= 1)
            if degree % 2 == 0:
                verify(values[-1] == 2*values[degree//2]**2-1)
            else:
                verify(values[-1] ==
                       2*values[degree//2]*values[degree//2+1]-x)

    @lru_cache(None)
    def split(degree, cutoff):
        if degree <= cutoff:
            return 1, degree, 1
        a, b = degree//2, degree-degree//2
        left, right = split(a, cutoff), split(b, cutoff)
        return (left[0]+right[0], max(left[1], right[1]),
                2*left[2]*right[2]+1)

    for degree, limit in product(range(610), (1, 2, 4, 8, 16, 32)):
        count, largest, coeff = split(degree, limit)
        verify(count <= 2*(1+Q(degree, limit)))
        verify(largest <= limit)
        verify(coeff <= 3**(count-1))


def grid():
    for d in (32, 64, 128, 512):
        for t in (1, 2, 4, 8, 16, 32):
            for start in range(d):
                hits = sum(min((start-i) % d, (i-start) % d) <= t+1
                           for i in range(0, d, 16))
                verify(Q(hits*16, d) <= Q(2*(t+1)+16, d))
    for start, length in product(range(64), (1, 2)):
        verify(any(0 < ((start-offset) % 16) < 16-length
                   for offset in (0, 8)))
    # Composition count for positive indices with bounded total.
    for degree in range(1, 80):
        for count in range(1, degree+1):
            verify(comb(degree, count) ==
                   sum(comb(k-1, count-1) for k in range(count, degree+1)))


def scales():
    short, large = Q(1, 4000), Q(1, 2000)
    verify(2*short == large)
    verify(2+4*large-Q(221, 220) < 1)
    verify(max(1-short, 1+short-large) < 1)
    for eps, rho, alpha in product((Q(1, 100), Q(1, 8), Q(1)),
                                   (3, 39, 507), (Q(1, 2), Q(2))):
        b0 = eps/(8*rho*(alpha+eps))
        for j in range(1, 100):
            b = b0*j/100
            g2 = b/(alpha+eps)
            margin = b-(alpha+eps/2)*g2-2*rho*b**2
            verify(margin >= eps*b/(4*(alpha+eps)))


if __name__ == "__main__":
    chebyshev()
    grid()
    scales()
    print(f"Wilson spatial phase: {checks} exact checks passed.")

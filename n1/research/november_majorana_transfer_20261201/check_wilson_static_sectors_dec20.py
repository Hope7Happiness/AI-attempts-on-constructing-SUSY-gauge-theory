"""Exact finite checks of wilson_static_sectors_dec20.md. Standard library."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial, prod

checks = Counter()


def check(tag, condition):
    if not condition:
        raise AssertionError(tag)
    checks[tag] += 1


def fusion(j, p):
    return range(abs(j-p), j+p+1, 2)


def cas(j):
    return F(j*(j+2), 4)


def split():
    # Uniform sum of all words with r up-slots, in the symmetric tensor.
    # The raising matrix is tested between consecutive unnormalized sums.
    for p in (1, 2):
        for k in range(p, 60):
            for r in range(k+1):
                w = [(s, comb(p, s)*comb(k-p, r-s))
                     for s in range(p+1) if 0 <= r-s <= k-p]
                check("isometry", sum(n for _, n in w) == comb(k, r))
                check("diagonal", k*sum((2*s-p)*n for s, n in w)
                      == p*(2*r-k)*comb(k, r))
                check("raising", k*sum((p-s)*n for s, n in w)
                      == p*(k-r)*comb(k, r))
                check("lowering", k*sum(s*n for s, n in w)
                      == p*r*comb(k, r))
    for p in (1, 2):
        for k in range(p, 180):
            for f in (0, 2, 4):
                for out in fusion(k, f):
                    dot = (cas(out)-cas(k)-cas(f))/2
                    check("Fock coupling", dot >= -2*(F(k, 2)+1))
                    lhs = 6*cas(p)-2*F(p, k)*(cas(k)+dot)
                    rhs = F(p, 2)*(3*p+8-k+F(8, k))
                    check("Gauss", lhs <= rhs)
                    if k >= 9+3*p:
                        check("threshold", rhs <= -F(k, 72))
                        check("direct gain", 1-lhs/3 >= 1+F(k, 216))


@lru_cache(None)
def bessel(n, beta):
    # Positive series. At the stopping degree the later consecutive
    # term ratios are bounded by the first unused ratio.
    x = beta/2
    a = x**n / factorial(n)
    value = a
    for j in range(1, 101):
        a *= x*x/(j*(n+j))
        value += a
    ratio = x*x/(101*(n+101))
    if not 0 < ratio < 1:
        raise AssertionError("invalid geometric majorant")
    return value, value+a*ratio/(1-ratio)


def incoming():
    for p in (1, 2):
        for a in range(35):
            check("decomposition", sum(j+1 for j in fusion(a, p))
                  == (a+1)*(p+1))
            for j in fusion(a, p):
                H = cas(j)-cas(a)
                n = a+1
                expected = {1: F(2*n+1, 4), -1: F(1-2*n, 4),
                            2: n+1, -2: 1-n, 0: 0}
                check("electric shift", H == expected[j-a])
                for beta in (F(1, 100), F(1, 4), F(1), F(4), F(13), F(51)):
                    lo, hi = bessel(n, beta)
                    lower = F(1) if j == a else bessel(j+1, beta)[0]/hi
                    check("Bessel comparison", lower >= 1-2*H/beta)
                    check("Bessel order", bessel(n+1, beta)[1] < lo)
                    z = n+F(1, 2)
                    r = 1-z/beta
                    check("ODE inequality", 1-r*r-2*z*r/beta
                          == z*z/(beta*beta) > z/(beta*beta))


@lru_cache(None)
def potential(k, p):
    # Exponential of p times the one-site potential at beta=4.
    return prod((1+F(j, 864) for j in range(9+3*p, k+1)), start=F(1))


def mapping():
    for p in (1, 2):
        L = 9+3*p
        for k in range(L, 48):
            counts = Counter()
            for b in range(53):
                for c in fusion(b, p):
                    counts[k-p, c] += 1
                    check("inverse fusion", b in fusion(c, p))
                    check("total", k-p+c <= k+b)
                    if p == 2:
                        check("center parity", c%2 == b%2 and (k-p)%2 == k%2)
                    check("dimension", (k+1)*(b+1) <=
                          (p+1)**2*(k-p+1)*(c+1))
                    q = 1+F(k, 864)
                    check("site drop", potential(k, p)
                          <= q**p*potential(k-p, p))
                    if b <= k:
                        check("list drop", potential(k, p)*potential(b, p)
                              <= q**(2*p)*potential(k-p, p)*potential(c, p))
            check("preimages", max(counts.values()) == p+1)
        # Six directed neighbors of one selected site. Count all admissible
        # inverses at a fixed output, including the choices of edge.
        for b in range(18):
            for k in range(L-p, 30):
                for D in (k+6*b, k+6*b+p, k+6*b+2*p, 500):
                    factor = F()
                    for _ in range(6):
                        for c in fusion(b, p):
                            if k+p+5*b+c <= D:
                                factor += F((k+p+1)*(c+1), 6*(k+1)*(b+1))
                    check("averaged multiplicity", factor <= (p+1)**3)
        M = 4096
        delta = F((p+1)**3*8**3)/(1+F(L, 864))**(M//2)
        check("weighted absorption", 0 < delta < F(1, 100))
        check("trace fraction", (delta/(1-delta))/(1+delta/(1-delta))
              == delta)


if __name__ == "__main__":
    split()
    incoming()
    mapping()
    print(dict(checks))
    print(sum(checks.values()), "exact static-sector checks")

"""Finite identities behind the damped kinetic comparison, using rationals."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

from sympy import I, Matrix, Rational, diag, eye, trace

counts = Counter()


def check(key, ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1


def traces():
    # Use the same n at the two cuts and in the denominator test.
    a = Matrix([[1, 2+I, -3], [0, 4-I, 2], [3, -1, 2]])
    k = (0, 1, 5)
    q = diag(*k)
    b = a.H*a
    check("noncommuting datum", b*q != q*b)
    for n, den in product((2, 3, 5, 8), (2, 3, 7, 13)):
        t = Rational(den-1, den)
        d = diag(*(t**j for j in k))
        g = a*d
        c = (g.H*g).expand()
        z0, z = trace(b**n).expand(), trace(c**n).expand()
        u = trace((a*a.H)**(n-1)*g*g.H).expand()
        check("first moment", u == trace(b**n*d**2).expand())
        check("return comparison", z0**(n-1)*z >= u**n and z <= z0)
        dc = (q*c+c*q).expand()
        dz = sum(trace(c**j*dc*c**(n-1-j)) for j in range(n)).expand()
        check("derivative", dz == 2*n*trace(c**n*q).expand())
        check("derivative monotone", 0 <= dz*z0 <= 2*n*z*trace(b**n*q).expand())
        for bits in product((0, 1), repeat=3):
            if not any(bits):
                continue
            p = diag(*bits)
            freq = min(j for j, flag in zip(k, bits) if flag)
            num = trace(c**n*p).expand()
            norm = trace((p*c*p)**n).expand()
            original = trace((p*b*p)**n).expand()
            check("projected trace", num**n <= z**(n-1)*norm)
            check("output tail", norm <= t**(2*n*freq)*original)
            check("input normalization", (num*z0)**n <=
                  z**(n-1)*original*t**(2*n*freq)*z0**n)
            check("cut order", trace((g*g.H)**(n-1)*g*p*g.H).expand() == num)
            # All n powers converted to modified units cost one norm ratio.
            check("single norm loss", (num/z)**n <=
                  (z0/z)*t**(2*n*freq)*original/z0)


def exponents():
    hpower, cutoff = F(7, 30), F(2, 9)
    check("return", 1-2*hpower == F(8, 15))
    check("moment 4", 1+2*hpower == F(22, 15))
    check("tilt derivative", 1-4*hpower == F(1, 15))
    check("third power", 3*cutoff-F(1, 2) == F(1, 6))
    check("tail", 4*(hpower-cutoff) == F(2, 45) > F(100, 24000))
    for j in (2, 4):
        check("low derivative", 1-j*hpower+(j-1)*cutoff >= F(2, 3))
    for degree in range(1, 101):
        check("low variation", degree-F(2*24000, 9) < 0)
        check("low shift", degree-24000 < -F(2*24000, 9))
    for k in range(1201):
        check("gap retained", 24000*F(8, 15)-k > 1)
    for j in range(1, 32):
        t = F(j, 32)
        check("weak moment", min(1, t*t+t**4) <= 2*t*t)


def bins():
    for base in (3, 7, 11):
        for a, b in product(range(-30, 31), repeat=2):
            if abs(a-b) > base:
                continue
            x, y = a//base, b//base
            check("three offsets", abs(x-y) <= 1)
            midpoint = (2*x+1)*base
            check("center shift", max(abs(2*a-midpoint), abs(2*b-midpoint)) <= 4*base)
    f = Matrix([[1, 2, 3], [-I, 4, 1]])
    x = diag(5, -3)
    y = diag(-1, 6, 3)
    term = f
    for stage in range(1, 8):
        term = x*term-term*y
        for i, j in product(range(2), range(3)):
            check("rectangular commutator", term[i, j] ==
                  (x[i, i]-y[j, j])**stage*f[i, j])
        check("odd difference", (1-(-1)**stage)*term ==
              (2*term if stage % 2 else Matrix.zeros(2, 3)))


if __name__ == "__main__":
    traces()
    exponents()
    bins()
    print(dict(counts))
    print("PASS", sum(counts.values()))

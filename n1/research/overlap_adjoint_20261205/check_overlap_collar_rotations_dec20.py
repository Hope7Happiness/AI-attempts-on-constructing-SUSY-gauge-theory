"""Exact angular, cap, and derivative checks for the unnormalized SU(2) convolution."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import comb, factorial

counts = Counter()


def check(name, ok):
    assert ok, name
    counts[name] += 1


def angular():
    cos_r = 1-2*F(1, 480**2)
    check("zero", 2*240**2*(1-cos_r) == 1)
    check("positive", (2*240**2)**2*(1-cos_r**2) > 0)
    # cos and sin of twice arctan(1/n).
    def cs(n):
        return F(n*n-1, n*n+1), F(2*n, n*n+1)
    for n in (265, 300, 397, 456):
        c, s = cs(n)
        check("support angle", 2*cos_r**2-1 < c < cos_r)
        for j in range(481, 3000, 5):
            a, b = cs(j)
            check("cap angle", a > cos_r)
            cap = (cos_r-c*a)/(s*b)
            check("axis test", (cap < 1) == (a*c+s*b > cos_r))
            check("lower edge", a*c-s*b < cos_r and cap > -1)
            if cap < 1:
                check("angular integral", b*b*(1-cap) == b*(c*a+s*b-cos_r)/s)
    for n in range(2, 66):
        for i in range(1, n):
            for j in range(1, n+1-i):
                x, y = F(i, n), F(j, n)
                u, v = 1-x-y, x-y
                phi = 1/x+1/y-4
                check("decomposition", phi ==
                      4*u/(1-u) + 4*v*v/((1-u)*((1-u)**2-v*v)))
                check("gaussian bound", phi >= 4*(u+v*v))
    for n in range(4, 54):
        delta = F(1, n*n)
        for i, j in product(range(8), range(-7, 8)):
            u, v = delta*i/7, F(j, 7*n)
            x, y = (1-u+v)/2, (1-u-v)/2
            check("rectangle", x > 0 and y > 0 and x+y <= 1)
            check("lower integral", 1/x+1/y-4 <= 12*delta)
        check("power", (delta**2*delta/n)**2 == delta**7)


def derivatives():
    # Q_k(z) e^(-z) = (-z d/dz)^k e^(-z).
    poly = [1]
    for k in range(16):
        check("degree", len(poly) == k+1 and poly[-1] == 1)
        for n in range(k, k+13):
            exact = sum(F(v*(-1)**(n-i), factorial(n-i))
                        for i, v in enumerate(poly))
            check("Euler", exact == F((-n)**k*(-1)**n, factorial(n)))
        poly = [(poly[i-1] if i else 0) - (i*poly[i] if i < len(poly) else 0)
                for i in range(len(poly)+1)]
        for n in range(-4, 22):
            falling = 1
            for j in range(k):
                falling *= n-j
            check("conversion", falling == (factorial(k)*comb(n, k) if n >= 0
                  else (-1)**k*factorial(k)*comb(k-n-1, k)))
    for n in range(2, 65):
        s, a = F(1, n*n), F(4, n**3)
        for k in range(2, 14):
            check("cubic", a**k/s**(1+k) == a*a/s**3*(a/s)**(k-2))
            check("uniform", a**k/s**(1+k) <= 4**k)
            check("relative", (a/s)**k <= 4**k)
    for a in product(range(8), repeat=4):
        check("incidence", sum(a)**2 <= 4*sum(w*w for w in a))


if __name__ == "__main__":
    angular()
    derivatives()
    print(dict(counts))
    print("PASS", sum(counts.values()), "exact checks")

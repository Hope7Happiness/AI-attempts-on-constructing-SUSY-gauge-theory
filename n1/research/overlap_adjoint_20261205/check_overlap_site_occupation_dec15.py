"""Exact return-count and occupation tests for the thermal half overlap."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial

checks = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    checks[name] += 1


def returns():
    # Separate the directions in two independent ways.
    p = []
    for n in range(16):
        planar = sum(comb(2*n, 2*i)*comb(2*i, i)**2*comb(2*n-2*i, n-i)**2
                     for i in range(n+1))
        axes = 0
        for i in range(n+1):
            for j in range(n-i+1):
                for k in range(n-i-j+1):
                    r = n-i-j-k
                    axes += factorial(2*n)//(
                        factorial(i)*factorial(j)*factorial(k)*factorial(r))**2
        test("returns", planar == axes)
        p.append(F(planar, 8**(2*n)))
        test("positive", 0 < p[-1] <= 1)
        if n:
            test("decrease", p[-1] <= p[-2])
    t = F(1, 32)
    rho = 4/(4+t)
    test("ratio", rho == F(128, 129))
    G = (sum(v*rho**(2*n) for n, v in enumerate(p[:15]))
         +rho**30*p[15]/(1-rho*rho))/(4+t)
    test("resolvent", G < F(157, 500))
    test("gap", (1-F(293, 1000))**2 < F(1, 2))
    c = (F(293, 1000)+t)*F(157, 500)
    test("site", c == F(203629, 2000000) and 9*c < 1)
    return c


def occupation(c):
    for i, j, k in product(range(17), repeat=3):
        a, b, e = c*i/16, c*j/16, c*k/16
        test("trace", a+b+e < F(1, 3))
        test("pair", a*b <= c*(a+b)/2)
        p = [(1-a)*(1-b)*(1-e),
             a*(1-b)*(1-e)+(1-a)*b*(1-e)+(1-a)*(1-b)*e,
             a*b*(1-e)+a*(1-b)*e+(1-a)*b*e, a*b*e]
        test("count", sum(p) == 1 and min(p) >= 0)
        test("mean", sum(i*v for i, v in enumerate(p)) == a+b+e)


if __name__ == "__main__":
    occupation(returns())
    print(dict(checks))
    print(sum(checks.values()), "exact checks passed")

"""Finite rational tests for wilson_moving_endpoint_dec21.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

counts = Counter()


def check(test, ok):
    assert ok, (test, counts)
    counts[test] += 1


def probabilities():
    for i in range(1, 41):
        x = F(i, 128)
        for a, b in product(range(9), repeat=2):
            if a > b:
                continue
            z1, z2 = 1-x*b/8, 1-x*a/8
            check("spin", 0 <= z2/z1-1 <= 2*x)
            for j in range(b, 9):
                zp = 1-x*j/8
                p = (1-zp/z1)/2
                check("odd", 0 <= 2*p <= x/(1-x))
                check("parity", p/(1-p) <= x/(2-3*x) <= x)
    for num in range(1, 11):
        q = F(num, 1000)
        for choices in product((-1, 0, 1), repeat=4):
            ratio = 1
            for choice in choices:
                ratio *= 1+q*choice
            check("four axes", abs(ratio-1) <= 5*q)


def products():
    # Exact centered time differences using independent end data.
    for c1, c2, d1, d2, e1, e2 in product(range(-2, 3), repeat=6):
        delta = c1*e1-c2*e2
        p = d1*e2-d2*e1
        check("determinants", delta == (c1+c2)*(e1-e2)/F(2)
              + (c1-c2)*(e1+e2)/F(2))
        check("determinants", p == (d1-d2)*(e1+e2)/F(2)
              - (d1+d2)*(e1-e2)/F(2))
        check("scale", max(abs(delta), abs(p)) <= 8)
    for j, k in product(range(-3, 4), repeat=2):
        check("clock", abs(F(j-k, 2)) <= max(abs(j), abs(k)))


def powers():
    e = F(1, 10**9)
    for test in (1+e < 1+F(1, 17), F(9, 10) < 1+e, 1 < 1+F(1, 17),
                 F(501, 2000) < 1, 17-2 == 15, 15 > 5, 27 > 17):
        check("powers", test)
    for n, b, beta in product((2, 4, 12, 32), (3, 9, 27, 243), (4, 9, 31)):
        N = n*b
        R = F(b, N)
        check("source", beta**4*R**5*n**4/b == F(beta**4, N))
        check("ordinary", F(1, N**2) <= F(beta**4, N))


if __name__ == "__main__":
    probabilities()
    products()
    powers()
    print(dict(counts))
    print(f"PASS {sum(counts.values())} exact assertions")

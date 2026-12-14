"""Finite exact tests for the two determinant comparison ranges."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

hits = Counter()


def check(label, predicate):
    if not predicate:
        raise AssertionError(label)
    hits[label] += 1


# Exponentiated energies. 1 / b is exp(-r), and 1 / z is exp(-|E|).
for n in range(36, 79, 3):
    for b, z in product((F(17, 16), F(8, 7), F(9, 7)), repeat=2):
        if z > b:
            continue
        major, minor = z**n/(1+z**n), 1/(1+z**n)
        for t in (8, n//3, n//2):
            for w in (z, 1/z):
                ft = w**(-t)/(1+w**(-n))
                sh = (w-1/w)/2
                check("two signs", ft <= z**(-t))
                check("odd endpoint", ft*(major+minor) <= 2*minor*b**(n-t))
                check("derivative", abs(sh)*ft*(major+minor)
                      <= (b-1/b)*minor*b**(n-t))
                check("thermal difference", ft*sh ==
                      (w**(1-t)-w**(-t-1))/(2*(1+w**(-n))))
                check("forward or reverse", abs(ft-(w**(-t) if w > 1 else 0))
                      <= z**(t-n))
for n, t in product(range(36, 160, 3), range(8, 53)):
    if 3*t > n:
        continue
    check("exponential absorption", 2*n-t >= n)
    check("dyadic tail", F(t, 2)+1 <= F(3*t, 4))
for den in range(3, 53):
    g2 = F(1, den)
    c = F(9, 10)
    theta = F(1, 3)
    for j in range(-1, 3):
        m = j*theta*g2
        ratio = (1+m+c*g2)*(1+m) if m < 0 else (1+m+c*g2)/(1+m)
        check("gain", ratio >= 1+g2/8)


def det(x, y):
    return x[1]*y[1]-x[0]*y[0]


def num(x, y):
    return x[0]*y[1]-x[1]*y[0]


def shift(x, eps, a, b):
    return x[0]+eps*a, x[1]+eps*b


for r in range(1, 35):
    q = F(1, 50+r)
    c = (F((r % 7)-3, 12), F(1))
    u = (F((r % 11)-5, 7), F(5, 6))
    v = (F((r % 13)-6, 9), F(3, 4))
    d0, p0 = det(c, v), num(u, v)
    for signs in product((-1, 1), repeat=6):
        x = shift(c, q, *signs[:2])
        y = shift(u, q, *signs[2:4])
        z = shift(v, q, *signs[4:])
        d, p = det(x, z), num(y, z)
        check("determinant", abs(d-d0) <= 4*q+2*q*q)
        check("numerator", abs(p-p0) <= 4*q+2*q*q)
        check("before loss", d > d0/2)
        check("quotient", abs(p/d-p0/d0)*d*d0 <=
              abs(p-p0)*d0+abs(d-d0)*abs(p0))

for r, t in product(range(2, 29), range(1, 43)):
    eps = F(1, r**8)
    g2 = F(1, r*r)
    check("time and mass", 1+t**4*eps == 1+(t*g2)**4*(eps/g2**4))
    check("earlier clock", (r*r)**4*eps == 1 and r**8*eps == 1)
    check("reference shift", (t**3*eps+F(1, t**4))*t**4 == 1+t**7*eps)
print(dict(hits))
print(sum(hits.values()), "exact checks passed")

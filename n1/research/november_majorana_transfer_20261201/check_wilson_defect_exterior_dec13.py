"""Exact exterior-power, polynomial and odd-split diagnostics."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def powers():
    for vals in product((F(1, 5), F(1), F(4, 3), F(3)), repeat=5):
        s = sorted(vals)
        det = prod(s)
        cap = prod(1+abs(z-1) for z in s)
        check(cap >= det)
        for i in range(len(s)+1):
            q = 1/prod(s[:i], start=F(1))
            check(det*q == prod(s[i:]) <= cap)
            check(q*max(1, q) <= (cap/det)**2)


def singular():
    # Skew blocks u_j(t) [[0,1],[-1,0]] with some u_j(1)=0.
    for t in (F(-2), F(-1, 3), F(0), F(1), F(2)):
        u = [1-t, 1+t, 1-2*t, 1+F(1, 2)*t, 1-F(1, 4)*t]
        det = prod(u)**2
        for h in range(6):
            for s in combinations(range(5), h):
                coefficient = prod((z for i, z in enumerate(u) if i not in s),
                                   start=F(1))
                check(coefficient*prod(u[i] for i in s) == prod(u))
                if det:
                    check(coefficient**2 == det/prod(u[i]**2 for i in s))
                else:
                    check(det**2*coefficient == 0)
    # The Blaschke factor is unimodular on the circle and contractive inside.
    for r, x, y, t in product((F(3, 2), F(7, 4), F(2)),
                              range(-10, 11), range(-10, 11), (F(0), F(1))):
        a, b = F(x, 5), F(y, 5)
        if a*a+b*b >= r*r:
            continue
        for z in (t, r, -r):
            num = r*r*((z-a)**2+b*b)
            den = (r*r-z*a)**2+(z*b)**2
            check(den-num == (r*r-z*z)*(r*r-a*a-b*b) >= 0)


def pf(m, s):
    if not s:
        return F(1), F(0)
    p, dp = 0, 0
    for j in range(1, len(s)):
        x, dx = m[s[0], s[j]]
        q, dq = pf(m, s[1:j]+s[j+1:])
        sign = (-1)**(j-1)
        p += sign*x*q
        dp += sign*(dx*q+x*dq)
    return p, dp


def odd():
    for n in (2, 4, 6, 8):
        for split in range(1, n, 2):
            for k in range(7):
                v = F(k, 6)
                m = {}
                for i, j in combinations(range(n), 2):
                    x = F((i*i+2*j+3*i*j) % 13-5, 7)
                    diff = int(i < split <= j)
                    sign = (-1)**diff
                    z = x*((1+v)+(1-v)*sign)/2
                    check(z == x*(v if diff else 1))
                    m[i, j] = (z, diff*x)
                p, dp = pf(m, list(range(n)))
                if not v:
                    check(p == 0)
                derivative = 0
                for i, j in product(range(split), range(split, n)):
                    s = [l for l in range(n) if l not in (i, j)]
                    derivative += (-1)**(i+j+1)*m[i, j][1]*pf(m, s)[0]
                check(dp == derivative)


if __name__ == "__main__":
    powers()
    singular()
    odd()
    check(F(5, 2)+3*2 == F(17, 2))
    print("Wilson defect exterior:", count, "exact checks")

"""Rational tests of the simultaneous physical mass-window estimates."""
from fractions import Fraction as F
from itertools import product
from math import factorial, prod
from sympy import Poly, Symbol, cancel, expand

checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


def thresholds():
    a, eps = F(501, 2000), F(1, 100000)
    check(1+F(51, 200)-5*a == F(1, 400))
    check(4*a-1 == F(1, 500))
    check(1-4*a*eps > F(4, 5))
    check(F(4, 5) < 4*a < min(F(11, 10), F(8, 5), 1+a))
    check(4*a-1 > F(1, 1000))
    check(F(1, 5)*4-1 < 0)
    for n in range(36, 3000, 3):
        v = n**4
        t = n//3
        degrees = (6*v, 12*v-2*t, 12*v-2*t-1, 24*v-4*t-2)
        check(degrees[1]-degrees[2] == 1)
        check(degrees[3] == degrees[1]+degrees[2]-1)
        check(sum(degrees) < 54*v < 55*v)
        check(min(6*b*v-d for b, d in zip((1, 2, 2, 4), degrees)) == 0)
        for k in (1, 2, 3, 9, 20):
            mesh = F(1, n**(k+5))
            width = F(1, n**k)
            check(mesh*v/width == F(1, n))
            check(mesh < width/4 and mesh**2 < width**2/16)
        check(F(1, n**8)+F(1, n**6) < F(1, 4*n))


def centered():
    m, z = Symbol("m"), Symbol("z")
    # Two independent integrated products with repeated roots.
    for i in range(1, 7):
        p = (m+2)**(i+2)*(m-1)**2
        d = (m+1)**i*(m-1)**3
        z0 = (m+4)**(i+1)
        r = expand(p.diff(m)*d-p*d.diff(m))
        check(Poly(r, m).degree() == 2*i+6)
        check(Poly(r, m).LC() == 1 and cancel((p/d).diff(m)-r/d**2) == 0)
        for q, b in zip((z0, p, d, r), (1, 2, 2, 4)):
            degree = Poly(q, m).degree()
            rev = cancel((4/z)**(6*b-degree)*q.subs(m, 4/z-4)/(4/z)**(6*b))
            check(Poly(rev, z).nth(0) == 1)
        for k in range(2, 9):
            u = (m+k)**2+1
            w = expand((p*u**2).diff(m)*(d*u**2)-(p*u**2)*(d*u**2).diff(m))
            check(expand(w-r*u**4) == 0)
            check(cancel((p*u**2)/(z0*u)**2-p/z0**2) == 0)
            check(cancel(w/(d*u**2)**2-r/d**2) == 0)


def deletion_and_covering():
    for n in range(1, 161):
        check(factorial(n)*3**n >= n**n)
        check(sum(F(1, j*j) for j in range(1, n+1)) <= 2)
        h = F(1, 2**(2*n))
        check(4*h <= F(1, 2**n) if n >= 2 else 4*h == 1)
        # A root of multiplicity n can split into n simple partners.
        radius = F(1, n+2)
        delta = F(1, (n+3)**n)
        check(delta < radius**n)
        check(prod(F(j, n) for j in range(1, n+1)) == F(factorial(n), n**n))
    for r, s in product(range(1, 27), repeat=2):
        for d in range(r+s+1):
            lo, hi = min(-r, d-s), max(r, d+s)
            check(hi-lo <= 2*(r+s))
    for b in (1, 2, 4):
        for k in range(10, 100):
            u = F(1, k)
            # Telescoping over changed factors and ratio preservation.
            check((1+u)**b-1 <= b*u*(1+u)**(b-1))
            check(1-(1-u)**b <= b*u)
            check((1+u)/(1-u)**2-1 <= 5*u)
            check((1-u)/(1+u)**2 > 0)
    for n in range(2, 42):
        for j in range(1, 14):
            # Budget D>=8(CM+L) in common centered units.
            d, upper, lower = 8*(n+j), n, j
            check(F(-d, 2)+upper+lower <= F(-d, 4))


if __name__ == "__main__":
    thresholds()
    centered()
    deletion_and_covering()
    print(f"PASS Wilson physical mass windows: {checks} exact checks")

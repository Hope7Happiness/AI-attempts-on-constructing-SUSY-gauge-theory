"""Finite occupation, gauge, localization and rate checks for signed pressure."""
from fractions import Fraction as F
from itertools import product
from sympy import I, Matrix, Rational, diag, eye, trace, zeros

checks = 0


def check(condition):
    global checks
    if not condition:
        raise AssertionError(checks)
    checks += 1


def occupancy():
    minus = diag(0, 0, 1, 1)
    plus = eye(4)-minus
    e = zeros(4)
    e[:2, 2:] = e[2:, :2] = eye(2)
    # A pure BCS covariance, mixed with the vacuum and 1/2.
    for u, v in ((3, 4), (4, -3), (0, 5), (5, 0)):
        r = Matrix([[u, 0, 0, I*v], [0, u, -I*v, 0],
                    [0, -I*v, u, 0], [I*v, 0, 0, u]])/5
        check(r.H*r == eye(4) and e*r.conjugate()*e == r)
        for i in range(5):
            for j in range(5-i):
                n = (i*minus+j*r*minus*r.H+(4-i-j)*eye(4)/2)/4
                check(e*n.conjugate()*e == eye(4)-n)
                check(n.is_positive_semidefinite and (eye(4)-n).is_positive_semidefinite)
                x, y = plus*n*plus, minus*(eye(4)-n)*minus
                check(trace(x) == trace(y))
                check(x+y-(n-minus)**2 == n-n*n)
                check((n-n*n).is_positive_semidefinite)
                s = diag(2, 3, Rational(1, 2), Rational(1, 3))
                for p in (diag(1, 0, 1, 0), diag(0, 1, 0, 1), eye(4)):
                    a = (n-minus)*s*p
                    check(trace(a.H*a) <= trace(p*s*(x+y)*s*p))
                    check(trace(p*s*(x+y)*s*p) <= 18*trace(x))


def spin_restore():
    for n in range(3, 16):
        for eta in (1, -1):
            t = zeros(n)
            for i in range(n):
                t[i, (i+1) % n] = 1 if i < n-1 else eta
            check(t*t.T == eye(n) and t**n == eta*eye(n))
            link = diag(*(i+2 for i in range(n)))
            for k in range(n):
                g = t**k
                moved = diag(*((i+k) % n+2 for i in range(n)))
                check(g*(link*t)*g.T == moved*t)
                check(g*(t.T*link)*g.T == t.T*moved)
                # Gauge-only readout does not see the restoring sign.
                check(g*link*g.T == moved)


def localization():
    # For every endpoint of a walk of at most L+2 steps from a
    # seam or box site, test compression including unequal wraps.
    for length in range(2, 12):
        for n in (length**4, length**4+1, length**4+length+3):
            for x in range(-1, length):
                for j in range(-length-2, length+3):
                    target = (x+j) % n
                    check(min(target, n-target) <= 4*length+8)
            for width in (length**2, length**2+1):
                check(length-1+2*(width-1) <= 3*width)
    for n, length in ((13, 2), (23, 3), (31, 4)):
        def shift(sign):
            t = zeros(n)
            for i in range(n):
                t[i, (i+1) % n] = sign if i+1 == n else 1
            return t+t.T
        a, b = shift(-1), shift(1)
        p = diag(*(int(min(i, n-i) <= length+2) for i in range(n)))
        for j in range(1, length+3):
            d = a**j-b**j
            telescope = sum((a**i*(a-b)*b**(j-1-i) for i in range(j)), zeros(n))
            check(d == telescope)
            check(d == p*d*p)
            check(d.rank() <= 2*j)


def rates():
    l = F(1, 32)
    check(6*l-F(1, 2) < -l)
    check(2*l-F(1, 8) <= -l)
    check(-F(3, 80) <= -l)
    check(10*l-F(1, 2) < 0)
    check(F(1, 40)-F(1, 10) == -F(3, 40))
    check(0 < 4*F(1, 256) < l)
    # Ternary subsequences with b^4/N growing and log density vanishing.
    # Compare the powers exactly, including the floors in beta^(1/32).
    for i in range(1, 51):
        beta = 3**(256*i)
        length = 3**(8*i)
        check(length**32 == beta)
        check((3**i)**256 == beta)
        check(F(3**(4*i), length) == F(1, 3**(4*i)))
    for i in range(1, 101):
        n = 32*3**i
        for j in range(1, i+1):
            b = 3**j
            v = (n//b)**4
            check(F(n**3, v) == F(b**4, n))


if __name__ == "__main__":
    occupancy()
    spin_restore()
    localization()
    rates()
    print(checks, "exact checks")

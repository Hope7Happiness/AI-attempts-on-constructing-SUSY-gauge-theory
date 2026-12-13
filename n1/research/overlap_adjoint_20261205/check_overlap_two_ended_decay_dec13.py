"""Exact checks on transported differences, circle and sparse planes."""
from fractions import Fraction as F
from itertools import product

import sympy as sp


count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def averages():
    # Unitary signed shifts with noncommuting directions. Check the
    # telescoping term with the average stopped at its own position.
    for n in range(3, 10):
        x, y = sp.zeros(n), sp.zeros(n)
        for i in range(n):
            x[i, (i+1) % n] = -1 if i == n-1 else 1
            y[i, (i+2) % n] = (-1)**(i % 3)
        check(x*x.T == y*y.T == sp.eye(n))
        for t, u in ((x, y), (y, x)):
            for k in range(1, 8):
                a = sum((t**j for j in range(k)), sp.zeros(n))/k
                check(a*(t-sp.eye(n)) == (t**k-sp.eye(n))/k)
                change = sum((u**j*(t*u-u*t)*u**(k-1-j) for j in range(k)),
                             sp.zeros(n))
                check(change == t*u**k-u**k*t)
            for L in range(1, 6):
                a = sum((t**j for j in range(L)), sp.zeros(n))/L
                c = sum((u**j for j in range(L)), sp.zeros(n))/L
                d = t-sp.eye(n)
                middle = c*(t**L-sp.eye(n))*c/L
                check(d*c*a*c == middle+(d*c-c*d)*a*c)
                check(middle == c*a*c*d+c*a*(d*c-c*d))
        # H=U S, with noncommuting positive diagonal and signed shift.
        s = sp.diag(*(1+sp.Rational(i, n) for i in range(n)))
        identity = sp.eye(n)
        h = x*s
        g = 1*identity+h
        check(identity-s**2 == g+g.T-g.T*g)
        check(2*(identity-s) == identity-s**2+(identity-s)**2)
        check(identity+x == g+x*(identity-s))


def resolvent():
    for j in range(1, 49):
        m = F(j, 48)
        for k in range(129):
            v = F(k, 128)
            den = m*m+(1-m*m)*v
            deficit = 1-m*(m+(1-m)*v)/den
            check(deficit == (1-m)*v/den)
            if m <= F(1, 2) and v >= m*m:
                check(deficit >= F(1, 4))
            check(0 <= (1-m)**2*v/den <= 1)
            eps = F(k+1, 129)
            if eps <= m:
                L = (48+j-1)//j
                check(1 <= L*m <= 2)
                check((L*eps**2)**2 <= 8*eps/L)
                check(eps/(L*m*m) <= eps/m)
    z, m = sp.symbols("z m")
    denom = m+(1-m)*z
    check(sp.cancel(m/denom-1+(1-m)*z/m-(1-m)**2*z**2/(m*denom)) == 0)


def path_exponent(endpoint, ell):
    # Count active first-axis bonds on the actual path in a side-b cell,
    # including the common, generally nontrivial, higher-level prefix.
    x, total, step = [0]*4, 0, ell**2//3
    while step:
        for axis in range(4):
            moves = step*(endpoint[axis]//step % 3)
            if axis == 0 and all(t % ell == 0 for t in x[1:]):
                def partial(t):
                    return (t//ell)*(ell//3)+min(t % ell, ell//3)
                total += partial(x[0]+moves)-partial(x[0])
            x[axis] += moves
        step //= 3
    check(tuple(x) == endpoint)
    return total


def geometry():
    for ell in (3, 9, 27, 81):
        h = ell//3
        check(F(h*h*ell*ell, ell**4) == F(1, 9))
        for xx in (0, h-1):
            for yy in (h, 2*h-1):
                for zz, tt in product((0, h, ell-1), repeat=2):
                    for high in product((0, 1, ell-1), repeat=4):
                        p = tuple(x+ell*q for x, q in zip((xx, yy, zz, tt), high))
                        r = (p[0]+h, *p[1:])
                        check(path_exponent(r, ell)-path_exponent(p, ell) == h)
        check(6*h*ell**5 == 2*ell**6)
        # Count the distinct plaquettes containing a changed edge.
        faces = set()
        for i, j, sign in product(range(h), (1, 2, 3), (-1, 1)):
            p = [i, 0, 0, 0]
            p[j] = min(sign, 0) % ell
            faces.add((tuple(p), j))
        check(len(faces) == 6*h)
        for s in range(1, ell+1):
            check(len({(i+ell) % ell for i in range(s)}) == s)


if __name__ == "__main__":
    averages()
    resolvent()
    geometry()
    print(f"overlap two-ended decay: {count} exact assertions passed")

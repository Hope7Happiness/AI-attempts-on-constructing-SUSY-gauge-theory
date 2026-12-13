"""Exact Clifford, free minimization, and projection diagnostics."""
from fractions import Fraction as F
from itertools import product

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def mm(a, b):
    return [[sum(x*y for x, y in zip(r, c)) for c in zip(*b)] for r in a]


def kron(a, b):
    return [[x*y for x in r for y in s] for r in a for s in b]


def adj(a):
    return [[x.conjugate() for x in c] for c in zip(*a)]


def plus(*args):
    return [[sum(c) for c in zip(*rs)] for rs in zip(*args)]


def scale(t, a):
    return [[t*x for x in r] for r in a]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def clifford():
    # Only exact Gaussian integers with components below 2**16.
    x = [[0, 1], [1, 0]]
    y = [[0, -1j], [1j, 0]]
    z = [[1, 0], [0, -1]]
    gam = [kron(x, s) for s in (x, y, z)] + [kron(y, eye(2))]
    for i, a in enumerate(gam):
        check(a == adj(a))
        for j, b in enumerate(gam):
            check(plus(mm(a, b), mm(b, a)) == scale(2*(i == j), eye(4)))
    color = [[[0, 0, 0], [0, 0, -1], [0, 1, 0]],
             [[0, 0, 1], [0, 0, 0], [-1, 0, 0]],
             [[0, -1, 0], [1, 0, 0], [0, 0, 0]]]
    check(plus(*(mm(adj(a), a) for a in color)) == scale(2, eye(3)))
    for p in product((-2, 0, 1), repeat=4):
        d = plus(scale(3, eye(4)), *(scale(1j*t, a) for t, a in zip(p, gam)))
        check(mm(d, adj(d)) == scale(9+sum(t*t for t in p), eye(4)))
        v = plus(*(scale(t, a) for t, a in zip(p, gam)))
        check(mm(v, v) == scale(sum(t*t for t in p), eye(4)))


def modes():
    for x in product((F(0), F(1, 10), F(1, 2), F(9, 10), F(1)), repeat=4):
        X = sum(x)
        if not X:
            continue
        z = (X*X-sum(t*t for t in x))/X
        w = 2*X
        f = w*w + sum(4*t*(1-t) for t in x)
        tr = sum((1-t)*(1-t/X) for t in x)
        check(f == 4*X*(1+z) and f >= 2*w)
        check(tr == 3-z and 0 <= tr <= 3)
        check(2*w*tr/(4*X*f) == 4/f-1/(4*X))
        old = 0
        for rho in (F(1, 20), F(1), F(4), F(400)):
            den = w+rho*f
            # phi = t D^* U, ||U||=1, including arbitrary off-minimum changes.
            t = -rho/den
            check(w*f*t+rho*f*(1+f*t) == 0)
            for delta in (F(0), F(-1, 11), F(3, 7)):
                v = t+delta
                check(w*f*v*v+rho*(1+f*v)**2 ==
                      rho*w/den + den*f*delta**2)
            val = 2*rho*w*tr/(4*X*den)
            check(old <= val <= 4/f-1/(4*X))
            old = val


def projections():
    # Noncommuting input and output projections.
    for n in (3, 4, 6, 9):
        E = eye(n)
        H = [[F(i*i-2*j+i*j, 13) for i in range(n)] for j in range(n)]
        def perp(d):
            v = [[i+d] for i in range(n)]
            return plus(E, scale(-F(1, mm(adj(v), v)[0][0]), mm(v, adj(v))))
        def norm2(a):
            return sum(x*x for r in a for x in r)
        for i, j in product(range(1, 5), repeat=2):
            p, q = perp(i), perp(j)
            check(mm(p, p) == p and mm(q, q) == q)
            hq = mm(H, q)
            check(norm2(H) == norm2(mm(H, plus(E, scale(-1, q)))) +
                  norm2(mm(plus(E, scale(-1, p)), hq)) + norm2(mm(p, hq)))


if __name__ == "__main__":
    clifford()
    modes()
    projections()
    print("Wilson residual symbol:", count, "exact checks")

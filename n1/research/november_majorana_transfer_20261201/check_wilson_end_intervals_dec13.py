"""Rational checks for the Wilson thermal fourth trace at two ends."""
from fractions import Fraction as Q
from itertools import product

checks = 0


def require(ok):
    global checks
    if not ok:
        raise ArithmeticError(checks)
    checks += 1


def adjoint(a):
    return list(zip(*a, strict=True))


def mul(a, b):
    return [[sum(x*y for x, y in zip(r, c, strict=True))
             for c in adjoint(b)] for r in a]


def tr(a):
    return sum(row[i] for i, row in enumerate(a))


def sq(a):
    return sum(x*x for row in a for x in row)


def diagonal(v):
    return [[a*(i == j) for j in range(len(v))] for i, a in enumerate(v)]


for n in range(2, 6):
    for k in range(1, 13):
        a = [[(k*i*i+5*j-3*i*j) % 13-6 for j in range(n)] for i in range(n)]
        for b in (a, adjoint(a)):
            q = mul(b, adjoint(b))
            for p in (1, 2, 3):
                t = diagonal([Q(i+1, n)**p for i in range(n)])
                d = mul(t, t)
                dq, qd = mul(d, q), mul(q, d)
                comm = [[x-y for x, y in zip(r, s, strict=True)] for r, s in zip(dq, qd, strict=True)]
                x = mul(t, b)
                norm4 = sq(mul(x, adjoint(x)))
                require(norm4 == tr(mul(dq, dq)))
                require(2*(tr(mul(mul(d, d), mul(q, q)))-norm4) == sq(comm))
for k in range(9):
    n = 36*3**(2*k)
    for s, t in product(range(1, 9), repeat=2):
        for width in (s+t, (n//2+s+t)//2, n//2):
            left, right = n//4-s, n//4-t
            require(min(left, right) >= 0 and left+right <= n-width)
            require(width-s-t+(n-width-left-right) == n//2)
            require(2*(2*left)+4*s == n)
            require(2*Q(1, 4)+n*Q(1, 2*n) == 1)
for i, j, k in product(range(-5, 6), repeat=3):
    r = i*i+j*j+k*k
    u = (Q(1-r, 1+r), *(Q(2*t, 1+r) for t in (i, j, k)))
    require(sum(v*v for v in u) == 1)
    require(2*(u[0]-1) == -((u[0]-1)**2+sum(v*v for v in u[1:])))
    # Simultaneous conjugation by the three quaternion units and the identity.
    for l in range(3):
        require(u[l+1]+sum((2*(m == l)-1)*u[l+1] for m in range(3)) == 0)
print(f"Wilson thermal end intervals: {checks} exact checks passed")

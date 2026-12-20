"""Finite checks of weighted projections and the temporal counting argument."""
from fractions import Fraction as Q
from itertools import product
from math import prod

from sympy import I, Matrix, Rational, diag, eye, trace, zeros

checks = 0


def check(test):
    global checks
    if not test:
        raise AssertionError(checks)
    checks += 1


def projections():
    t = diag(3, 0, 1, 2)
    u = Matrix([[1, 1, 1, 1], [1, -1, 1, -1],
                [1, 1, -1, -1], [1, -1, -1, 1]])*diag(1, I, 1, -I)/2
    check(u*u.H == eye(4))
    for bits in product((0, 1), repeat=4):
        p = u*diag(*bits)*u.H
        check(p*p == p and p.H == p)
        for a in (1, 2, 3):
            for k in (1, 2, 3, 5):
                n = 2*k*a
                h = p*t**a
                lhs = trace((h*h.H)**k).expand()
                check(lhs == trace((h.H*h)**k).expand())
                check(lhs <= trace(p*t**n))
                if k == 1:
                    check(lhs == trace(p*t**n))
                if 0 < sum(bits) < 4 and k > 1:
                    check(lhs < trace(p*t**n))
    # Noncommuting operators and both choices of high side in a trace.
    p = u*diag(1, 0, 1, 0)*u.H
    q = eye(4)-p
    a = Matrix([[0, 1, 0, 2], [-1, I, 0, 0], [0, I, 1, 2], [0, 1, I, 0]])
    h = p*a+q*a*p
    check(q*h*q == zeros(4))
    check(h == p*h+q*h*p)
    check(p*t != t*p)
    for n in range(2, 7):
        for b in (1, 3):
            block = t**b
            terms = [p*h, q*h*p]
            total = 0
            for choices in product((0, 1), repeat=n):
                z = eye(4)
                for j in choices:
                    z = (z*terms[j]*block).expand()
                total += trace(z)
            check(total.expand() == trace((h*block)**n).expand())


def time_powers():
    for n in range(2, 10):
        # Half-gap units also cover odd integer b.
        for choices in product((-1, 0, 1), repeat=n):
            units = [0]*n
            for i, side in enumerate(choices):
                if side:
                    units[(i-(side < 0)) % n] += 1
            check(max(units) <= 2)
            check(sum(units) == sum(s != 0 for s in choices))
            check(sum(2-x for x in units)+sum(units) == 2*n)


def coefficient_sum():
    for n in range(2, 5):
        for r in range(4):
            # Two edges at each time, three labels per edge.
            weights = [1, 2**(3+r), 3**(3+r)]
            for z in (2, 11):
                one = sum(weights)**2-1
                total = 0
                for labels in product(range(3), repeat=2*n):
                    s = sum(max(labels[i:i+2]) > 0 for i in range(0, 2*n, 2))
                    if not s:
                        continue
                    total += z**s*prod(weights[i] for i in labels)
                check(total == (1+z*one)**n-1)
    for k in range(1, 15):
        for r in range(5):
            check((1+k)**(3+r) >= k**r*(1+k)**3)
            check(sum((1+i)**(3+r) for i in range(k+1)) <= (k+1)**(4+r))


def times():
    for n in range(2, 15):
        for gap in (1, n//2):
            for p in range(4):
                # q is exp(-D/N). Keep the time products as integers using
                # a common denominator so all coincidences are exhaustive.
                q = Q(4, 5)
                dist = [min(s, n-s) for s in range(n)]
                num = [4**k*5**(n-k) for k in range(n)]
                total = 0
                for rows in product(range(n), repeat=p):
                    closest = min([gap]+[dist[i] for i in rows])
                    cost = num[closest]
                    check(cost <= num[gap]+sum(num[dist[j]] for j in rows))
                    check((closest == 0) == (0 in rows))
                    total += cost
                mean = Q(total, (n**p)*(5**n))
                upper = q**gap+Q(p, n)*sum(q**d for d in dist)
                check(mean <= upper <= q**gap+Q(p, n)*(1+2*q/(1-q)))
        check(n**3*Q(1, n**5) == Q(1, n**2))
    # Either physical transfer gap can supply the small projection.
    for n in range(2, 51):
        for left in range(1, n):
            right = n-left
            check(2*min(left, right) <= n)
            check(Rational(left, n)+Rational(right, n) == 1)


if __name__ == "__main__":
    projections()
    time_powers()
    coefficient_sum()
    times()
    print("PASS", checks)

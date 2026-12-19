"""Exact polynomial and mass checks for wilson_spatial_symbol_dec19.md."""
from fractions import Fraction as Q
from itertools import product
from math import comb

checks = 0


def verify(value):
    global checks
    if not value:
        raise AssertionError(checks)
    checks += 1


def multiply(x, y):
    # 2 by 2 matrices over the truncated polynomial ring Q[g]/g^3.
    return tuple(tuple(sum(x[d][i*2+k]*y[degree-d][k*2+j]
                           for d in range(degree+1) for k in range(2))
                       for i, j in product(range(2), repeat=2))
                 for degree in range(3))


def test_cut():
    bound = 20
    for value, coupling, second, order in product(
            (Q(1, 10), Q(1, 3), Q(7), Q(16)), (-3, 0, 7), (-8, 1, 4), (1, 2, 6)):
        matrix = ((0, 0, 0, value), (0, coupling, coupling, 2),
                  (second, 1, 1, -2))
        power = ((1, 0, 0, 1), (0, 0, 0, 0), (0, 0, 0, 0))
        entry, linear = Q(0), Q(0)
        for k in range(2*order+1):
            power = multiply(power, matrix)
            coeff = Q(comb(2*order, k), (-bound)**k)
            entry += coeff*power[2][0]
            linear += coeff*power[1][2]
        residual = (1-value/bound)**(2*order)
        verify(linear == residual*coupling)
        verify(entry == second-coupling**2*(1-residual)/value)
        verify(entry >= second-coupling**2/value)
    for i, n in product(range(-23, 20), (1, 3, 25)):
        verify(i*(1-Q(i, bound))**(2*n) <= i)


def test_minimum():
    # x_mu = sin(q_mu/2)^2, the two different denominators must not be mixed.
    values = (Q(0), Q(1, 16), Q(1, 4), Q(1, 2), Q(3, 4), Q(1))
    for x in product(values, repeat=4):
        total = sum(x)
        if total == 0:
            continue
        q2 = 4*total
        w = 2*total
        f = w*w+4*sum(t*(1-t) for t in x)
        transverse = sum((1-t)*(1-t/total) for t in x)
        u2 = 2*transverse/q2
        limiting = 3/q2+w*u2/f
        verify(limiting == 2/q2+4/f)
        lam = Q(101, 100)
        previous = None
        for rho in (2, 4, 16, 99):
            free = rho*f-lam*w
            verify(free > 0)
            # Trial column equals s D_0^* U w and ||U w||^2 averages to u2.
            s = -rho/free
            def trial(t):
                return rho*(1+t*f)**2*u2-lam*(w*t*t*f*u2+3/q2)
            minimum = -lam*(3/q2+rho*w*u2/free)
            verify(trial(s) == minimum)
            verify(trial(s+1)-minimum == free*f*u2)
            verify(minimum <= -lam*limiting)
            if previous is not None:
                verify(previous <= minimum)
            previous = minimum


def test_primitives():
    for size in range(2, 33):
        for position in range(size):
            c = [Q(int(i == position))-Q(1, size) for i in range(size)]
            primitive = [sum(c[:j+1]) for j in range(size)]
            verify(primitive[-1] == 0)
            for j in range(size):
                verify(c[j] == primitive[j]-primitive[j-1])
            for exponent in (0, 1, 4):
                v = [j**exponent for j in range(size+1)]
                verify(sum(a*b for a, b in zip(c, v)) ==
                       sum(p*(v[j]-v[j+1]) for j, p in enumerate(primitive)))
    # The Euler polynomial multiplier projects times the squared norm.
    for d in product((-2, -1, 0, 1, 2), repeat=4):
        norm = sum(x*x for x in d)
        for mu in range(4):
            col = tuple(norm*int(i == mu)-d[i]*d[mu] for i in range(4))
            verify(sum(x*y for x, y in zip(d, col)) == 0)


if __name__ == "__main__":
    test_cut()
    test_minimum()
    test_primitives()
    print(f"Wilson upper kinetic symbol: {checks} exact checks passed.")

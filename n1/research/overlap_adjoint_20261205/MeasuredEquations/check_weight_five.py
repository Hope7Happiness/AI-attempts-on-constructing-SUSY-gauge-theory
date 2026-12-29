"""Four distinct axes, exact integer-scaled SU(2) links and clover test.

q / sqrt(L) is a link. Adjoint rotations use denominator L and
plaquettes denominator L². No sampling assertion is made.
"""
from fractions import Fraction
from itertools import permutations, product
from pathlib import Path
from random import Random
from runpy import run_path

ops = run_path(str(Path(__file__).with_name('check_plaquette.py')))
qmul, inv, rotate, dot, cross, times, add = (
    ops[name] for name in ('qmul', 'inv', 'rotate', 'dot', 'cross', 'times', 'add'))


def sub(x, y):
    return add(x, times(-1, y))


def shift(x, k, delta=1):
    y = list(x)
    y[k] = (y[k]+delta) % 4
    return tuple(y)


def loop(U, x, k, j):
    return [U[k][x], U[j][shift(x, k)], inv(U[k][shift(x, j)]), inv(U[j][x])]


def multiply(seq):
    v = (1, 0, 0, 0)
    for q in seq:
        v = qmul(v, q)
    return v


def clover(U, x, k, j):
    # Use all four literal cyclic rotations with their actual base points.
    a = shift(x, k, -1)
    b = shift(x, j, -1)
    starts = [x, a, shift(a, j, -1), b]
    p = (0, 0, 0)
    for step, base in enumerate(starts):
        q = loop(U, base, k, j)
        p = add(p, multiply(q[step:] + q[:step])[1:])
    return p  # denominator 2L²


def trial(axes, coordinates, radius):
    mu, nu, lam, kap = axes
    L = radius**2 + 3
    U = [{x: (radius, *v) for x, v in axis.items()} for axis in coordinates]
    sites = list(U[0])
    P = {x: clover(U, x, lam, kap) for x in sites}
    D = {x: sub(times(L, P[x]), rotate(U[nu][x], P[shift(x, nu)])) for x in sites}
    V = {x: add(times(L, P[x]), rotate(U[mu][x], P[shift(x, mu)])) for x in sites}
    # Direct left plus right variation of the fundamental mu link.
    # The common extra denominator is 4L².
    dU = {x: add(qmul((0, *P[x]), U[mu][x]),
                 qmul(U[mu][x], (0, *P[shift(x, mu)]))) for x in sites}
    linear = quadratic = 0
    for x in sites:
        n = shift(x, nu)
        q = loop(U, x, mu, nu)
        p = multiply(q)
        du = add(multiply([dU[x], *q[1:]]),
                 multiply([*q[:2], inv(dU[n]), q[3]]))[1:]
        # Independent formula with the adjoint forward and backward factors.
        tv = rotate(U[nu][x], V[n])
        plus = add(times(p[0], V[x]), cross(V[x], p[1:]))
        minus = add(times(p[0], tv), cross(p[1:], tv))
        if times(L**2, du) != sub(times(L, plus), minus):
            raise ArithmeticError(('two-link derivative', axes, x))
        z = add(times(L, D[x]), rotate(U[mu][x], D[shift(x, mu)]))
        linear += dot(D[x], du)
        quadratic += dot(z, z)
    if quadratic <= 0 or linear <= 0:
        raise ArithmeticError(('empty or wrong sign', axes, radius))
    return abs(Fraction(2*L*linear, quadratic)-1)


def independent_sites(axes):
    mu, nu, lam, kap = axes
    selected = set(product((0, 2), repeat=4))
    for x in selected:
        all_free = []
        for delta, epsilon in product((0, 1), repeat=2):
            y = shift(shift(x, mu, delta), nu, epsilon)
            # A backward lam link is in an odd lam column. It is
            # reconstructed without using any free even-column plaquette.
            if shift(y, lam, -1)[lam] % 2 != 1:
                raise ArithmeticError("column collision")
            for i, j in product((0, -1), repeat=2):
                z = shift(shift(y, lam, i), kap, j)
                if z in selected:
                    all_free.append(z)
        if all_free != [x] or x[kap] == 3:
            raise ArithmeticError(('free plaquette collision', axes, x))


def main():
    rng = Random(1559)
    coord = [{x: tuple(rng.choice((-1, 1)) for _ in range(3))
              for x in product(range(4), repeat=4)} for _ in range(4)]
    count = 0
    maxerr = F0 = Fraction(0)
    for axes in permutations(range(4)):
        independent_sites(axes)
        for radius in [1024, 65536]:
            diff = trial(axes, coord, radius)
            if not F0 <= diff < Fraction(4, radius):
                raise ArithmeticError(('leading norm', axes, radius, diff))
            if radius == 65536:
                maxerr = max(maxerr, diff)
            count += 4**4
    print('PASS', count, 'integer two-link identities and',
          24*2**4, 'independent-site checks. Max leading relative error at radius 65536',
          f'{float(maxerr):.4g}')


if __name__ == '__main__':
    main()

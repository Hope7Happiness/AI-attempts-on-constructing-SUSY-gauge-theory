"""Exact finite spin and scaling checks, without gauge integration."""

from fractions import Fraction as F
from itertools import product

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def trans(a):
    return list(map(list, zip(*a)))


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in trans(b)] for row in a]


def plus(a, b):
    return [[x+y for x, y in zip(row, col)] for row, col in zip(a, b)]


def times(c, a):
    return [[c*x for x in row] for row in a]


def matrix(real, imag):
    # Real representation of a complex map.
    return [x + y for x, y in zip(real + imag, times(-1, imag) + real)]


def skew(entries):
    result = times(0, eye(4))
    it = iter(entries)
    for j in range(4):
        for k in range(j+1, 4):
            result[j][k] = next(it)
            result[k][j] = -result[j][k]
    return result


def tr(a):
    return sum(row[i] for i, row in enumerate(a))


def determinant(a):
    a = [row[:] for row in a]
    result = F(1)
    for j in range(len(a)):
        assert a[j][j] > 0  # applied to strictly positive Gram matrices
        result *= a[j][j]
        for k in range(j+1, len(a)):
            factor = -a[k][j]/a[j][j]
            a[k] = [x+factor*y for x, y in zip(a[k], a[j])]
    return result


def tests():
    # Symplectic charge pairs, six independent complex skew directions.
    c = skew([1, 0, 0, 0, 0, 1])
    zero = times(0, eye(4))
    check(mul(trans(c), c) == eye(4))
    for i, j in product(range(6), repeat=2):
        cr, ci = (skew([F(k == l, 11) for l in range(6)]) for k in (i, j))
        br, bi = mul(trans(c), cr), mul(trans(c), ci)
        check(mul(c, br) == times(-1, trans(cr)))
        check(mul(c, bi) == times(-1, trans(ci)))
        a = F(1, 4)
        m = F(i-j, 20)
        anchor = [1+a, 1+a, 2+a, 2+a]
        d = [[x*v for x in row] for row, v in zip(eye(4), anchor)]
        g = [[x/v for x in row] for row, v in zip(eye(4), anchor)]
        shift = matrix(plus(br, times(m-a, eye(4))), bi)
        d0, g0 = matrix(d, zero), matrix(g, zero)
        d1 = plus(d0, shift)
        gram = plus(mul(trans(d1), d1), times(a*a, eye(8)))
        relative = mul(trans(g0), mul(gram, g0))
        y = mul(shift, g0)
        check(relative == plus(mul(trans(plus(eye(8), y)), plus(eye(8), y)),
                               times(a*a, mul(trans(g0), g0))))
        check(tr(relative)-8 == 2*tr(y)+tr(mul(trans(y), y))+a*a*tr(mul(trans(g0), g0)))
        check(determinant(relative) <= (tr(relative)/8)**8)
    # The two regimes for counting singular values and the pressure exponent.
    for p in range(3, 33):
        alpha = F(p, 2*p+1)
        check(2*alpha < 1)
        check(1+2*alpha == 2-F(1, 2*p+1) > F(5, 3))
        for j in range(41):
            height = F(j, 20)
            # A dyadic shell of height beta^(-height) in the
            # squared inverse moment. Count by both available bounds.
            exponent = max(2*height, min(4*height, 4*alpha)) - 2*height
            check(exponent >= 0)
            if height <= 2*alpha:
                check(exponent == min(2*height, 4*alpha-2*height))
            else:
                check(exponent == 0)
            # Suppression of high shells by a^2 for a <= q^2.
            check(4*alpha+exponent >= 4*alpha)
    check(1+2*F(4, 9) == F(17, 9))


if __name__ == '__main__':
    tests()
    print(count, 'exact assertions passed')

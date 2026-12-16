"""Exact checks of the moving line, contact removal and 4D walk bound."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
from random import Random

rng = Random(261216)
one = (1, 0, 0, 0)
zero = (0, 0, 0, 0)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def adj(x):
    a, b, c, d = x
    return (a, -b, -c, -d)


def sq(x):
    return sum(a*a for a in x)


def dot(row, col):
    z = zero
    for a, b in zip(row, col):
        z = add(z, mul(a, b))
    return z


def cdet(rows):
    # Complex determinant of a quaternionic matrix in interleaved order.
    a = []
    for row in rows:
        top, bot = [], []
        for r, i, j, k in row:
            top.extend([(r, i, 0, 0), (j, k, 0, 0)])
            bot.extend([(-j, k, 0, 0), (r, -i, 0, 0)])
        a.extend((top, bot))
    dp = {0: one}
    for row in a:
        new = {}
        for mask, det in dp.items():
            for i, x in enumerate(row):
                if mask >> i & 1 or x == zero:
                    continue
                y = mul(det, x)
                if (mask >> i).bit_count() & 1:
                    y = tuple(-t for t in y)
                key = mask | (1 << i)
                new[key] = add(new.get(key, zero), y)
        dp = new
    c = dp.get((1 << len(a))-1, zero)
    assert c[1:] == (0, 0, 0) and c[0] >= 0
    return c[0]


def random_q():
    return tuple(rng.randrange(-3, 4) for _ in range(4))


def moving():
    tested = 0
    for n in (1, 2, 3, 4):
        for t in range(50):
            # Explicit right null vector, including rank deficient fixtures.
            u = [random_q() for _ in range(n-1)] + [one]
            rest = []
            for j in range(n-1):
                row = [random_q() for _ in range(n-1)]
                if t % 7 == 0 and j == 0:
                    row = [zero]*(n-1)
                rest.append(row + [tuple(-a for a in dot(row, u))])
            scale = cdet([row[:-1] for row in rest])
            for j in range(n):
                minor = [row[:j]+row[j+1:] for row in rest]
                assert cdet(minor) == scale*sq(u[j])
                tested += 1
            entries = [[random_q() for _ in range(n)] for _ in range(4)]
            r = [random_q() for _ in entries]
            row = [dot([adj(a) for a in r], col) for col in zip(*entries)]
            for v in entries + [row]:
                assert cdet([v]+rest) == scale*sq(dot(v, u))
                tested += 1
            assert dot(row, u) == dot([adj(a) for a in r],
                                      [dot(v, u) for v in entries])
            tested += 1
    return tested


def tree(xs):
    # Integer circle distance in mesh units. Include the mesh at contact.
    if len(xs) < 2:
        return 1
    reached = {0}
    value = 1
    while len(reached) < len(xs):
        d, j = min((max(1, min(abs(xs[i]-x), 9-abs(xs[i]-x))), j)
                   for i in reached for j, x in enumerate(xs) if j not in reached)
        reached.add(j)
        value *= d**3
    return value


def contacts():
    count = 0
    for k in range(2, 7):
        for y in product((0, 1, 3, 5, 8), repeat=k-1):
            a = tree(y)
            for x in range(9):
                b = tree((x,)+y)
                if x in y:
                    assert a == b
                assert b*8**(k-2) >= a
                count += 1
    return count


def walk():
    # Convolve independent one-axis returns, retaining time interleavings.
    f = [1]+[0]*13
    for _ in range(4):
        f = [sum(comb(2*n, 2*k)*comb(2*k, k)*f[n-k]
                 for k in range(n+1)) for n in range(14)]
    total = sum(factorial(26)//(factorial(a)*factorial(b)*factorial(c)*
                                factorial(13-a-b-c))**2
                for a in range(14) for b in range(14-a) for c in range(14-a-b))
    assert total == f[13] == 349019710593278412800
    assert 227*total < 2*F(37, 5)**26 < 229*total
    # (1/sqrt(2) - 7/10)/(13+1/sqrt(2)) > 1/2000
    assert 2*(1400+13)**2 < 1999**2
    return total


if __name__ == "__main__":
    print("26-step returns", walk())
    print("quaternionic cofactor checks", moving())
    print("mesh tree checks", contacts())

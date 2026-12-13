"""Hard projection leakage in signed bases and spectral boundaries."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

checks = Counter()


def check(key, value):
    if not value:
        raise ArithmeticError(key)
    checks[key] += 1


def orthogonal(size):
    v = list(range(1, size+1))
    return [[int(i == j)-F(2*v[i]*v[j], sum(k*k for k in v))
             for j in range(size)] for i in range(size)]


for n in range(1, 9):
    a = [F((j*5) % 13-6, 7) for j in range(n)]
    b = [F((-1)**j*(j+1), 8) for j in range(n)]
    u = orthogonal(n)
    y = [[x*w for x in row for w in (F(3, 5), F(-4, 5))] for row in u]
    for i, j in product(range(n), repeat=2):
        check("rows", sum(x*z for x, z in zip(y[i], y[j])) == (i == j))
    for t in (F(1, 8), F(1, 4), F(3, 7), F(5, 8), F(1)):
        p, e = [[int(abs(x) <= t) for x in arr] for arr in (a, b)]
        v = [w for w in e for _ in range(2)]
        diff = sum((p[i]-v[j])*y[i][j]**2
                   for i, j in product(range(n), range(2*n)))
        check("two leakages", sum(p)-sum(e) == diff)
        for i, j in product(range(n), repeat=2):
            q = [x*z for x, z in zip(y[i], y[j])]
            check("matrix", (i == j)*p[i]-sum(x*h for x, h in zip(q, v)) ==
                  sum(x*(p[i]-h) for x, h in zip(q, v)))

for k in range(9):
    alpha = F(1, 2**k)
    bands = [alpha*2**j for j in range(k)]
    check("square sum", alpha+sum(alpha**2/r for r in bands) <= 3*alpha)
    check("root products", sum(r*alpha**2/r for r in bands) == k*alpha**2)
    for j in range(-64, 65):
        b = F(j, 32)
        d = abs(abs(b)-1)
        width = [r for r in bands if r < d <= 2*r]
        check("ties", len(width)+int(d <= alpha) == 1)
        for i in (-48, -32, -18, 0, 24, 32, 33):
            a = F(i, 32)
            if (abs(b) <= 1) != (abs(a) <= 1) and width:
                check("signed", abs(a-b) >= d > width[0])

for a, b in product(range(-12, 13), range(-45, 46)):
    if abs(a) <= 12 and abs(b) > 24:
        check("far", 2*abs(a-b) >= abs(b))


def test_function(x):
    return (x**(-2)-1)**2*(1-x*x)**3


for j in range(1, 20):
    h = F(j, 20)
    for i in range(25):
        a = F(i, 20)
        grid = [F(x, 20) for x in range(j, 21)]
        diff = -test_function(h)*(a <= h)-sum(
            (test_function(t)-test_function(s))*(a <= s)
            for s, t in zip(grid, grid[1:]))
        check("boundary", diff == (test_function(a) if h < a <= 1 else 0))
print("Overlap hard spectrum:", sum(checks.values()), "exact checks passed")

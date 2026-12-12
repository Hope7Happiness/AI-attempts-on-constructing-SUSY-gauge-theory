"""Exact Cayley rotations, mass smoothing and terminal powers."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from sympy import I, Rational, eye

passed = 0


def check(condition):
    global passed
    assert condition
    passed += 1


# Two opposite eigenphases, doubled by the transpose block to give skew pairs.
# The analytic Cayley parameter is i*t, hence the two norm changes are reciprocal.
phases = [F(-1), F(1)] + [F(16 - a*a, 16 + a*a) for a in range(1, 11)]
for x, m, q, k in product(phases, (F(0), F(1, 16), F(4, 5), F(1)), range(4, 16), range(5)):
    u = F(1, q)
    t = k * u / 4
    factors = [(1 - z) / (1 + z) for z in (t, -t)]
    shifted = [((1 + m)**2 + ((1 - m) * r)**2 + 2 * (1 - m*m) * r * x) / 4
               for r in factors]
    p = (1 + x) / 2
    d = m*m + (1 - m*m) * p
    eps = 16 * u**2
    mp2 = (m*m + eps) / (1 + eps)
    check(m*m <= mp2 <= 1)
    check((1 + eps) * (mp2 + (1 - mp2) * p) == d + eps)
    check(sum(shifted) / 2 + u**2 <= d + eps)
    check(prod(max(s, u*u) for s in shifted) <= prod(s + u*u for s in shifted))
    check(prod(s + u*u for s in shifted) <= (sum(shifted) / 2 + u*u)**2)
    if x == -1 and m == 0:
        check(d == 0 and mp2 > 0)


def rotation(i, j, t):
    a = eye(3)
    a[i, i] = a[j, j] = (1 - t**2) / (1 + t**2)
    a[i, j] = -2 * t / (1 + t**2)
    a[j, i] = -a[i, j]
    return a


# Matrix checks with a noncommuting background. Smoothing tests one full block;
# adjoining its transpose preserves the singular list with double multiplicities.
for q, a, m in product((8, 19), (0, 1, 2), (0, Rational(1, 13), 1)):
    u = Rational(1, q)
    base = rotation(1, 2, Rational(a)) * rotation(0, 2, Rational(3, 7))
    D = ((1 + m) * eye(3) + (1 - m) * base) / 2
    B = []
    for z in (I * u, -I * u):
        r = rotation(0, 1, z) * base
        check((r.T * r).expand() == eye(3))
        d = ((1 + m) * eye(3) + (1 - m) * r) / 2
        B.append((d.H * d + u**2 * eye(3)).expand())
    check(B[0].det().expand() == B[1].det().expand())
    avg = (B[0] + B[1]) / 2
    check((avg.det() - B[0].det()).expand() >= 0)
    delta = D.T * D + 16 * u**2 * eye(3) - avg
    for indices in ((0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)):
        check(delta.extract(indices, indices).det() >= 0)

for r, b, beta in product(range(2, 28, 2), (3, 9, 27), (4, 5, 16)):
    # An independent rational upper bound for the squared transport growth.
    price = F(beta, b) * F(2)**(1 + (32 * b) // beta)
    for degree in range(0, r + 1, 2):
        bound = sum(comb(degree, 2*i) * F(b - 1, 2*b)**i * price**(degree//2 - i)
                    for i in range(degree//2 + 1))
        check(bound <= 2**r * max(F(1), price)**(r//2))
print(f"{passed} finite assertions passed")

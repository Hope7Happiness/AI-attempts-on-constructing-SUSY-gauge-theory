"""Exact Wilson recurrences on two coordinates and arbitrary interval centers."""
from fractions import Fraction as F
from itertools import product
from random import Random
from sympy import Matrix, eye, zeros

passed = 0
rng = Random(120675)


def check(condition):
    global passed
    assert condition
    passed += 1


gamma = [Matrix.diag(1, -1), Matrix([[0, 1], [1, 0]])]
for g, h in (gamma, gamma[::-1]):
    P, Q = (eye(2) + g) / 2, (eye(2) - g) / 2
    check(P * Q == Q * P == zeros(2))
    check(P * P == P and Q * Q == Q)
    for sign in (-1, 1):
        check(P * (eye(2) + sign*h) * P / 2 == P/2)

# Test the projected recurrences as equalities before taking norms. The
# unused transverse terms are included in an arbitrary diagonal block.
P, Q = (eye(2) + gamma[0]) / 2, (eye(2) - gamma[0]) / 2
U, V = (eye(2) - gamma[1]) / 2, (eye(2) + gamma[1]) / 2
for l in (1, 3, 6, 7):
    sites = list(product(range(l), repeat=2))
    field = {z: Matrix([rng.randrange(-8, 9) for _ in range(2)]) for z in sites}
    D = Matrix([[4, 1], [-1, 9]])

    def f(x, y):
        return field.get((x, y), zeros(2, 1))

    def residual(x, y):
        return D*f(x, y)-Q*f(x+1, y)-P*f(x-1, y)-U*f(x, y+1)-V*f(x, y-1)

    recovered = {}
    for x, y in sorted(sites, key=lambda z: 2*z[0]+z[1]):
        def r(i, j):
            return recovered[i, j] if (i, j) in field else zeros(2, 1)

        minus = (D*r(x-1, y)-P*r(x-2, y)-U*r(x-1, y+1)
                 -V*r(x-1, y-1)-residual(x-1, y))
        plus = 2*P*(D*r(x, y-1)-P*r(x-1, y-1)-V*r(x, y-2)
                    -U*minus-residual(x, y-1))
        check(minus == Q*f(x, y) and plus == P*f(x, y))
        recovered[x, y] = plus + minus
    check(recovered == field)

for j in range(1, 141):
    check(5+73*80**(j-1) <= 80**j)
    check(j*80**(3*j) < 80**(4*j))
check(2*(12+1+1)+3*(12+1+1+1) == 73)
for n in range(8, 129):
    for length in range(1, n+1):
        intervals = [list(range(i, min(i+length, n))) for i in range(0, n, length)]
        enlarged = [block[:-2]+[(block[0]-1) % n, block[-2]]
                    for block in intervals if len(block)>2]
        all_sites = [i for block in enlarged for i in block]
        check(len(set(all_sites)) == len(all_sites))
        removed = sum(min(len(z), 2) for z in intervals)
        check(removed <= 2*((n+length-1)//length))
        check(n**4-(n-removed)**2*n**2 <= 4*((n+length-1)//length)*n**3)

for a, b in product(range(-14, 15), repeat=2):
    for t in (F(1, 9), F(3, 7), F(9, 10)):
        for at_zero in (-1, 0, 1):
            def sign(j):
                return at_zero if j == 0 else (1 if j > 0 else -1)

            check((sign(a)-sign(b))**2 <=
                  4*int(abs(F(a, 10)) <= t) + 4*(F(a-b, 10)/t)**2)
print(f"{passed} finite assertions passed")

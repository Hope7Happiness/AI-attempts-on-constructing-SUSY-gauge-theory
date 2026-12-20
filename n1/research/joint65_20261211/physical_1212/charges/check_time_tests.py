"""Rational checks for time_tests.md. The Hilbert-space limits are analytic."""
from collections import Counter
from fractions import Fraction as F
from math import comb, factorial
from itertools import product

counts = Counter()


def test(part, ok):
    if not ok:
        raise AssertionError(part)
    counts[part] += 1


def odd_product(n):
    result = 1
    for i in range(1, n + 1, 2):
        result *= i
    return result


# Unit sphere averages against probability area. Expand the two
# coordinates independently, using the even double-factorial moments.
for j in range(17):
    for i in range(j + 1):
        mom = F(odd_product(2*i-1) * odd_product(2*(j-i)-1), odd_product(2*j+1))
        term = mom / (factorial(2*i) * factorial(2*(j-i)))
        test("spherical coefficient", term == F(comb(j, i), factorial(2*j+1)))
    for b, q in product([1, F(4, 3), 2, 3], [0, F(1, 5), 1, 3, 8]):
        x = F(b)**2
        value = sum(comb(j, i) * x**(2*i) * (-(x+q)**2)**(j-i)
                    for i in range(j+1))
        test("positive energy", value == (-q*(2*x+q))**j)
        if q == 0:
            test("unit integral", value == int(j == 0))
        other = x*x - (x-q)**2
        test("opposite orientation", other == q*(2*x-q))
        if 0 < q < 2*x:
            test("hyperbolic", other > 0 and -q*(2*x+q) < 0)

test("causal support", F(1, 2) + 6*F(1, 12) == 1)
for b, j in product([1, 2, 5, 21, F(3, 2)], range(-16, 15)):
    E = F(2)**j
    q = b*E/12
    v = q*(2*b*b + q)
    test("one-sided", v >= b**3 * E/6)
    test("six convolutions", min(1, 1/v)**6 <= (7/(1+b**3 * E))**6)
for b, j, power in product([1, 2, 11, F(7, 4)], range(27), (3, 5)):
    b = F(b)
    shell = b**6 * F(2)**(-6*j) * (F(2)**j/b**3)**power
    test("shell identity", shell == b**(6-3*power) * F(2)**((power-6)*j))
    test("shell ratio", F(2)**(power-6) <= F(1, 2))
    test("UV", b**6 * (b**3)**(-6) <= b**(6-3*power))

# For odd CAR matrices in finite tensors, average the one-particle
# vectors of N independent sites and apply the unnormalized charge.
# This checks the nonzero component of (10), not the infinite-space limit.
def car(site, occupation, create):
    if bool(occupation & (1 << site)) == create:
        return None
    crossings = (occupation & ((1 << site) - 1)).bit_count()
    return (-1)**crossings, occupation ^ (1 << site)


for n in range(1, 12):
    ket = {}
    for j in range(n):
        sign, position = car(j, 0, True)
        ket[position] = F(sign, n)
    test("small word", sum(z*z for z in ket.values()) == F(1, n))
    result = Counter()
    for j in range(n):
        for pos, z in ket.items():
            out = car(j, pos, False)
            if out:
                sign, position = out
                result[position] += z*sign
    test("vacuum witness", result == {0: 1})
    for pos in range(1 << n):
        for j in range(n):
            first = bool(pos & (1 << j))
            sign, other = car(j, pos, not first)
            test("reflected partner", car(j, other, first) == (sign, pos))
            test("Pauli", car(j, other, not first) is None)

print(dict(counts))
print("PASS", sum(counts.values()))

"""Exact tests of the moment descent, Haar replacements and source mass factors."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod
from random import Random

passed = 0
rng = Random(539431)


def check(condition):
    global passed
    assert condition
    passed += 1


def recurrence(p, x, k):
    h0, h = 1, x
    for j in range(1, k):
        h0, h = h, x * h - j * (p - j + 1) * h0
    return h


# All sign counts, with exact binomial coefficient extraction.
for p in range(2, 53):
    for positives in range(p + 1):
        x = 2 * positives - p
        for k in range(2, p + 1, 2):
            poly = recurrence(p, x, k)
            direct = factorial(k) * sum(
                (-1)**i * comb(positives, k - i) * comb(p - positives, i)
                for i in range(k + 1))
            check(poly == direct)
            check(x**k <= 2**k * poly + (100 * k * p)**(k//2))
            if x*x >= 4*k*p:
                check(poly >= 0)
            if x*x >= 16*k*p:
                check(2**k * poly >= x**k)
            check(factorial(k) * comb(p, k) <= p**k)

# Independent signs given an arbitrary deterministic list of real means.
for p in range(2, 10):
    means = [F(rng.randrange(-7, 8), 7) for _ in range(p)]
    weights = {e: prod((1 + a * b) / 2 for a, b in zip(e, means))
               for e in product((-1, 1), repeat=p)}
    check(sum(weights.values()) == 1)
    for k in range(2, p + 1, 2):
        expected = sum(w * recurrence(p, sum(e), k) for e, w in weights.items())
        direct = sum(prod(g for g, used in zip(means, mask) if used)
                     for mask in product((0, 1), repeat=p) if sum(mask) == k)
        check(expected == factorial(k) * direct)
        moment = sum(w * sum(e)**k for e, w in weights.items())
        check(sum(means)**k <= moment <= 2**k*expected + (100*k*p)**(k//2))

# Translated averages and exact finite Haar telescoping with four directions.
points = list(product(range(2), repeat=4))


def flip(x, axis):
    return tuple(v ^ (j == axis) for j, v in enumerate(x))


def project(law, axis):
    return {x: (law[x] + law[flip(x, axis)]) / 2 for x in points}


def variation(x, y):
    return sum(abs(x[z] - y[z]) for z in points)


for _ in range(58):
    A = {x: F(rng.randrange(-12, 13), 19) for x in points}
    B = A
    total = 0
    for axis in range(4):
        step = project(B, axis)
        check(variation(B, step) <= variation(A, project(A, axis)))
        total += variation(A, project(A, axis))
        B = step
    check(variation(A, B) <= total)
    check(all(v == sum(A.values()) / 16 for v in B.values()))
    test = {x: F(rng.randrange(0, 24), 23) for x in points}
    original = test
    pieces = []
    for axis in range(4):
        new = project(test, axis)
        term = {x: test[x] - new[x] for x in points}
        check(all(v == 0 for v in project(term, axis).values()))
        check(max(map(abs, term.values())) <= 1)
        test = new
        pieces.append(term)
    check(all(sum(t[x] for t in pieces) == original[x] - sum(original.values()) / 16
              for x in points))

for V in range(3, 68):
    origins = rng.sample(range(V), rng.randrange(1, V))
    f = [F(rng.randrange(-11, 12), 11) for _ in range(V)]
    averages = [sum(f[(x + i) % V] for i in origins) / len(origins) for x in range(V)]
    check(sum(averages) == sum(f))
    for k in (2, 4, 8):
        check((sum(f)/V)**k <= sum(t**k for t in averages)/V)
    for r in (2, 4, 12):
        for b in (3, 9, 27):
            cb = F(b - 1, 2*b)
            check(cb**(r//2) >= F(1, 3)**(r//2))
            check(all(2**i <= 2**r * 3**(r//2) * cb**((r-i)//2)
                      for i in range(0, r+1, 2)))
check(1 - F(221, 220) == -2 * F(1, 440))
print(f"{passed} finite assertions passed")

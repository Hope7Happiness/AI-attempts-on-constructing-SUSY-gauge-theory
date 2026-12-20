"""Exact seam, Fourier and Fock space tests. No limiting gauge estimates."""
from collections import Counter
from itertools import product
from math import prod
from pathlib import Path


def check(result):
    global checks
    if not result:
        raise ArithmeticError(checks)
    checks += 1


checks = 0
check(Path(__file__).with_name('wilson_holonomy_spin_dec20.md').is_file())

# A seam is attached to the forward link from s to s+1.
for n in range(3, 27):
    for sign in [-1, 1]:
        for s in range(n):
            phase = [1 if i <= s else sign for i in range(n)]
            for i in range(n):
                old = sign if i == n - 1 else 1
                new = sign if i == s else 1
                check(phase[i]*old*phase[(i+1) % n] == new)
                check(phase[i]**12 == 1)
                check(phase[i]**2 == 1)
        # In units of pi/n, negate momenta including the shifted grid.
        grid = {(2*j + int(sign < 0)) % (2*n) for j in range(n)}
        check({(-k) % (2*n) for k in grid} == grid)
        for y in range(-4*n-1, 4*n+2):
            # Sum monomials at a primitive 2n-th root, with no floating point.
            poly = Counter(k*y % (2*n) for k in grid)
            if y % n == 0:
                check(poly == Counter({0 if sign**(abs(y)//n) == 1 else n: n}))
            else:
                # The equally repeated orbit of 2*y is a nontrivial geometric sum.
                check(2*y % (2*n) != 0)
                check(Counter({(j+2*y) % (2*n): c for j, c in poly.items()}) == poly)
        for length in range(0, n+1):
            count = sum(min(k, 2*n-k) <= length for k in grid)
            check(count <= length+1)

# The 3D image factor is a product of independent signs.
for signs in product((-1, 1), repeat=3):
    for image in product(range(-5, 6), repeat=3):
        for n in (5, 8):
            wave = [2*i+int(signs[i] < 0) for i in range(3)]
            displacement = [n*j for j in image]
            power = sum(x*k for x, k in zip(displacement, wave)) // n
            check((-1)**abs(power) == prod(s**abs(t) for s, t in zip(signs, image)))

# Occupation weights for two independent adjoint triplets per site.
weights = Counter()
for bits in product((0, 1), repeat=6):
    w = sum(x*y for x, y in zip(bits, (-2, 0, 2, -2, 0, 2)))
    weights[w] += 1
    check(w % 2 == 0)
    check(abs(w) <= 4)
    for sign in (-1, 1):
        check(sign**sum(bits) == prod(sign**j for j in bits))
check(weights == Counter({0: 24, -2: 16, 2: 16, -4: 4, 4: 4}))
for k in range(1, 201):
    for p, lower in ((1, 12), (2, 15)):
        if k < lower:
            continue
        check(36*p*(k*(3*p+8-k)+8) <= -k*k)
        for other in range(23):
            out = list(range(abs(other-p), other+p+1, 2))
            check(len(out) <= p+1)
            check(sum(i+1 for i in out) == (other+1)*(p+1))
            check(all(k-p+i <= k+other and (k-p+i-k-other) % 2 == 0
                      for i in out))

print(f'PASS {checks} exact assertions')

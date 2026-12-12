"""Finite tests of the field-dependent sampling and Schur variance."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import factorial

counts = Counter()


def check(name, pred):
    assert pred, name
    counts[name] += 1


def multiply(values):
    z = F(1)
    for v in values:
        z *= v
    return z


# Haar analogue on a cycle. Each test sees its own frozen center.
for n, length in [(2, 2), (3, 2), (3, 3)]:
    fields = list(product(range(4), repeat=n))
    centers = [(i, z) for i in range(n) for z in range(4)]

    def test(U, i, z):
        frozen = U[:i]+(z,)+U[i+1:]
        return F(2 + (sum((1+j)*q for j, q in enumerate(frozen)) % 3), 4)

    def raw(U, ij, pad):
        i, z = ij
        if (z-U[i]) % 4 == 2:
            return F(0)
        return (test(U, i, z)+pad)/3

    normalizer = {}
    for U in fields:
        for pad in [F(0), F(2, length)]:
            total = sum(raw(U, ij, pad) for ij in centers)
            normalizer[U, pad] = total
            check("ordered with repeats", sum(raw(U, ij, pad)/total
                                               for ij in centers)**length == 1)
            check("exact padding", total == normalizer[U, 0]+pad*n)
        for i, z in centers:
            check("Haar symmetry", ((z-U[i]) % 4 == 2) == ((U[i]-z) % 4 == 2))
            check("frozen reference", test(U, i, z) == test(U[:i]+(z,)+U[i+1:], i, z))
    for U in fields:
        pad = F(2, length)
        # It suffices to test all centers on a fixed ordered set of positions.
        for z in range(4):
            chosen = [(i, (U[i]+z+i % 2) % 4) for i in range(length)]
            old = multiply(raw(U, ij, 0)/normalizer[U, 0] for ij in chosen)
            if not old:
                continue
            for x in product(range(-1, 2), repeat=length):
                new = tuple((c+t) % 4 for (_, c), t in zip(chosen, x))+U[length:]
                shifted = multiply(raw(new, ij, pad)/normalizer[new, pad] for ij in chosen)
                check("weight comparison", old <= shifted*(1+F(6, length))**length)
                check("numerators", all(raw(U, ij, 0) <= raw(new, ij, pad)
                                        for ij in chosen))

for m in range(1, 5):
    grid = [-1, 0, 1]
    for bias in range(1, 6):
        law = {x: F(bias+1+x, 3*(bias+1)) for x in grid}
        def g(j, x):
            return (j+1)*x*x+(-1)**j*bias*x
        mean = [sum(law[x]*g(j, x) for x in grid) for j in range(m)]
        var = [sum(law[x]*(g(j, x)-mean[j])**2 for x in grid) for j in range(m)]
        for c in range(-7, 8):
            tot = sum(multiply(law[x] for x in X)*
                      (c+sum(g(j, x) for j, x in enumerate(X)))**2
                      for X in product(grid, repeat=m))
            check("center shift", tot == sum(var)+(c+sum(mean))**2)
            check("variance gain", tot >= sum(var) > 0)

for a, b, c in product(range(-5, 6), repeat=3):
    def f(x, y):
        return a+b*x+c*y+x*y+x**2-y**2
    vals = [f(x, y) for x, y in product([-1, 1], repeat=2)]
    check("mixed difference", vals[0]-vals[1]-vals[2]+vals[3] == 4)
    check("arbitrary constant", sum(v*v for v in vals) >= 4)
    check("singular cofactor", all((v*v/(F(1)+v*v))**2 ==
          F(v**4, (1+v*v)**2) for v in vals))

for n in range(1, 65):
    V = 2**(8*n)
    L = 2**n
    check("sparse pairs", F(L*L, V)*2**(4*n) == F(1, L**2))
    check("discard count", L*2**(4*n) <= V//L)
    check("active error", L**3 <= 2**(4*n))
    check("variance remainder", F(L, 2**(4*n)) <= F(1, L))
    # Compare (1+1/L)^L to the first few exponential coefficients.
    if n <= 7:
        check("normalized loss", (1+F(1, L))**L <= sum(F(1, factorial(j))
                                                       for j in range(L+1)) < 3)
print(dict(counts))
print("Total", sum(counts.values()))

"""Finite exact checks of the Wilson local energy and common sign argument."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


counts = Counter()


def test(kind, flag):
    if not flag:
        raise AssertionError(kind)
    counts[kind] += 1


def cover():
    # One coordinate of a lifted partition, all placements modulo one cell.
    for r in (51, 52, 89):
        for L in (4*r, 4*r+1, 7*r):
            for width in (r, r+1, 2*r):
                for start in range(L):
                    lo, hi = start-6, start+width+5
                    cells = list(range((lo-1)//L, hi//L+1))
                    test("number", 1 <= len(cells) <= 2)
                    cubes = []
                    for j in cells:
                        a, b = max(lo, j*L), min(hi, (j+1)*L)
                        c = min(a, (j+1)*L-3*r)
                        test("inside", j*L <= c <= a <= b <= c+3*r <= (j+1)*L)
                        cubes.append((c, c+3*r))
                    test("bonds", cubes[0][0] <= lo and hi <= cubes[-1][1] and
                         (len(cubes) == 1 or cubes[1][0] == cubes[0][1]))
    for axes in combinations(range(4), 2):
        for at in product((0, 1), repeat=4):
            multiplicity = prod(2 if j not in axes and at[j] else 1
                                for j in range(4))
            test("sharing", multiplicity <= 4)


def grid():
    # Compare the line telescoping bound cubed with its four summed variations.
    for seed in range(1, 21):
        h = {x: (seed*prod(i+1 for i in x)+sum(x)) % 7
             for x in product(range(3), repeat=4)}
        mass = sum(v**4 for v in h.values())
        variations = []
        for axis in range(4):
            total = 0
            energy = 0
            for y in product(range(3), repeat=3):
                line = [0]+[h[y[:axis]+(j,)+y[axis:]] for j in range(3)]+[0]
                v = sum(abs(a**3-b**3) for a, b in zip(line, line[1:]))
                test("telescope", v >= max(line)**3)
                total += v
                energy += sum((a-b)**2 for a, b in zip(line, line[1:]))
            test("cubic", total**2 <= 9*mass*energy)
            variations.append(total)
        test("four axes", mass**3 <= prod(variations))


def sign():
    for j in range(1, 501):
        b = F(j, 500)
        for u in (b/2, b):
            for s in (F(0), b/3, b/2):
                test("gap", (1-b+s)**2 <= 1-3*b/4 < 1-b/4 <= 1-(b+s+u)/10)
    for n in range(-40, 41):
        test("index", (-1)**((4*n)//2 % 2) == 1)
    for v in range(-100, 101):
        t = F(v, 100)
        test("chord", 30**2*4*(1-t*t) <= 7200*(1-t))


def costs():
    D = 6*4**4
    for N in (8, 16, 24, 80, 512):
        M = (N//4)**4
        test("exponent", N//4 % 2 == 0 and F(9*N**4, M) == 9*4**4)
        for j in (0, 1, M//2, M):
            test("holder", j*F(D, 2*D) == F(j, 2))
    for j in (1, 2, 4, 20, 75):
        for n in (51, 100, 1000):
            test("size", j*6*(3*n+1)**4 <= j*6*4**4*n**4)
            test("round", n**4 <= 16*(n-1)**4)


if __name__ == "__main__":
    cover()
    grid()
    sign()
    costs()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")

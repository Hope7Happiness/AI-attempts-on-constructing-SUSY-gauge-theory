"""Integer controls for the cylinder norm and its positive coefficients.

One fixed site with three colors in each chirality. The paired column
wedges need not be normalized since both sides are homogeneous. Test
the pressure at several fugacities and in mixtures with zero vacuum
coefficients. There is no thermodynamic-limit test here.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import factorial, prod
import json


def check(value, data):
    if not value:
        raise ValueError(data)


def parity(n):
    return 1 - 2*(n % 2)


def wedge(seed, rank):
    v = {0: 1}
    for k in range(rank):
        # Quaternion entries a+b*j. Order both slots of each column.
        col = []
        for i in range(6):
            a = (i*i+seed*k+i*k+seed+1) % 5-2+9*(i == k)
            b = (i*k*k+seed*i+k+seed) % 3-1
            col.extend((a, -b))
        for row in (col, [parity(i)*(-col[i ^ 1]) for i in range(12)]):
            z = Counter()
            for mask, coeff in v.items():
                for i, x in enumerate(row):
                    if x and not mask >> i & 1:
                        z[mask | 1 << i] += parity((mask >> i).bit_count())*x*coeff
            v = z
    return v


def slot_coeff(v, mask):
    # Act on the filled-plus bra from left to right.
    bra, sign = 63, 1
    for i in range(12):
        if mask >> i & 1:
            j = i ^ 1 if i < 6 else i
            check((bra >> j & 1) == (i < 6), ("occupancy", i, bra))
            if i < 6:
                sign *= parity(i)
            sign *= parity((bra & ((1 << j)-1)).bit_count())
            bra ^= 1 << j
    return sign*v.get(bra, 0)


def marked(v, plus, minus):
    # Apply the two color sums on the ket, including all ordered repetitions.
    for h in [1]*minus+[0]*plus:
        z = Counter()
        for mask, coeff in v.items():
            for k in range(3):
                pair = 3 << (6*h+2*k)
                if mask & pair == h*pair:
                    # The minus chirality cancels the sign of two removals.
                    z[mask ^ pair] += coeff
        v = z
    return v.get(63, 0)


def main():
    out = Counter()
    mixtures = [Counter() for _ in range(3)]
    for seed, rank in product(range(5), range(7)):
        v = wedge(seed, rank)
        norm, lines, coeff = Counter(), Counter(), Counter()
        for mask in range(4096):
            x = slot_coeff(v, mask)
            norm[mask.bit_count()] += x*x
            out["slot_sets"] += 1
            if all(mask >> (2*k) & 3 in (0, 3) for k in range(6)):
                i, j = (mask & 63).bit_count()//2, (mask >> 6).bit_count()//2
                y = parity(j)*x
                check(y >= 0, ("negative", seed, rank, mask, y))
                lines[i, j] += y
                coeff[i+j] += y
                out["line_sets"] += 1
        check(sum(coeff.values()) > 0, ("nonempty", seed, rank))
        out["zero_empty"] += coeff[0] == 0
        out["positive_empty"] += coeff[0] > 0
        for i, j in product(range(5), repeat=2):
            divisor = factorial(i)*factorial(j)
            actual = marked(v, i, j)
            check(actual == lines[i, j]*divisor, ("word", seed, rank, i, j))
            check(actual <= 6**(i+j)*sum(coeff.values()), ("bound", i, j))
            out["multiplicities"] += 1
            out["factorial_detected"] += actual != lines[i, j]
        for p in range(13):
            check(norm[p] == sum(coeff[q]*coeff[p-q] for q in range(7)),
                  ("square", seed, rank, p))
            out["norm_degrees"] += 1
        for q in range(7):
            for s, mix in enumerate(mixtures):
                mix[q] += (1+(seed+2*rank+s)**2)*coeff[q]
    grid = (Fraction(1, 9), Fraction(1, 2), Fraction(1), Fraction(3), Fraction(7))
    for mix in mixtures:
        check(mix[0] > 0, "vacuum")
        values = [sum(mix[q]*z**q for q in range(7))/mix[0] for z in grid]
        for i, j in product(range(len(grid)), repeat=2):
            if i < j:
                check(1 <= values[i] <= values[j] <= values[i]*(grid[j]/grid[i])**6,
                      ("slope", i, j))
                out["pressure_ratios"] += 1
    for marks in product(range(4), repeat=6):
        m = sum(marks)
        divisor = prod(factorial(x) for x in marks)
        check(divisor <= 6**m, ("divisor", marks))
        if m:
            for c in (1, 2, 5):
                check(divisor*c**m + 2*3**m <= (6*c+6)**m, ("returns", marks))
                out["returns"] += 1
    check(all(out.values()), out)
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()

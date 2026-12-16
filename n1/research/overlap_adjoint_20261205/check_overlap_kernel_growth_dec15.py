"""Exact scale, shifted-grid and tail checks for chiral sector growth."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod


checks = Counter()


def test(label, condition):
    if not condition:
        raise AssertionError(label)
    checks[label] += 1


def scales():
    for n in (32, 96, 288, 864):
        for d in (2, 4, 8, 12, 40, 80):
            for a in (0, F(1, 2*n*n), F(13, n*n), F(2, n), F(1, 5), F(1, 2)):
                trace = a*d
                b = 32*(d+n*n*trace)
                floor = isqrt(b.numerator//b.denominator)
                ceil = floor+int(floor*floor < b)
                test("round", (ceil-1)**2 < b <= ceil**2)
                l = min(n, ceil)
                side = (n+l-1)//l
                test("cube", 1 <= side <= F(2*n, l))
                if l == n:
                    test("saturated", side == 1 and 610887*3 < 2000000)
                else:
                    test("trace", 8*side**2*(trace+F(d, n*n)) <= 1)
                # Heat bound on a full cube. The two pieces are equal.
                cutoff = 4*side**2
                test("heat", cutoff+F(16*side**4, cutoff) == 8*side**2)
                for shift in (0, 1, 2, 5):
                    cells = Counter(((shift + l*x)//n) % l for x in range(n))
                    test("half open", len(cells) == l and max(cells.values()) == side)


def translated():
    # Unit scaled cell coordinate shifts of 1/n suffice for the exact average.
    for n in (8, 9, 12, 16):
        for l in range(2, n+1):
            for u, v in combinations(range(n), 2):
                diff = min(v-u, n+u-v)
                split = sum(((s+l*u)//n) % l != ((s+l*v)//n) % l
                            for s in range(n))
                test("arc", split == min(n, l*diff))
            for delta in product(range(3), repeat=4):
                same = prod(max(0, n-l*a) for a in delta)
                test("axes", n**4-same <= l*n**3*sum(delta))
                test("norm", sum(delta)**2 <= 4*sum(a*a for a in delta))


def tails():
    # Use lower thresholds 3^(-d) and 4^(-d) for the separation calculation.
    for d in (2, 4, 6):
        M = d*(d-1)//2
        for p in (3, 4):
            c = F(1, p**d)
            for l in (1, 5, 16, 97):
                # Event probability b, total probability at least c.
                # Even if the far part succeeds surely, b >= c/2.
                b = (c-c/2)/(1-c/2)
                test("probability", 0 < c/2 <= b <= c)
                for R in (1, 2, 7, 16, 96):
                    if l <= R:
                        continue
                    for r in (1, 2, 3):
                        m = 2*r*M
                        for h in (c/l, 2*c/l, F(1, R), F(2, R), F(4)):
                            for jump in (1, 2):
                                distances = [h]+[min(h*jump, 4)]*(M-1)
                                W = prod(z*z for z in distances)
                                test("power", W**r >= h**m)
                                test("tail", F(1, l**m) <= c**(-m) * W**r
                                     * min(1, (R*h)**(-m)))


if __name__ == "__main__":
    scales()
    translated()
    tails()
    print(dict(checks))
    print(sum(checks.values()), "exact checks passed")

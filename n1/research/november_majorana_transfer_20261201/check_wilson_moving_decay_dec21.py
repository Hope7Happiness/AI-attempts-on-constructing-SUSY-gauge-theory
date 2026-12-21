"""Exact finite checks for wilson_moving_decay_dec21.md."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

counts = Counter()


def check(test, ok):
    assert ok, (test, counts)
    counts[test] += 1


def tilt():
    # For 0 <= x <= 1, cosh(x)-1 <= x^2 and sinh(x) <= x+x^3.
    for j in range(1, 25):
        s = F(1, 2**(10+j))
        for r in range(1, 65):
            margin = s*r/64
            gap = s-margin/16
            omega, theta = s-margin/8, s-margin/4
            check("order", 0 < theta < omega < gap <= s)
            check("square", gap**2-omega**2 == margin*(2*s-3*margin/16)/16)
            check("tilt", (gap-omega**2)**2-(omega+omega**3)**2 > s*margin/32)
            check("edge", (omega-theta)*4096/margin == 512)
    e = F(1, 10**9)
    for v in (-F(4, 5)+3*e, F(1, 10)+e-(F(1, 5)-e), 1+e-F(8, 5),
              F(3, 2)+F(1, 100000)-F(8, 5), F(1, 4)+F(7, 10)-F(39, 40),
              8+2+2*e-11, 8-100+90, 4-100+94,
              4+1+F(1, 100000)-100, 11-94):
        check("powers", v < 0)


def path_charges():
    # Repeated visits, odd and even periods, two orientations of the lift.
    for n in (13, 14, 19, 20):
        for jumps in product((-4, -1, 0, 2, 4), repeat=5):
            end = sum(jumps)
            b = min(n, abs(end))
            if b == 0:
                continue
            sign = 1 if end > 0 else -1
            start, paid = 0, 0
            mass = Counter()
            selected = {}
            for delta in jumps:
                pos = start+sign*delta
                upto = min(b, max(paid, pos))
                check("length", 0 <= upto-paid <= abs(delta))
                if upto > paid:
                    for site in range(paid+1, upto+1):
                        check("lift", start < site <= pos)
                        check("unique", site % n not in selected)
                        selected[site % n] = start % n
                    mass[start % n] += upto-paid
                start, paid = pos, upto
            check("coverage", paid == b == len(selected))
            for cell in range(0, n, 3):
                # Starting sites in an interval of three. Four additional
                # displacements suffice even when this interval wraps.
                total = sum(mass[(cell+i) % n] for i in range(3))
                check("overlap", total <= 3+4)
                check("overlap", total == sum((x-cell) % n < 3 for x in selected.values()))
                check("bundle", 5*total <= 5*7)


def matchings():
    # For each unused coordinate there is only one possible slot.
    # Check an inhomogeneous nonnegative directed price matrix.
    for n in range(2, 16, 2):
        weights = [[(1+3*i+5*j+i*j) % 11 for j in range(n)] for i in range(n)]
        bound = max(map(sum, weights))

        @lru_cache(maxsize=None)
        def evaluate(mask):
            if mask == 0:
                return 1
            start = mask & -mask
            i = start.bit_length()-1
            rest = mask ^ start
            result = sum(weights[i][j]*evaluate(rest ^ (1 << j))
                         for j in range(n) if rest & (1 << j))
            check("matching", result <= bound**(mask.bit_count()//2))
            return result

        evaluate((1 << n)-1)


if __name__ == "__main__":
    tilt()
    path_charges()
    matchings()
    print(dict(counts))
    print(f"PASS {sum(counts.values())} exact assertions")

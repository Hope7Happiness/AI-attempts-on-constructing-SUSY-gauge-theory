"""Exact finite diagnostics for wilson_cell_seminorm_dec15.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod


counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def mm(a, b):
    return [(a[0]*b[0]+a[1]*b[2]), (a[0]*b[1]+a[1]*b[3]),
            (a[2]*b[0]+a[3]*b[2]), (a[2]*b[1]+a[3]*b[3])]


def power(a, n):
    b = [1, 0, 0, 1]
    for _ in range(n):
        b = mm(b, a)
    return b


def trace(a):
    return a[0]+a[3]


def chess():
    # Real slab matrices of either sign, with a unitary parity twist.
    mats = [[1, 2, -3, 4], [2, -1, 3, 1], [0, -3, 1, 0], [1, 0, 0, 1]]
    for n in (2, 4, 6):
        def repeated(a):
            return trace(power(mm([a[0], a[2], a[1], a[3]], a), n//2))

        costs = [repeated(a) for a in mats]
        for ids in product(range(len(mats)), repeat=n):
            b = [1, 0, 0, -1]
            for i in ids:
                b = mm(b, mats[i])
            test("twist", abs(trace(b))**n <= prod(costs[i] for i in ids))
        for a, b in product(mats, repeat=2):
            # Use lower bounds on the right. Identical summands give equality.
            val = repeated([u+v for u, v in zip(a, b)])
            if a == b:
                test("sum", val == 2**n*repeated(a))
                continue
            def lower(x):
                low, high = 0, 64*10**6
                while high-low > 1:
                    m = (low+high)//2
                    if m**n <= x*10**(6*n):
                        low = m
                    else:
                        high = m
                return F(low, 10**6)
            test("sum", val <= (lower(repeated(a))+lower(repeated(b)))**n)
        # Every local monomial contributes an I and a J list at a cut.
        for seed in range(43):
            I = [(3*i+seed) % 5 for i in range(n)]
            J = [(i+2*seed) % 4 for i in range(n)]
            inner = [(i*seed) % 7 for i in range(n)]
            retained = [n*(J[i]+inner[i]+I[(i+1) % n]) for i in range(n)]
            test("lists", sum(retained) == n*(sum(I)+sum(J)+sum(inner)))


def signs():
    # The matrix is positive semidefinite but its signed kernel has
    # negative entries. All-pass and all-fail copies use separate norms.
    for a in range(1, 20):
        for b in range(1, a+1):
            for c in range(-b, b+1):
                test("psd", a*a*b*b >= c*c)
                same = a*a+b*b+2*c
                test("all signs", (a-b)**2 <= same <= (a+b)**2)
                test("split", a*a <= same + 2*a*b)
    for k in range(1, 26):
        A, B = F(1)+F(1, 3**7), F(1, 3**12)
        expanded = sum(comb(k, j)*A**(k-j)*B**j for j in range(k+1))
        test("binary", expanded == (A+B)**k)


def rates():
    s = F(221, 220)
    test("small scale", 4*F(1, 8)-s < 0)
    test("large scale", 4*F(1, 2)-s == 1-F(1, 220))
    for a in (1, 11, 1000, 10000000000):
        D = 100*(a+100)
        test("majorant", a-F(D, 2)+4 < -40 and 4*a-D+4 < -40)
        test("loss", F(3, 4)*(D-1) > F(D, 2))
        for t in range(1, 21):
            test("holder", F(1, 2)+F(1, 4)+F(1, 4) == 1 and
                 2*t*D+F(t, 2) < 4*t*D)
    for k, j in product(range(1, 18), range(1, 9)):
        s0, bad = F(1, (k+1)**4), F(1, (k+1)**16)
        test("moment", sum(comb(j, i)*s0**(2*(j-i))*bad**i
                           for i in range(j+1)) == (s0*s0+bad)**j)


if __name__ == "__main__":
    chess()
    signs()
    rates()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")

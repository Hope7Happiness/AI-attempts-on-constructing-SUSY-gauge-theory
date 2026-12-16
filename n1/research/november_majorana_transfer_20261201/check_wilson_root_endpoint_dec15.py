"""Exact cutoff tests for the inverse square-root Wilson endpoint."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def levels():
    for B, R in ((2, 4), (3, 8), (7, 21), (11, 45), (2, 93)):
        for N in (11*R, 11*R+1, 12*R+3):
            # A level j B can use a start in [j B-B,j B-1].
            # Count intersecting start intervals in the cyclic projection.
            cover = [0]*(N+1)
            for y in range(N):
                left = max(y-4*R, 0)
                right = min(y+4*R, N-1)
                intervals = [(left, right)]
                if y-4*R < 0:
                    intervals.append((y-4*R+N, N-1))
                if y+4*R >= N:
                    intervals.append((0, y+4*R-N))
                cover[y] = sum(max(0, min(N//B-1, j//B)-i//B+1)
                               for i, j in intervals)
                test("projected", cover[y] <= 4+ceil(F(8*R, B)))
                if y in {0, 1, 4*R, N-4*R, N-1}:
                    actual = sum(any(min(abs(x-y), N-abs(x-y)) <= 4*R
                                     for x in range(level-B, level))
                                 for level in range(B, N+1, B))
                    test("interval", actual <= cover[y])
    for i in (3, 4, 1000, 10**9):
        sigma = F(1, 16*i)
        A = max(10**8, ceil(1000/sigma))
        test("ordinary", 3-F(3*A, 200000) < -100)
        test("selected", 3-5*sigma*A < -100)
        test("reinsert", 2+2*A-30*A < -100)
        test("rate", 1-8*sigma == 1-F(1, 2*i))
    for j in (1, 2, 3, 17):
        # Each extra internal join costs a power even if the endpoint is expanded.
        test("paths", -28*j+2 <= -26*j)


def reversal():
    for N in (6, 9, 12, 18):
        for ev, odd in [((2, 4), (1, 3)), ((3, 5), (1, 2)), ((2, 2), (1, 1))]:
            plus = sum(t**N for t in ev)
            minus = sum(t**N for t in odd)
            for seed in (1, 3, 7):
                direct, adj = [], []
                for i, j in product(range(2), repeat=2):
                    norm = ((seed*(i+2*j+1)) % 5)**2
                    a, b = ev[i], odd[j]
                    d = F(norm*a**N, plus)
                    r = F(norm*b**N, minus)
                    test("balance", F(minus, plus)*F(a, b)**N*r == d)
                    direct.append((F(a, b), d))
                    adj.append((F(b, a), r))
                for cut in (F(1, 2), F(2, 3), F(1), F(4, 3), F(2), F(4)):
                    weight = sum(w for t, w in direct if t <= cut)
                    reflected = sum(w/t**N for t, w in adj if t*cut >= 1)
                    test("inclusion", weight == F(minus, plus)*reflected)
                    test("cut_bound", weight <= F(minus, plus)*cut**N*sum(w for _, w in adj))
    for den in range(3, 25):
        x = F(1, den)
        for a in range(11):
            for b in range(a+1):
                thermal = 1-x*(10-a)/10
                periodic = 1-x*(10-b)/10
                p = (1-periodic/thermal)/2
                test("partition", 0 <= 2*p <= x/(1-x))
                test("ratio", p/(1-p) <= x/(2-3*x) <= x)


def products():
    for a, b, c, d, e, f in product(range(-2, 3), repeat=6):
        # Centered differences are specified in units (E_*+1/t) at fixed clock.
        for r in (F(1, 3), F(2, 7)):
            det = a*r*c-b*r*d
            numerator = r*e*r*d-r*f*r*c
            test("powers", abs(det)/r+abs(numerator)/r**2 <= 16)
    for k in range(1, 30):
        beta, g = k**8, F(2, k**4)
        test("mass", beta*g*g == 4 and g/2 == F(1, k**4))
        test("clock", k**4*F(21, 2*k**4) == F(21, 2))
        test("power", 4*F(1, 8) == F(1, 2))


if __name__ == "__main__":
    levels()
    reversal()
    products()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")

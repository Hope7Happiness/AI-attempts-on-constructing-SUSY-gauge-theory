"""Exact finite diagnostics for Wilson propagation and the physical clock."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, factorial, prod

counts = Counter()


def test(label, ok):
    if not ok:
        raise AssertionError(label)
    counts[label] += 1


def exponent(a, n, rows):
    # Upper entries of the skew matrix in the negative exponent.
    poly = {0: 1}
    for i, j in combinations(range(n), 2):
        term = (1 << i) | (1 << j)
        for mask, coeff in list(poly.items()):
            if mask & term:
                continue
            swaps = (mask >> i).bit_count()+(mask >> j).bit_count()
            key = mask | term
            poly[key] = poly.get(key, 0)-(-1)**swaps*a[i, j]*coeff
    for row in rows:
        out = {}
        for i, r in enumerate(row):
            for mask, v in poly.items():
                if mask & (1 << i):
                    continue
                key = mask | (1 << i)
                sign = (-1)**((mask >> i).bit_count())
                out[key] = out.get(key, 0)+sign*r*v
        poly = out
    return poly.get((1 << n)-1, 0)


def pairs():
    # Integer tests of polynomial identities in the entire shift coefficient.
    for n in (2, 4, 6):
        sites = tuple(range(n//2))
        base = {(i, j): (i*j+j-1) % 5-2 if j+1 < n else 0
                for i, j in combinations(range(n), 2)}
        test("kernel", exponent(base, n, []) == 0)
        r = list(range(1, n+1))
        s = [(-1)**i*(n-i) for i in range(n)]
        for z in (-4, 2, 5):
            q = [z+i for i in sites]

            def shift(kept):
                a = base.copy()
                for i in kept:
                    a[2*i, 2*i+1] += q[i]
                return a

            def insert(a, rows, active, sign):
                total = 0
                for bits in product((0, 1), repeat=len(active)):
                    used = [i for i, take in zip(active, bits) if take]
                    extra = [[int(j == 2*i+k) for j in range(n)]
                             for i in used for k in (0, 1)]
                    total += prod(sign*q[i] for i in used)*exponent(a, n, rows+extra)
                return total

            for rows in ([], [r], [r, r], [r, s], [s, r]):
                for bits in product((0, 1), repeat=len(sites)):
                    kept = [i for i in sites if bits[i]]
                    rest = [i for i in sites if not bits[i]]
                    expected = exponent(shift(kept), n, rows)
                    test("reinsert", insert(base, rows, kept, -1) == expected)
                    test("restore", insert(shift(sites), rows, rest, 1) == expected)
                    if rows == [r] or rows == [r, r]:
                        test("alternation", expected == 0)
    for j in range(1, 10):
        for k in range(1, j+1):
            test("mark", F(k, factorial(k)*factorial(j-k)) ==
                 F(1, factorial(k-1)*factorial(j-k)))
    for f in product((-1, 1), repeat=4):
        for winding in product(range(-2, 3), repeat=4):
            sign = prod(v**abs(j) for v, j in zip(f, winding))
            test("sign", (sign == -1) == (sum(j for v, j in zip(f, winding)
                                             if v == -1) % 2 == 1))


def lifts():
    # Allow backtracking and paths with many short lifted steps.
    for B in (2, 3):
        for walk in product((-B, -1, 0, 1, B), repeat=5):
            end = sum(walk)
            if end < 0 or abs(walk[-1]) == B:
                continue
            for earlier in ((), (1,), (0, 2), (0, 1, 2, 3)):
                Q = set(earlier) | {4}
                if any(abs(walk[i]) == B for i in Q):
                    continue
                for target in {end, max(end-1, 0), min(end, 2*B)}:
                    selected = set()
                    for level in range(B, target+1, B):
                        i = next(i for i in range(5) if sum(walk[:i+1]) >= level)
                        start = sum(walk[:i])
                        test("level", level-B <= start < level)
                        if i not in Q:
                            test("distinct", i not in selected)
                            selected.add(i)
                    left = sorted(set(range(5))-Q-selected)
                    selected.update(left[:2])
                    assigned = B*(len(earlier)+len(selected))+abs(walk[-1])
                    test("length", assigned >= target)
                    if len(left) > 2:
                        test("extra", assigned >= (target//B+1)*B)
    for B in (2, 5, 19):
        for N in range(11*B, 14*B):
            levels = range(B, N+1, B)
            for x in range(N):
                R = 2*B
                hits = [level for level in levels
                        if any(x-3*R <= level-j+t*N <= x+3*R
                               for t in (-1, 0, 1) for j in range(1, B+1))]
                test("overlap", len(hits) <= 2*(2+ceil(F(6*R, B))))


def estimates():
    for k in (3, 4, 17, 120, 10**8):
        xi = F(1, k)
        sigma, gamma = xi/16, F(1, 200000)
        tau = 1-8*sigma
        A = max(10**8, ceil(1000/sigma))
        test("loss", tau-(1-xi) == xi/2 and 1-2*sigma-tau == 6*sigma)
        test("selected", 3+A*(tau-1+3*sigma) == 3-5*sigma*A < -100)
        test("ordinary", 3+A*(gamma-F(1, 50000)) == 3-3*A*gamma < -100)
        test("ends", A+F(7, 2) < 2*A and 2*A-30*A+2 < -100)
        test("exponent", F(1, 2)-F(667, 2000) == F(333, 2000))
        test("log_power", F(1, 2)-F(11, 3) == -F(19, 6))
    for w in range(1, 9):
        for N in range(w*w+2, w*w+16):
            n, extra = divmod(N, w)
            bins = [range(i*w+min(i, extra), (i+1)*w+min(i+1, extra))
                    for i in range(n)]
            test("partition", sum(map(len, bins)) == N and extra < n)
            for i, j in product(range(n), repeat=2):
                if i == j:
                    continue
                a, b = sorted((i, j))
                d = min(bins[b][0]-bins[a][-1], N+bins[a][0]-bins[b][-1])
                test("box", d >= w*max(min(b-a, n-b+a)-1, 0))
    for k in range(3, 31):
        x = F(1, k)
        for i, j in product(range(11), repeat=2):
            if j > i:
                continue
            thermal, periodic = 1-x*(10-i)/10, 1-x*(10-j)/10
            p = (1-periodic/thermal)/2
            test("seams", 0 <= 2*p <= x/(1-x))
            test("parity", 1-p >= p*(2-3*x)/x >= p/x)
    for t in range(6, 51):
        for v in (F(0), F(1, t), F(1, 10), F(1, 2592)):
            test("derivative", 1-t*(v+F(1, t)) == -t*v <= 0)


if __name__ == "__main__":
    pairs()
    lifts()
    estimates()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")

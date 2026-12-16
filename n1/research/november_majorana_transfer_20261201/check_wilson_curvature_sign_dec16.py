"""Exact wall, support and sign checks for the reflected Wilson cell."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def one_axis():
    # Counts at closed endpoints, half-open interior allocation, and the
    # expanded row of any path difference, including a possible backtrack.
    for s in (8, 16, 32):
        for L in (32*s, 64*s):
            overlap = Counter()
            outputs = Counter()
            for cell in range(-1, 2):
                left, right = cell*L, (cell+1)*L
                for a in range(left, right, s):
                    lo, hi = max(a-4, left), min(a+s+3, right)
                    size = hi-lo+1
                    test('rectangle', s <= size <= 8*s)
                    overlap.update(range(lo, hi+1))
                    for x in range(a, a+s):
                        if left+4 <= x <= right-4:
                            test('paths', lo <= x-3 and x+3 <= hi)
                            outputs[x] += 1
            for x in range(L+1):
                test('multiplicity', 1 <= overlap[x] <= 4)
                test('assignment', outputs[x] == int(4 <= x <= L-4))
            for x in range(-3, 4):
                for v in range(x-3, x+4):
                    for w in range(v, min(v+1, x+3)+1):
                        cells = [i for i in (-1, 0) if i*L <= v <= w <= (i+1)*L]
                        test('whole', len(cells) in (1, 2))
                        for i in cells:
                            test('wall', min(v-i*L, (i+1)*L-w) <= 12)


def witness():
    for r in (51, 96, 171):
        for L in (8*r, 8*r+3):
            for x in range(L):
                p = x-6
                q = x+2*r-1+6
                cells = list(range((p-1)//L, q//L+1))
                test('two cells', len(cells) <= 2)
                intervals = []
                for i in cells:
                    a, b = max(p, i*L), min(q, (i+1)*L)
                    c = min(a, (i+1)*L-3*r)
                    test('witness', i*L <= c <= a <= b <= c+3*r <= (i+1)*L)
                    d = (2*i+1)*L-c-3*r
                    test('reverse', i*L <= d <= d+3*r <= (i+1)*L)
                    strip = max(0, min(c+3*r, i*L+12)-c+1)
                    strip += max(0, c+3*r-max(c, (i+1)*L-12)+1)
                    test('strip', strip <= 13)
                    intervals.append((c, c+3*r))
                test('containment', intervals[0][0] <= p and intervals[-1][1] >= q
                     and (len(cells) == 1 or intervals[0][1] == intervals[1][0]))


def reflection():
    # A coordinate reflection maps each whole elementary face into the
    # reflected cell even if the face is shared in both transverse axes.
    L = 8*51
    for axes in combinations(range(4), 2):
        for sign in product((0, 1), repeat=4):
            for offsets in product((0, 1, 2), repeat=4):
                ends = [(0, 1, L-int(i in axes))[offsets[i]] for i in range(4)]
                end = [L-ends[i]-int(i in axes) if sign[i] else ends[i]
                       for i in range(4)]
                test('inside', all(0 <= v <= L-int(i in axes)
                                   for i, v in enumerate(end)))
                a = sum(v in (0, L) for i, v in enumerate(ends) if i not in axes)
                b = sum(v in (0, L) for i, v in enumerate(end) if i not in axes)
                test('sharing', a == b and 2**a <= 4)
                test('involution', [L-v-int(i in axes) if sign[i] else v
                                    for i, v in enumerate(end)] == ends)


def signs():
    for i in range(1, 1001):
        b = F(i, 1000)
        test('mass', 1-F(1, 10)*(b+3*b/2) == 1-b/4)
        test('gap', (1-b/2)**2 <= 1-3*b/4 < 1-b/4)
    for V in (1, 2, 5, 32):
        for nu in range(-4*(3*V//2), 4*(3*V//2)+1, 4):
            n = 6*V+nu
            test('Pfaffian', (-1)**(n//2+3*V+6*V) == 1)
            test('complement', (12*V-n)//2 == 3*V-nu//2)


def exponents():
    a, h = F(1, 32), F(1, 12)
    for k in range(1, 65):
        e = F(k, 24*64)
        p = (F(1, 2)+e)/2
        test('scale', a < p and 4*a > h and 4*a-1 < -2*p)
        test('entropy', 4*p-4*a < 1 and 4*p-h <= 1)
        test('border', (4*p-h == 1) == (k == 64))
        test('walls', 3*p < 1)
    for i in range(1, 101):
        c = h*i/100
        test('kinetic', 4*c < F(1, 2))
        test('link error', 9*c-F(3, 2) <= 4*c-1)
        test('cross term', (F(7, 2)*c-1) <= 4*c-1)


if __name__ == '__main__':
    one_axis()
    witness()
    reflection()
    signs()
    exponents()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")

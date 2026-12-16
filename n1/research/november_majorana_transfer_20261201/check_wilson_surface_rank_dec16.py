"""Exact section, surface and cost checks for Wilson products, issue 270."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def det(x):
    if not x:
        return F(1)
    return sum((-1)**j*v*det([r[:j]+r[j+1:] for r in x[1:]])
               for j, v in enumerate(x[0]))


def sections():
    # Each section is polynomial of degree <= d-1 in x with rational
    # coefficients in y. Artificially poor conditioning in its presentation.
    X = [F(j, 3) for j in range(-2, 4)]
    Y = [F(j, 4) for j in range(-4, 2)]
    for d in range(1, 5):
        table = [[sum(((x*y)**i)/F(d*113**(i*i))
                      for i in range(d)) for y in Y] for x in X]
        rows = list(combinations(range(len(X)), d))
        cols = list(combinations(range(len(Y)), d))

        def minor(a, b):
            return det([[table[i][j] for j in b] for i in a])
        volume, a, b = max((abs(minor(i, j)), i, j)
                           for i, j in product(rows, cols))
        test('independent', volume > 0)
        for y in range(len(Y)):
            B = [minor(a, b[:i]+(y,)+b[i+1:])/minor(a, b) for i in range(d)]
            test('cramer', max(map(abs, B)) <= 1)
            for row in table:
                A = [row[j] for j in b]
                test('section', max(map(abs, A)) <= 1)
                test('identity', sum(t*u for t, u in zip(A, B)) == row[y])


def path(r, v, order):
    vertices = [r]
    p = list(r)
    for i in order:
        while p[i] != v[i]:
            p[i] += 1 if p[i] < v[i] else -1
            vertices.append(tuple(p))
    return vertices


def walls():
    dims = (3, 4, 3, 5)
    box = list(product(*(range(m) for m in dims)))
    for r, order in product((box[0], box[-1], (1, 2, 1, 3)),
                            ((0, 1, 2, 3), (3, 1, 2, 0))):
        paths = [path(r, v, order) for v in box]
        for i, n in enumerate(dims):
            # Site cut with slice on either side, or a bond cut.
            for k in range(1, n):
                def inside(v):
                    return (v[i] < k) == (r[i] < k)
                prefixes = set()
                for p in paths:
                    hits = [j for j in range(len(p)-1)
                            if inside(p[j]) != inside(p[j+1])]
                    test('one crossing', len(hits) == int(not inside(p[-1])))
                    if hits:
                        j = hits[0]
                        prefixes.add(tuple(p[:j+1]))
                        test('prefix', all(inside(v) for v in p[:j+1]))
                        test('suffix', not any(inside(v) for v in p[j+1:]))
                        test('layer', p[j][i] in (k, k-1))
                test('prefix count', len(prefixes) <= len(box)//n)
                test('surface', len([v for v in box if v[i] == k]) ==
                     len(box)//n)


def repetition():
    # Squaring a compressed entry and using its filter at repeated visits.
    # Exact separated powers with one set of recorded variables.
    from math import comb
    for a, b, x, y in product(range(-2, 3), repeat=4):
        for times in (1, 2, 4, 7):
            # One recorded linear statistic a and one boundary value b.
            left = (a*x+b*y)**(2*times)
            right = sum(comb(2*times, j)*(a**j*b**(2*times-j))
                        *(x**j*y**(2*times-j)) for j in range(2*times+1))
            test('power', left == right)


def counts_after_cuts():
    for s in (2**j for j in range(1, 13)):
        B = 4*(8*s+1)**4
        for cross in (0, s**3, (8*s+1)**3):
            for pieces in (0, 1, 2):
                test('intermediate', pieces*s*s+cross*F(s, B) <= 3*s*s)
                test('elementary', cross*F(s, B) <= s)
        for k in range(1, 65):
            # Expected logarithmic charge per piece on a circle of T sites.
            T = (8*s+1)*k
            test('later hit', F(8*s+1, T)*s**4 <= F(9*s*s*s**3, T))
            test('replacement', B*F(s, B) <= s*s)
            test('previous entries', B//s <= 4*9**4*s**3)
            test('overlap', len(range(-k*s, k*s+1, s)) == 2*k+1)
        for left in range(5):
            for right in range(5):
                test('fair', F(2*left+2*right, 2) == left+right)


if __name__ == "__main__":
    sections()
    walls()
    repetition()
    counts_after_cuts()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")

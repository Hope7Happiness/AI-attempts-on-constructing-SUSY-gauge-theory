"""Finite diagnostics for open Wilson paths with arbitrary linear rows."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import prod
from random import Random
import sympy as sp

count = 0


def check(value):
    global count
    assert value
    count += 1


@lru_cache(None)
def match(labels):
    if not labels:
        return (((), 1),)
    return tuple(((((labels[0], labels[j]),)+pairs), sign*(-1)**(j+1))
                 for j in range(1, len(labels))
                 for pairs, sign in match(labels[1:j]+labels[j+1:]))


def pf(M):
    return sum(sign*prod(M[i, j] for i, j in pairs)
               for pairs, sign in match(tuple(range(M.rows))))


def multiply(poly, terms):
    # Basis masks are increasing ordered monomials. Multiply on the right.
    result = {}
    for left, a in poly.items():
        for right, b in terms.items():
            if left & right:
                continue
            inversions = sum((left >> (i+1)).bit_count()
                             for i in range(right.bit_length()) if right & (1 << i))
            key = left | right
            result[key] = result.get(key, 0)+(-1)**inversions*a*b
    return result


def direct(A, rows):
    n = A.rows
    p = {0: 1}
    for i, j in combinations(range(n), 2):
        p = multiply(p, {0: 1, (1 << i) | (1 << j): -A[i, j]})
    for row in rows:
        p = multiply(p, {1 << i: x for i, x in enumerate(row)})
    return p.get((1 << n)-1, 0)


def only_open(pairs, ext):
    partner = {}
    for i, j in pairs:
        partner[i], partner[j] = j, i
    visited = set()
    for i in range(ext):
        if i in visited:
            continue
        j = partner[i]
        visited.add(i)
        while j >= ext:
            visited.update((j, j ^ 1))
            j = partner[j ^ 1]
        visited.add(j)
    return len(visited) == 2*len(pairs)


def shift(n, subset, values):
    K = sp.zeros(n)
    for p in subset:
        K[2*p, 2*p+1], K[2*p+1, 2*p] = values[p], -values[p]
    return K


# Substitute real integers for the entire shift coefficient i q.
# Polynomial identity, including an original kernel and repeated rows.
rng = Random(436)
for n, samples in ((4, 6), (6, 5), (8, 2)):
    allpairs = tuple(range(n//2))
    for seed in range(samples):
        base = sp.Matrix(n, n, lambda i, j: rng.randint(-2, 2))
        A = base-base.T
        if seed % 2 == 0:
            A[:, -1] = sp.zeros(n, 1)
            A[-1, :] = sp.zeros(1, n)
            check(A.det() == 0)
        values = [17+i for i in allpairs]
        full = A+shift(n, allpairs, values)
        G = full.inv()
        check(G.T == -G)
        check(pf(-A) == direct(A, []))
        for h in (1, 2):
            rows = [[rng.randint(-1, 1) for i in range(n)] for j in range(2*h)]
            for test in (rows, rows[::-1], [rows[0], rows[0]]+rows[2:]):
                total, fullsum = 0, 0
                for bits in product((0, 1), repeat=n//2):
                    S = tuple(i for i, z in enumerate(bits) if z)
                    coeff = prod(values[i] for i in S)
                    P = pf(-A-shift(n, S, values))
                    check(P == direct(A+shift(n, S, values), []))
                    R = sp.Matrix(test+[list(sp.eye(n).row(2*i+j))
                                       for i in S for j in (0, 1)])
                    H = R*G*R.T
                    entries = H.tolist()
                    op, all_terms = 0, 0
                    for pairs, sign in match(tuple(range(H.rows))):
                        value = sign*prod(entries[i][j] for i, j in pairs)
                        all_terms += value
                        if only_open(pairs, 2*h):
                            op += value
                    total += P*coeff*op
                    fullsum += pf(-full)*coeff*all_terms
                check(total == fullsum)
                check(total == direct(A, test))
                if test[0] == test[1]:
                    check(total == 0)

# Block-index distance for unequal final intervals and cyclic seams.
for w in range(1, 10):
    for n in range(w+3, w+15):
        for extra in range(min(w, 3)):
            period = n*w+extra
            boxes = [range(i*w+min(i, extra), (i+1)*w+min(i+1, extra)) for i in range(n)]
            check(sum(map(len, boxes)) == period)
            for i, X in enumerate(boxes):
                for j, Y in enumerate(boxes):
                    d = min(min(abs(x-y), period-abs(x-y)) for x in X for y in Y)
                    check(d >= max(0, min(abs(i-j), n-abs(i-j))-1)*w)
                    check(len(X)-1 <= w)

for i in range(3, 257):
    xi = F(1, i)
    check(1-8*(xi/16) == 1-xi/2 > 1-xi)
    check(F(1, 4) < F(221, 880))
    for nu in (-1, 1):
        for winding in range(-7, 8):
            check(nu**abs(winding) == (1 if winding % 2 == 0 else nu))
    check(F(1, i**5)*i**4 == F(1, i))
print(count, "exact assertions")

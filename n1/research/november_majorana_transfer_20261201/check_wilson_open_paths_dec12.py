"""Open paths on exact skew matrices, including singular unshifted inputs."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import prod
from random import Random
import sympy as sp

counts = Counter()
rng = Random(270538)


def ck(key, cond):
    if not cond:
        raise AssertionError(key)
    counts[key] += 1


def subsets(indices):
    for j in range(len(indices)+1):
        yield from combinations(indices, j)


@lru_cache(None)
def match(I):
    if not I:
        return [(1, ())]
    return [((-1)**(j+1)*c, ((I[0], I[j]),)+edges) for j in range(1, len(I))
            for c, edges in match(I[1:j]+I[j+1:])]


def sign(lst):
    return (-1)**sum(a > b for i, a in enumerate(lst) for b in lst[i+1:])


def coefficient(A, ext):
    if len(set(ext)) != len(ext):
        return 0
    left = tuple(i for i in range(A.rows) if i not in ext)
    return sign(ext+left)*sum(c*prod(-A[i, j] for i, j in pairs)
                              for c, pairs in match(left))


def all_open(h, S):
    # Label repeated physical coordinates by separate positions.
    x = tuple(range(h+2*len(S)))
    for c, edges in match(x):
        go = {u: v for i, j in edges for u, v in ((i, j), (j, i))}
        used = set()
        paths = []
        for u in range(h):
            if u in used:
                continue
            used.add(u)
            path = []
            while True:
                v = go[u]
                used.add(v)
                path.append((u, v))
                if v < h:
                    break
                u = v ^ 1
                used.add(u)
            paths.append(path)
        if len(used) == len(x):
            ck('path number', len(paths)*2 == h)
            ck('length', sum(map(len, paths)) == h//2+len(S))
            # Traversal sign, including the reversed entries.
            walk = sum(([i, j] for p in paths for i, j in p), [])
            flips = sum(i > j for p in paths for i, j in p)
            ck('open orientation', c == sign(walk)*(-1)**flips)
            yield c, edges


J = sp.Matrix([[0, 1], [-1, 0]])
for n in (1, 2, 3):
    labels = tuple(range(n))
    for case in range(5):
        v = sp.Matrix(2*n, 2*n, lambda i, j: rng.randint(-2, 2))
        A = v-v.T
        if case == 0:
            A = sp.zeros(2*n)
        if case == 1:
            A = sp.diag(sp.zeros(2), A[2:, 2:])
        shift = [sp.I*(2+7*i) for i in labels]
        B = A+sp.diag(*(c*J for c in shift))
        ck('auxiliary', B.det() != 0)
        G = B.inv()
        partial = {S: coefficient(A+sp.diag(*(shift[j]*J if j in S else sp.zeros(2)
                                                   for j in labels)), ()) for S in subsets(labels)}
        for h in range(0, min(4, 2*n)+2, 2):
            lists = list(combinations(range(2*n), h))
            if h:
                lists += [(0,)*h, tuple(reversed(lists[-1]))]
            for S in subsets(labels):
                pairs = tuple(2*j+d for j in S for d in range(2))
                # Sum open matchings formally as polynomials before
                # substituting the numeric auxiliary covariance.
                edges = list(all_open(h, S))
                if not S:
                    totals = [0 for _ in lists]
                for k, ext in enumerate(lists):
                    rows = ext+pairs
                    # Group equal monomials before the exact complex evaluation.
                    terms = Counter()
                    for c, match_edges in edges:
                        mono = []
                        for i, j in match_edges:
                            u, w = rows[i], rows[j]
                            if u == w:
                                c = 0
                                break
                            c *= 1 if u < w else -1
                            mono.append((min(u, w), max(u, w)))
                        if c:
                            terms[tuple(sorted(mono))] += c
                    val = sum(b*prod(G[i, j] for i, j in mono) for mono, b in terms.items() if b)
                    totals[k] += partial[S]*prod(shift[j] for j in S)*val
            for ext, val in zip(lists, totals):
                ck('full recovery', sp.expand(val-coefficient(A, ext)) == 0)
                if len(set(ext)) != len(ext):
                    ck('coincidence', sp.expand(val) == 0)
                if case == 0 and len(set(ext)) == 2*n:
                    ck('zero saturation', abs(sp.expand(val)) == 1)

for n in range(6, 30):
    for _ in range(130):
        s = rng.randrange(1, n//2)
        a, b = sorted(rng.choices(range(s+1), k=2))
        winding = rng.choice((-2, -1, 1, 2))
        z = b-a+n*winding
        ck('seam', abs(z) >= n-s)
        ck('shortest lift', min(abs(z%n), n-abs(z%n)) == b-a)
    ck('spatial sum', sum(F(1, 2)**min(x, n-x) for x in range(n)) <= 3)
for h, j in product(range(1, 15), range(2, 110)):
    t = F(1, j)
    ck('geometric tail', (1-t)**(-h)-1 <= h*2**(h+1)*t)
print(dict(counts))
print('Total', sum(counts.values()))

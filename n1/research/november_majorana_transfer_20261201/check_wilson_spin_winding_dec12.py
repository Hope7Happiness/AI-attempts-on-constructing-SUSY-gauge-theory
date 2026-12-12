"""Exact checks of the auxiliary Pfaffian and the marked-cycle formula."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import prod
from random import Random
import sympy as sp

counts = Counter()
rng = Random(270537)


def ck(key, cond):
    if not cond:
        raise AssertionError(key)
    counts[key] += 1


def pf(M, labels=None):
    if labels is None:
        labels = tuple(range(M.rows))
    if not labels:
        return sp.S.One
    return sp.expand(sum((-1)**(j+1)*M[labels[0], labels[j]]*pf(
        M, labels[1:j]+labels[j+1:]) for j in range(1, len(labels))
        if M[labels[0], labels[j]] != 0))


def subsets(D):
    for j in range(len(D)+1):
        yield from combinations(D, j)


def slots(D):
    return tuple(i for j in D for i in (2*j, 2*j+1))


@lru_cache(None)
def match(I):
    if not I:
        return [(1, ())]
    return [((-1)**(j+1)*c, ((I[0], I[j]),)+edges) for j in range(1, len(I))
            for c, edges in match(I[1:j]+I[j+1:])]


def components(edges):
    step = {k: (l, e) for e, (i, j) in enumerate(edges) for k, l in ((i, j), (j, i))}
    result = []
    remaining = set(step)
    while remaining:
        start = i = min(remaining)
        seq = []
        while True:
            j, e = step[i]
            remaining.difference_update((i, j))
            seq.append((i, j, e))
            i = j ^ 1
            if i == start:
                break
        result.append(seq)
    return result


def sign(edges):
    seq = sum((list(e) for e in edges), [])
    return (-1)**sum(j < i for k, i in enumerate(seq) for j in seq[k+1:])


J = sp.Matrix([[0, 1], [-1, 0]])
for n in range(1, 5):
    pairs = tuple(range(n))
    for test in range(8):
        # G0 = X+Y, G1 = X-Y. Y comprises terms that cross an odd seam.
        def skew():
            h = sp.Matrix(2*n, 2*n, lambda i, j: rng.randint(-2, 2))
            return h-h.T

        while True:
            X, Y = skew(), skew()
            G, G1 = X+Y, X-Y
            if G.det() != 0 and G1.det() != 0:
                break
        shift = [sp.I*rng.randint(1, 4) for _ in pairs]
        if test == 0:
            # Force singular input at both choices while preserving
            # the possibility of nonzero complementary Pfaffians.
            X = sp.diag(-J, X[2:, 2:])
            Y = sp.diag(sp.zeros(2), Y[2:, 2:])
            G, G1 = X+Y, X-Y
            if G.det() == 0 or G1.det() == 0:
                X, Y = sp.diag(*([-J]*n)), sp.zeros(2*n)
                G, G1 = X+Y, X-Y
            shift[0] = 1
        delta = sp.diag(*(x*J for x in shift))
        B, B1 = G.inv(), G1.inv()
        A, A1 = B-delta, B1-delta
        F, F1 = pf(-B), pf(-B1)
        if test == 0:
            ck('kernel', pf(-A) == pf(-A1) == 0)
            ck('saturated', pf(-A, slots(pairs[1:])) != 0)
        partial = {}
        for S in subsets(pairs):
            restored = tuple(j for j in pairs if j not in S)
            ds = sp.diag(*(shift[j]*J if j in S else sp.zeros(2) for j in pairs))
            partial[S] = pf(-A-ds)
            rhs = sum(prod(shift[p] for p in D)*pf(G, slots(D)) for D in subsets(restored))
            ck('restoration', sp.expand(F*rhs-partial[S]) == 0)
            alt = sum(prod(-shift[p] for p in D)*pf(
                -A, slots([p for p in pairs if p not in D])) for D in subsets(S))
            ck('partial insertion', sp.expand(partial[S]-alt) == 0)

        # Compute the disjoint marked collection sum from its exact
        # matchings, with every edge expansion performed explicitly.
        total = 0
        for S in subsets(pairs):
            subtotal = 0
            for c, edges in match(slots(S)):
                comps = components(edges)
                ck('pair order', c == sign(edges) == prod(
                    sign([edges[e] for _, _, e in walk]) for walk in comps))
                for bits in product((0, 1), repeat=len(edges)):
                    weight = c*prod(int((X, Y)[bit][i, j]) for (i, j), bit in zip(edges, bits))
                    gain = 1
                    for walk in comps:
                        lifts = [(j//2-i//2)+n*bits[e]*(1 if i < j else -1)
                                 for i, j, e in walk]
                        winding = sum(lifts)//n
                        ck('closed', sum(lifts) == winding*n)
                        ck('winding', winding % 2 == sum(bits[e] for _, _, e in walk) % 2)
                        ck('distance', sum(abs(x) for x in lifts) >= n*abs(winding))
                        gain *= (-1)**(winding % 2)-1
                    subtotal += gain*weight
            total += subtotal*prod(shift[p] for p in S)*partial[S]
        ck('marked identity', sp.expand(F*pf(-A1)-F1*total) == 0)

# Exact determinant logarithmic derivative and common high-t orientation.
z = sp.Symbol('t')
for n in (1, 2, 3):
    K = sp.diag(*([J]*n))
    for _ in range(6):
        T = sp.Matrix(2*n, 2*n, lambda i, j: rng.randrange(-5, 6))
        B = T-T.T+sp.I*z*K
        P = pf(-B)
        ck('leading phase', sp.Poly(P, z).LC() == (-sp.I)**n)
        for value in range(1, 6):
            H = B.subs(z, value)
            if H.det() == 0:
                continue
            log = (H.inv()*sp.I*K).trace()/2
            ck('phase derivative', sp.expand(sp.diff(P, z).subs(z, value)-P.subs(z, value)*log) == 0)
print(dict(counts))
print('Total', sum(counts.values()))

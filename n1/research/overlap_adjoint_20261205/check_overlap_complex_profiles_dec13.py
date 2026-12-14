"""Exact doubled Berezin checks with complex pair masses and singular fields."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import prod

counts = Counter()


def check(label, ok):
    if not ok:
        raise ArithmeticError(label)
    counts[label] += 1


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def mul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def scale(a, r):
    return r*a[0], r*a[1]


def times(values):
    z = (1, 0)
    for x in values:
        z = mul(z, x)
    return z


def sets(seq):
    for h in range(len(seq)+1):
        yield from combinations(seq, h)


def pfaffians(A):
    @cache
    def pf(seq):
        if not seq:
            return 1, 0
        u = seq[-1]
        items = seq[:-1]
        z = (0, 0)
        for j, i in enumerate(items):
            if A[i][u] != (0, 0):
                term = mul(A[i][u], pf(items[:j]+items[j+1:]))
                z = add(z, scale(term, (-1)**j))
        return z
    return pf


def tr(A):
    return list(zip(*A, strict=True))


def mm(A, B):
    return [[sum(a*b for a, b in zip(r, c, strict=True)) for c in tr(B)]
            for r in A]


pairs = range(4)
slots = range(8)
subsets = list(sets(pairs))
tags = [J for J in sets(slots) if len(J) % 2 == 0]


def half_overlap(spectrum, flip):
    # Real signed rotation in each chirality, two spin slots per line.
    U = [[F(3, 5), F(4, 5)], [F(-4, 5), F(3, 5)]]
    V = [[F(5, 13), F(12, 13)], [F(-12, 13), F(5, 13)]]
    W = [[(V if (i < 2) == flip else U)[i % 2][j % 2] if i//2 == j//2
          else 0 for j in pairs] for i in pairs]
    D = [[0]*4 for _ in pairs]
    for i, t in enumerate(spectrum):
        if t is None:
            continue
        x = F(1, 1+t*t)
        D[i][i] = D[i+2][i+2] = x
        D[i][i+2], D[i+2][i] = -t*x, t*x
    D = mm(mm(W, D), tr(W))
    square = mm(tr(D), D)
    for i, j in product(pairs, repeat=2):
        check('circle', D[i][j]+D[j][i] == 2*square[i][j])
        check('chirality', D[i][j] == D[j][i]*(-1)**(i//2+j//2))
    return D


def read(D, masses):
    # Order: lambda[8], chi[8], independent odd tags[8].
    # C has opposite signs in opposite chiralities. Pf(-C)=1.
    A = [[(0, 0)]*24 for _ in range(24)]
    for i, j in product(slots, repeat=2):
        a, b = i//2, j//2
        sign = (-1)**(a//2+i % 2)*int(i % 2 != j % 2)
        A[i][j] = (sign*D[a][b], 0)
        A[i+8][j+8] = (-sign*int(a == b), 0)
        if a == b:
            for p, q in product((0, 8), repeat=2):
                A[i+p][j+q] = add(A[i+p][j+q], scale(masses[a], sign))
    for i, offset in product(slots, (0, 8)):
        A[16+i][offset+i] = (1, 0)
        A[offset+i][16+i] = (-1, 0)
    check('skew', all(A[i][j] == scale(A[j][i], -1)
                      for i, j in product(range(24), repeat=2)))
    pf = pfaffians(A)
    out = {J: pf(tuple(range(16))+tuple(i+16 for i in J)) for J in tags}
    pf.cache_clear()
    return out


def coefficient(zero, L, J):
    H = tuple(j for i in L for j in (2*i, 2*i+1))
    if set(H).intersection(J):
        return 0
    sign = (-1)**(len(L)+sum(i//2 for i in L)+sum(a > b for a in H for b in J))
    return sign*zero[tuple(sorted(H+J))][0]


for spec, flip in product(((0, 1), (1, 3), (None, 2), (None, None)), (False, True)):
    D = half_overlap(spec, flip)
    zero = read(D, [(0, 0)]*4)
    raw = {(L, J): coefficient(zero, L, J) for L, J in product(subsets, tags)}
    P = {L: raw[L, ()] for L in subsets}
    check('saturation', P[()] == prod(F(1, 1+t*t) if t is not None else 0 for t in spec))
    check('saturation', abs(zero[tuple(slots)][0]) == prod(
        F(t*t, 1+t*t) if t is not None else 1 for t in spec))
    for L in subsets:
        check('mass', P[L] >= 0 and (not len(L) % 2 or not P[L]))
    for phase in (((1, 1), (-1, 0), (0, -2), (3, -1)),
                  ((0, 0), (-2, 1), (4, 0), (0, 1)), ((1, 0),)*4):
        actual = read(D, phase)
        for J in tags:
            value = (0, 0)
            for L in subsets:
                value = add(value, scale(times(phase[i] for i in L), raw[L, J]))
            check('complex', value == actual[J])
    for R in ((1, 1, 1, 1), (0, 3, 2, 0), (7, 1, 2, 3), (1, 0, 0, 2)):
        mass = F(1, 5)
        prev = higher = 0
        for L in subsets:
            c = [0]*5
            for T in subsets:
                if set(L) <= set(T):
                    c[len(T)-len(L)] += P[T]*prod(mass*R[i] for i in T if i not in L)
            for h in range(5):
                norm2 = sum(raw[L, J]**2*prod(mass*R[j//2] for j in J)
                            for J in tags if len(J) == 2*h)
                check('exterior', norm2 == sum(c[j]*c[2*h-j] for j in range(5)
                                                if 0 <= 2*h-j <= 4))
            check('tail', 2*c[0]*c[4] <= c[2]**2)
            check('tail', sum(c)**2-c[0]**2-c[1]**2-2*c[0]*c[2] <= 2*sum(c[1:])**2)
            prev += mass**len(L)*c[2]/F(1+len(L))
            if len(L) >= 2:
                higher += P[L]*mass**len(L)*sum(R[i]*R[j]
                                                for i, j in combinations(L, 2))/(len(L)-1)
        check('recount', prev == higher)
        check('recount', 2*prev <= sum(P[T]*mass**len(T)*sum(R[i]**2 for i in T)
                                       for T in subsets))


# Calibrated integer mixtures with exact mean total degree one.
for n, seed in product(range(1, 6), range(15)):
    samples = Counter()
    for i in range(12):
        A = [((j+1)*seed+i*i+3*j) % 7 for j in range(n)]
        off = (sum(A) % 2)+2*(i % 3)
        if sum(A)+off:
            for j in range(n):
                samples[tuple(A[j:]+A[:j]), off] += i+1
    vacuum = ((0,)*n, 0)
    samples[vacuum] = sum(w*(sum(A)+b-1) for (A, b), w in samples.items())
    total = sum(samples.values())
    share = sum(w*A[0] for (A, b), w in samples.items())
    check('mean', total == sum(w*(sum(A)+b) for (A, b), w in samples.items()))
    check('mean', total <= 2*samples[vacuum] and n*share <= total)
    for k, u in product(range(1, n+1), range(7)):
        R = [1+(u+j*seed) % 4 if j < k else 0 for j in range(n)]
        cost = prod(t**6 for t in R[:k])
        diff = inc = 0
        for (A, b), w in samples.items():
            diff += w*(prod((1+t)**a for t, a in zip(R, A, strict=True))-1)
            if not b and sum(A):
                inc += w*prod(t**a for t, a in zip(R, A, strict=True))
                if not sum(A[k:]):
                    check('monomial', 6*(prod(t**a for t, a in zip(R, A, strict=True))-1)
                          <= sum(a*(t**6-1)*prod(x**6 for x in R[:j])
                                 for j, (t, a) in enumerate(zip(R[:k], A[:k], strict=True))))
        check('variation', 6*diff <= share*(prod((1+t)**6 for t in R)-1))
        check('zero', 6*inc <= share*(3*k+cost-1))

print('Overlap complex profiles:', sum(counts.values()), 'exact checks passed')

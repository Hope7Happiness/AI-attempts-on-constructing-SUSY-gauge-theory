"""Exact diagnostics for overlap_degree_phase_dec13.md.

OpenAI Codex GPT-6 /root under Li Botao. Direct exterior multiplication
at a positive paired matrix and arbitrary complex skew tangent.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


def square(x):
    return x[0]**2+x[1]**2


for n, k in product(range(1, 9), range(7)):
    d = [1+(i*k+i*i)%5 for i in range(n)]
    w = [t*t for t in d]
    B = {(i, j): ((k*i+3*j)%5-2, (i*i+k*j)%7-3)
         for i, j in combinations(range(2*n), 2)}
    hs = 2*sum(map(square, B.values()))
    b = [B[2*i, 2*i+1] for i in range(n)]
    vec = {0: 1}
    for i, t in enumerate(d):
        vec.update({bits | (3 << (2*i)): v*t for bits, v in vec.items()})
    der = {}
    for bits, v in vec.items():
        for (i, j), (x, y) in B.items():
            mask = (1 << i) | (1 << j)
            if bits & mask:
                continue
            mult = v*(-1)**((bits >> i).bit_count()+(bits >> j).bit_count())
            u, z = der.get(bits | mask, (0, 0))
            der[bits | mask] = u+mult*x, z+mult*y
    for m in range(n+1):
        refs = [(set(S), prod(w[i] for i in S)) for S in combinations(range(n), m)]
        V = {a: v for a, v in vec.items() if a.bit_count() == 2*m}
        D = {a: v for a, v in der.items() if a.bit_count() == 2*m}
        mass = sum(v*v for v in V.values())
        check(mass == sum(t for S, t in refs))
        para = [sum(v*D.get(a, (0, 0))[l] for a, v in V.items()) for l in range(2)]
        tangent = Q(sum(map(square, D.values())), mass)-Q(square(para), mass**2)
        var = 0
        budget = 0
        for l in range(2):
            v = [Q(t[l], s) for t, s in zip(b, d)]
            mu = sum(t*sum(v[i] for i in S) for S, t in refs)/Q(mass)
            check(mu == Q(para[l], mass))
            var += sum(t*(sum(v[i] for i in S)-mu)**2 for S, t in refs)/mass
            budget += sum(t*sum(v[i]**2 for i in S) for S, t in refs)/Q(mass)
        check(0 <= var <= budget)
        cross = 0
        for i in range(n):
            p = Q(sum(t for S, t in refs if i in S), mass*w[i])
            check(p <= Q(m, n))
            for j in range(i+1, n):
                q = Q(sum(t for S, t in refs if i in S and j not in S), mass*w[i])
                check(q <= p)
                cross += q*sum(square(B[2*i+t, 2*j+l]) for t, l in product(range(2), repeat=2))
        check(tangent == var+cross)
        check(2*n*tangent <= m*hs)
        if m == 0 or m == n:
            check(tangent == 0)
        if m == 1 and max(d) == 1:
            check(tangent == Q(hs, 2*n)-Q(square(para), n*n))

print(f"Overlap degree phase: {checks} exact checks passed")

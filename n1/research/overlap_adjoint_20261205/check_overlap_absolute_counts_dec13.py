"""Absolute terminal marks. Li Botao and OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from math import comb
from itertools import product

checks = 0


def check(value):
    global checks
    if not value:
        raise AssertionError(checks)
    checks += 1

from itertools import combinations


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def norm(weights):
    return [F(x, sum(weights)) for x in weights]


# Quartets with and without a compulsory exact zero.
for v in product([F(0), F(1, 3), F(2, 3), F(1)], repeat=4):
    for j in range(1, 5):
        sets = list(combinations(range(4), j))
        weights = []
        for a in sets:
            value = F(1)
            for i in range(4):
                value *= (1-v[i]) if i in a else v[i]
            weights.append(value)
        if not sum(weights):
            continue
        p = norm(weights)
        prob = [sum(x for x, a in zip(p, sets) if i in a) for i in range(4)]
        check(sum(prob) == j and min(prob) >= 0 and max(prob) <= 1)
        eig = [F((7*i+3) % 19, 19) for i in range(16)]
        incl = [x for x in prob for _ in range(4)]
        mean = 2*j*dot([x/(4*j) for x in incl], eig)
        check(2*mean == dot(incl, eig))
        check(2*mean <= sum(sorted(eig, reverse=True)[:4*j]))

for R in [2, 4, 8]:
    for a in range(R+1):
        for l in range(1, R+1):
            check(R*comb(a, l) <= a*comb(R, l))
        for y in [1, F(5, 4), 2, 5]:
            check(R*(y**a-1) <= a*(y**R-1))

# Exact count mixtures and tilts, testing the right endpoint of each ray.
for R in [2, 4, 6]:
    counts = [(a, s-a) for s in range(0, 14, 2) for a in range(min(R, s)+1)]
    A = [a for a, b in counts]
    S = [a+b for a, b in counts]
    weights = [F((a+2*b+1)**2, 3**(a+b)) for a, b in counts]
    for K in [3, 5, 8, 10]:
        cap = max(dot(norm([w*(n == s) for w, n in zip(weights, S)]), A)
                  for s in range(2, K+1, 2))
        for t in [F(1, 9), F(1, 3), F(1, 2), F(1)]:
            p = norm([w*t**n for w, n in zip(weights, S)])
            tail = dot(p, [s > K for s in S])
            check(tail <= sum(weights)*t**(K+1)/weights[0])
            e = cap*dot(p, [0 < s <= K for s in S])+R*tail
            check(dot(p, A) <= e)
            for l in range(1, R+1):
                check(R*dot(p, [comb(a, l) for a in A]) <= comb(R, l)*e)
            for y in [1, F(7, 4), F(4)]:
                Y = [y**a for a in A]
                tilted = norm([v*x for v, x in zip(p, Y)])
                check(dot(tilted, A) <= y**R*e)
                check(R*(dot(p, Y)-1) <= (y**R-1)*e)
                check(R*sum(abs(x-z) for x, z in zip(p, tilted)) <= 2*(y**R-1)*e)
                check((K+1)*dot(tilted, [s > K for s in S]) <= dot(tilted, S))
                check(dot(tilted, A) <= y**R*cap*(1-tilted[0])+R*dot(tilted, [s > K for s in S]))

# At u=1/3 choose the zero-count coefficient so that E S = 1.
for j in range(1, 20):
    u = F(1, 3)
    bulk = [F(i+1, i)*u**(2*i) for i in range(1, j+1)]
    vacuum = sum((2*i-1)*w for i, w in enumerate(bulk, 1))
    check(sum(bulk) <= vacuum)
    check(sum(2*i*w for i, w in enumerate(bulk, 1)) == vacuum+sum(bulk))
    for z in [F(0), F(1, 9), F(2, 3), F(1)]:
        check(sum(w*z**(2*i) for i, w in enumerate(bulk, 1)) <= z**2*vacuum)
print("Overlap absolute counts:", checks, "exact checks")

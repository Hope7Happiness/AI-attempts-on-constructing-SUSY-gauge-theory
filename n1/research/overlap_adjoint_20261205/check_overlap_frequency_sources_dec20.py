"""Issue #305. Exact finite tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from math import prod, comb
from itertools import combinations_with_replacement

hits = Counter()


def tick(label, condition):
    if not condition:
        raise AssertionError(label)
    hits[label] += 1


def lift(v, m):
    return m**2+(1-m**2)*v**2


for vals in combinations_with_replacement([Q(0), Q(1, 8), Q(2, 7), Q(1)], 5):
    for m in [Q(0), Q(1, 7), Q(1, 2), Q(1)]:
        for floor in (Q(1, 17), Q(1, 4), Q(2, 3)):
            lo = [lift(v, m) for v in vals]
            hi = [lift(v, max(m, floor)) for v in vals]
            for r in range(6):
                p = prod(lo[r:])
                tick('ordered lifting', prod(lo) <= p and p*floor**(2*r) <= prod(hi))
                if vals[0] == 0 and m == 0 and r >= 1:
                    tick('zero deletion', (p != 0) == (sum(v == 0 for v in vals) <= r))
for b in [3**i for i in range(1, 22)]:
    n = 32*b
    v, area = n**4, n**3
    c = Q(b-1, 2*b)
    shift = 1/(b*c)
    tick('shift', shift/(1+shift) == Q(2, b+1))
    tick('zeroth coefficient', c*(1+shift) == Q(b+1, 2*b))
    tick('endpoint', area**4 == v**3)
    tick('rank floor', 12*32**4 <= 12*v)
    for k in range(12):
        raw = sum(comb(2*k, a)*c**(a//2)*Q(1, b**(k-a//2))
                  for a in range(0, 2*k+1, 2))
        tick('complete noise subsets', raw <= 2**(2*k))
    for r in (1, 2, 4, 12*32**4, v, 12*v):
        h = 1+(2+v//r).bit_length()
        t2 = max(1, Q(v*h, r))
        tick('small mass term', (v*h)**2/t2 <= v*r*h)
        tick('deletion term', r**2*t2 <= 12*v*r*h)
for j in range(1, 90):
    # The endpoint layer formula is rational for cube thresholds.
    vals = [0, 1, 2, j//2, j, j+1, 2*j+1]
    expected = sum(v**4 for v in vals)
    total = sum(((h+1)**4-h**4)*sum(v > h for v in vals)
                for h in range(max(vals)))
    tick('layer formula', total == expected)
    for u in (2, 4, j+2, 2*j+3):
        tick('clipped tail', u*sum(z**3 > u for z in vals)
             <= sum(max(2*z**3-u, 0) for z in vals))
    tick('geometric integral', sum(Q(1+i, 4**i) for i in range(j)) < Q(16, 9))
print(dict(hits))
print("PASS", sum(hits.values()))

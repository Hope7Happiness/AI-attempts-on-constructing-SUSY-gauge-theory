"""Issue #305. Exact finite tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod

hits = Counter()


def tick(label, condition):
    if not condition:
        raise AssertionError(label)
    hits[label] += 1


def intervals(n, k, d):
    m = n-k
    comp = [m] if m <= n//2 else [m//2, m-m//2]
    old = [k]+comp
    new = [d, k-2*d, d] if k >= 2*d+2 else [k]
    after = new+comp
    tick('complement size', len(after) <= 5 and len(old) <= 3)
    tick('allowed pieces', all(2 <= j <= n//2 for j in after+old))
    tick('total degree', sum(old) == sum(after) == n)
    tick('Majorana power', -12*sum(new)+12*k == 0)
    if n < 40:
        def weight(j):
            return Q(j+1, (j+2)**2)
        vac = Q(2, n+4)
        prev = prod(map(weight, old))/vac
        now = prod(map(weight, after))/vac
        tick('determinant quotient', (now/prev)**2 ==
             prod(weight(u)**2 for u in new)/weight(k)**2)


def normalized(q):
    # Independent internal choices, non-product crossing weight and a vacuum factor.
    g = Q(1, 5)
    w = [Q(1, 3), Q(1, 2), Q(2, 7)]
    p = [Q(1, 2), Q(1, 7), Q(2, 3)]
    damp = [Q(3, 7), Q(1, 5), Q(1, 6)]
    js = g*sum(u*v*t for u, v, t in zip(w, p, damp))
    z, lhs, raw = 0, 0, 0
    for slots in product(range(3), repeat=q):
        crossing = prod(g*Q(1+i+j, 5) for i, j in zip(slots, slots[1:]+slots[:1]))
        gauge = crossing*prod(w[j] for j in slots)
        pf = Q(1, 2+sum((i+1)*s for i, s in enumerate(slots)))
        term = gauge*pf
        z += term
        lifted = prod(p[j]*damp[j] for j in slots)
        lhs += term*lifted/pf
        raw += gauge*lifted
    tick('exact cancellation', lhs/z == raw/z)
    tick('upper integral', lhs/z <= js**q/z)


for period in range(4, 178, 2):
    for k in range(2, period//2+1):
        for d in {2, k//2+2, 3, max(2, k//3)}:
            intervals(period, k, d)
    for base in range(2, period+1):
        copies = (period-2)//base
        rem = period-copies*base
        tick('subadditive remainder', 2 <= rem <= base+1)
        tick('normalization division', Q(copies*base, period)+Q(rem, period) == 1)
for q in (2, 3, 4, 5, 6):
    normalized(q)
for r in range(1, 85):
    tick('doubling series', sum(Q(1, 2**i) for i in range(1, r+1)) == 1-Q(1, 2**r))
    # On the two parity classes of dyadic powers, sqrt(d) progresses by factor 2.
    for start in (2, 4):
        scale = start*4**r
        grow = sum(Q(2**j, 2**r) for j in range(r+1))
        drop = sum(Q(2**j, 2**r)*Q(scale, start*4**j)
                   for j in range(r+1, 2*r+1))
        tick('growing part', grow == 2-Q(1, 2**r))
        tick('decreasing part', drop == 1-Q(1, 2**r))
for c in range(1, 35):
    tick('absolute bound', all(h*h > c*c*(1+h)
         for h in range(2*c*c+1, 2*c*c+75)))
print(dict(hits))
print("PASS", sum(hits.values()))

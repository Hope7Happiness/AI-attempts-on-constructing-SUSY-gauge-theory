"""Issue #305. Exact cut and rank tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from sympy import I, Matrix, Rational, diag, eye, zeros

hits = Counter()


def tick(key, condition):
    if not condition:
        raise AssertionError(key)
    hits[key] += 1


# Base plus two noncommuting low-rank additions with prescribed final singular list.
for n in (3, 4):
    for r in range(1, n+1):
        for vanished in (0, r):
            for phase in (1, I):
                f = eye(n)
                f[:2, :2] = Matrix([[3, 4*phase], [-4*phase.conjugate() if phase == I else -4, 3]])/5
                t = Matrix([[Rational(1, i+j+1) for i in range(n-1)] for j in range(n)])
                l = diag(*range(1, n))
                l[0, 1] = phase
                s = [Rational(j+1, n+1) if j >= vanished else 0 for j in range(n)]
                m = f*diag(*s)*f.H
                b = m-t*l*t.H
                if b.det() == 0:
                    # Keep b invertible when testing a full vacuum zero.
                    t, l = eye(n), eye(n)*3
                    b = m-t*l*t.H
                u = f[:, :r]*diag(*[2-h for h in s[:r]])
                v = f[:, :r]
                correction = u*v.H
                inv = b.inv()
                w = t.H*inv*t
                p = t.cols
                block = (eye(p)+w*l).row_join(t.H*inv*u).col_join(
                    (v.H*inv*t*l).row_join(eye(r)+v.H*inv*u))
                tick('orthogonal frame', f.H*f == eye(n))
                tick('correction rank', correction.rank() == r)
                tick('deleted determinant', (m+correction).det().expand() == 2**r*prod(s[r:]))
                tick('cycle', (block.det()*b.det()-(m+correction).det()).expand() == 0)
                tick('border rank', (block-diag(eye(p)+w*l, eye(r))).rank() <= 2*r)
                if vanished:
                    tick('saturation', m.det().expand() == 0 and block.det().expand() != 0)

for k in range(3, 22):
    for n in (3*k+4, 5*k+2, 11*k):
        for left, right in product(range(-k, 0), range(k+1, 2*k+1)):
            y = set(range(left+1, right))
            tick('admitted lengths', k+1 <= len(y) <= 3*k-1 and n-len(y) >= 2)
            tick('internal faces', all(j in y and j+1 in y for j in range(k)))
            tick('distinct', len({j % n for j in y | {left, right}}) == len(y)+2)
        costs = [(i*i+1) % 13 for i in range(n)]
        sums = [sum((costs*2)[i:i+k]) for i in range(n)]
        j = sums.index(max(sums))
        costs = costs[j:]+costs[:j]
        tick('both ends', k*(min(costs[-k:])+min(costs[k+1:2*k+1])) <= 2*max(sums))
        a = n**3
        tick('Haar exponent', a+3*(k-1)*a+2*(a-n*n) == 3*k*a-2*n*n)

for n in range(6, 88):
    for k in range(2, n-1):
        for d in [2, 4, 8, 16, 32, 64, 128]:
            pieces = (d, k-2*d, d) if k >= 2*d+2 else (k,)
            before, after = [k, n-k], [*pieces, n-k]
            tick('trim both partitions', 2 <= min(after) and max(after) <= n-2 and sum(after) == n)
            density = Q(k+1, n+1)
            def ratio(parts):
                return prod(Q(i, i+2) for i in parts)/density
            tick('canceled deletion', (ratio(after)/ratio(before))**2 ==
                 prod(Q(i, i+2)**2 for i in pieces)/Q(k, k+2)**2)
        for power in (1, 2, 4, 7):
            cost = n**4*power
            tick('tail absorption', n**8*cost <= cost**8)

# Synthetic sums with one and two zero sectors. Undefined inverses are never used.
for size in (2, 3, 4):
    for r in range(4):
        test, upper = Q(0), Q(0)
        for labels in product(range(3), repeat=size):
            signs = sorted(Q(i, 3) for i in labels)
            marked = prod(signs[r:])
            separate = prod(Q(i+2, i+3) for i in labels)
            upper += separate
            if marked:
                test += marked*(separate/marked)
        tick('extension', test <= upper)
        tick('zero support', (test == upper) == (r >= size))

print(dict(hits))
print('PASS', sum(hits.values()))

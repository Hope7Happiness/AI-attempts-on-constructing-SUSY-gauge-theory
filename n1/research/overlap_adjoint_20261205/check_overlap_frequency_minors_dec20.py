"""Issue #305. Exact finite tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from itertools import combinations
from math import prod
from fractions import Fraction as Q
from sympy import Matrix, QQ_I, I, Rational as R, diag, expand, eye, zeros

hits = Counter()


def tick(label, condition):
    if not condition:
        raise AssertionError(label)
    hits[label] += 1


def det(m):
    return QQ_I.to_sympy(m.applyfunc(expand).to_DM().convert_to(QQ_I).det())


def partitions(q, d, slots):
    if q == 1:
        yield (slots,)
        return
    for sub in combinations(slots, d):
        left = tuple(v for v in slots if v not in sub)
        for tail in partitions(q-1, d, left):
            yield (sub,) + tail


def minors(q, weights, singular=False):
    d = len(weights)
    n = d*q
    b = 2*q
    xs = [Matrix(d, d, lambda i, j: R(i+2*j+3*k-3, 7)+
                 I*R((i-j+k) % 3-1, 4)) for k in range(q)]
    if singular:
        xs[-1] = -eye(d)-sum(xs[:-1], zeros(d))
    rows, data = [], []
    for i in range(q):
        row = Matrix.hstack(*([xs[i]]*q))+eye(n)[i*d:(i+1)*d, :]
        rows.append(row)
        scaled = diag(*weights)*row*diag(*[
            R(1, weights[j % d]) if j//d == i else b for j in range(n)])
        choices = {}
        norms = 0
        for col in combinations(range(n), d):
            missing = tuple(j for j in range(i*d, (i+1)*d) if j not in col)
            incoming = tuple(j for j in col if j//d != i)
            tick('equal degrees', len(missing) == len(incoming))
            price = prod(weights[v % d] for v in missing)
            other = prod(weights[v % d] for v in incoming)
            val = det(row.extract(range(d), col))
            large = det(scaled.extract(range(d), col))
            tick('own scaling', expand(large-val*price*b**len(missing)) == 0)
            norms += expand(large*large.conjugate())
            choices[col] = (price, other, val)
        tick('scaled volume', expand(norms-det(scaled*scaled.adjoint())) == 0)
        data.append(choices)
    expected = det(eye(d)+sum(xs, zeros(d)))
    tick('cycling', det(Matrix.vstack(*rows)) == expected)
    if singular:
        tick('singular', expected == 0)
    value = 0
    for cols in partitions(q, d, tuple(range(n))):
        entries = [u[c] for u, c in zip(data, cols)]
        paid = prod(t[0] for t in entries)
        tick('incoming conserved', paid == prod(t[1] for t in entries))
        tick('incoming bound', all(t[1] <= paid for t in entries))
        perm = sum(cols, ())
        inv = sum(v > w for i, v in enumerate(perm) for w in perm[i+1:])
        value += (-1)**inv*prod(t[2] for t in entries)
    tick('bilinear determinant', expand(value-expected) == 0)


def subsets():
    for q, weights in [(2, [1, 1, 3, 4, 8]), (3, [2, 4, 9]), (4, [1, 2, 7])]:
        costs = Counter({1: 1})
        for v in weights*q:
            for cost, count in list(costs.items()):
                costs[cost*v] += count
        tick('all subsets', sum(costs.values()) == 2**(len(weights)*q))
        for p in (1, 2, 3, 5):
            total = prod(1+Q(1, v**p) for v in weights)**q
            tick('zeta product', total == sum(Q(c, w**p) for w, c in costs.items()))
            count = 0
            for w, c in sorted(costs.items()):
                count += c
                tick('weighted cardinality', count <= w**p*total)


minors(2, (1, 2, 2, 5))
minors(3, (2, 5))
minors(4, (1, 3))
minors(4, (2, 2), True)
subsets()
print(dict(hits))
print("PASS", sum(hits.values()))

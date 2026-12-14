"""Exact finite tests for time transport and truncation of the left prefix."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import prod

counts = Counter()


def check(s, b):
    if not b:
        raise ArithmeticError(s)
    counts[s] += 1


def tr(x):
    return [list(r) for r in zip(*x)]


def mm(x, y):
    return [[sum(a*b for a, b in zip(r, s)) for s in zip(*y)] for r in x]


def comb(x, u, y, v):
    return [[a*u+b*v for a, b in zip(r, s)] for r, s in zip(x, y)]


def diag(values):
    return [[x*(i == j) for j in range(len(values))] for i, x in enumerate(values)]


def rows(i):
    return [[int(r == s-(1 << i) and s & (1 << i) != 0)
             * (-1)**((s & ((1 << i)-1)).bit_count())
             for s in range(4)] for r in range(4)]


a = [rows(i) for i in range(2)]
I = diag([1]*4)
O = diag([0]*4)
d = (F(1), F(1, 2), F(1, 3), F(1, 6))
q = d[1:3]
# Coupled canonical rows in the basis of the free eigenmodes.
c = [comb(a[0], F(3, 5), tr(a[1]), F(4, 5)),
     comb(a[1], F(3, 5), tr(a[0]), F(-4, 5))]
for x, y in product(range(2), repeat=2):
    check("CAR", comb(mm(c[x], tr(c[y])), 1, mm(tr(c[y]), c[x]), 1)
          == (I if x == y else O))
    check("CAR sign", comb(mm(c[x], c[y]), 1, mm(c[y], c[x]), 1) == O)


def shift(x, h):
    return [[e*(d[j]/d[i])**h for j, e in enumerate(r)] for i, r in enumerate(x)]


def slice_data(marks):
    # A negative tag labels a creation, positive an annihilation.
    swaps = sum(i < 0 < j for s, i in enumerate(marks) for j in marks[s+1:])
    C = diag(d)
    sign = (-1)**swaps
    for tag in reversed(marks):
        if tag > 0:
            C = mm(c[tag-1], C)
    for tag in marks:
        if tag < 0:
            C = mm(C, tr(c[-tag-1]))
    direct = [[v*sign/d[i] for v in r] for i, r in enumerate(C)]
    right = [shift(c[i-1], 1) for i in marks if i > 0]
    right += [tr(c[-i-1]) for i in marks if i < 0]
    z = diag([sign]*4)
    for x in right:
        z = mm(z, x)
    check("joint ordering", z == direct)
    return sign, right, direct


def advance(P, row):
    # Store the retained word as slots carrying a vacuum annihilation.
    R = Counter()
    for word, coef in P.items():
        for i in range(2):
            R[word+(i,)] += coef*row[0][1 << i]
        for j, i in enumerate(word):
            R[word[:j]+word[j+1:]] += ((-1)**(len(word)-j-1)
                                         * coef*row[1 << i][0])
    return {w: e for w, e in R.items() if e}


def vacuum_read(P):
    result = [0]*4
    for word, v in P.items():
        row = [[v, 0, 0, 0]]
        for i in word:
            row = mm(row, a[i])
        result = [x+y for x, y in zip(result, row[0])]
    return result


patterns = [(1,), (-2,), (1, -1), (-1, 1), (2, -1), (-1, 2, 1),
            (1, 1), (1, -2, 2, -1)]
data = {tags: slice_data(tags) for tags in patterns}
for j, (x, y) in enumerate(product(patterns, repeat=2)):
    z = patterns[(3*j+1) % len(patterns)]
    for h in (0, 1, 4, 8):
        n = 48+h
        traces = I
        accum = I
        P = {(): F(1)}
        length = 0
        for tags, blank in [(x, 0), (y, h), (z, (h+2) % 5)]:
            sign, ops, rhs = data[tags]
            elapsed = blank+1
            length += elapsed
            traces = mm(mm(traces, diag([v**elapsed for v in d])), rhs)
            accum = mm(shift(accum, elapsed), rhs)
            P = {w: sign*v*prod(q[i]**elapsed for i in w) for w, v in P.items()}
            for row in ops:
                P = advance(P, row)
            check("left projection", vacuum_read(P) == accum[0])
        full = sum(traces[i][i]*d[i]**(n-length) for i in range(4))
        denom = sum(v**n for v in d)
        check("thermal", full == sum(accum[i][i]*d[i]**n for i in range(4)))
        check("small occupation", abs(full/denom-P.get((), 0)) <= 2**16*q[0]**(n-length))
        for age in (1, 3, 11):
            S = {w: v*prod(q[i]**age for i in w) for w, v in P.items()}
            check("age", vacuum_read(S) == shift(accum, age)[0])
            check("erasure", sum(abs(v) for w, v in S.items() if w)
                  <= q[0]**age*sum(abs(v) for w, v in P.items() if w))

# Contractions at two independent spatial component bases.
I3 = diag([F(1)]*3)
rotations = [I3, [[F(3, 5), F(4, 5), 0], [F(-4, 5), F(3, 5), 0], [0, 0, 1]],
             [[1, 0, 0], [0, F(5, 13), F(-12, 13)], [0, F(12, 13), F(5, 13)]]]


def det(x):
    return sum((-1)**sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3))
               * prod(x[i][p[i]] for i in range(3)) for p in permutations(range(3)))


for U, V, A, B in product(rotations, repeat=4):
    X = mm(mm(A, U), tr(B))
    Y = mm(mm(A, V), tr(B))
    check("color", mm(tr(X), Y) == mm(mm(B, mm(tr(U), V)), tr(B)))
    check("triple", det(X) == det(Y) == 1)
    check("independent sites", mm(X, tr(X)) == I3 and mm(Y, tr(Y)) == I3)

for d0, q0 in product(range(28), range(1, 27)):
    r = F(1, 128*(d0+1))
    theta = F(1, 8*(q0+1))
    k = r*theta/2
    loss = k/4
    check("path length", r < F(1, 16))
    check("framed", min(F(1, 8)-5*r/2, F(3, 80)) >= r)
    check("kinetic", F(1, 4)-3*d0*r/2-loss-k >= k)
    check("quadratic", 2*theta*r-loss-k >= k)
    check("end", 3*k/2-loss >= k)

print("Wilson spacetime rows:", sum(counts.values()), "exact checks passed")

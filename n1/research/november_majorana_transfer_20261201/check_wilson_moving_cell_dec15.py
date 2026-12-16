"""Exact tests for the growing Wilson cells. No asymptotic inference."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

counts = Counter()


def check(key, condition):
    if not condition:
        raise AssertionError((key, counts))
    counts[key] += 1


def shift(x, i, delta=1):
    return tuple(t + (delta if j == i else 0) for j, t in enumerate(x))


def tree(x, i):
    return not any(x[i+1:])


def curl(x, i, j):
    return {(x, i): 1, (shift(x, i), j): 1,
            (shift(x, j), i): -1, (x, j): -1}


def boundary(L, x, i):
    return any(t in (0, L-1) for j, t in enumerate(x) if i != j)


def cell(L):
    X = list(product(range(L), repeat=4))
    edges = [(x, i) for x in X for i in range(4) if x[i] < L-1]
    free = {e for e in edges if not tree(*e) and not boundary(L, *e)}
    check('tree', sum(tree(*e) for e in edges) == L**4-1)
    check('dimension', 0 <= 9*(L**4-1)-3*len(free) <= 84*L**3)
    use = Counter()
    faces = []
    for x in X:
        for i, j in combinations(range(4), 2):
            if max(x[i], x[j]) == L-1:
                wrapped = {(tuple(t % L for t in y), k) for y, k in curl(x, i, j)}
                check('wrap', free.isdisjoint(wrapped))
            else:
                row = curl(x, i, j)
                faces.append(row)
                use.update(row.keys())
    check('incidence', all((use[e] == 6) == (not boundary(L, *e)) for e in edges))
    for x, i in edges:
        # Slide the added edge past each later axis, in reverse path order.
        target = Counter({(x, i): 1})
        y, swaps = x, 0
        for j in range(3, i, -1):
            for _ in range(x[j]):
                y = shift(y, j, -1)
                target.subtract(curl(y, j, i))
                swaps += 1
        check('stokes', all(tree(*e) for e, v in target.items() if v))
        check('length', swaps == sum(x[i+1:]) <= 4*L)
    if L == 3:
        stationary(sorted(free), faces)


def stationary(free, faces):
    # With the tree and boundary fixed, solve the actual quadratic face problem.
    n = len(free)
    rows = [[r.get(e, 0) for e in free] for r in faces]
    H = [[sum(x*y for x, y in zip(a, b)) for b in zip(*rows)] for a in zip(*rows)]
    rhs = [sum(s*(3+sum(x)+i) for (x, i), s in r.items()
               if (x, i) not in free and not tree(x, i)) for r in faces]
    aug = [[F(t) for t in h]+[F(-sum(a*b for a, b in zip(col, rhs)))]
           for h, col in zip(H, zip(*rows))]
    for i in range(n):
        check('free pivot', aug[i][i] > 0)
        aug[i] = [t/aug[i][i] for t in aug[i]]
        for j in range(n):
            if i != j:
                aug[j] = [u-aug[j][i]*v for u, v in zip(aug[j], aug[i])]
    point = [row[-1] for row in aug]
    rem = [v+sum(a*b for a, b in zip(row, point)) for v, row in zip(rhs, rows)]
    for col in zip(*rows):
        check('free derivative', sum(a*b for a, b in zip(col, rem)) == 0)
    for u in product((-1, 0, 1), repeat=n):
        diff = [sum(a*b for a, b in zip(row, u)) for row in rows]
        check('recenter', sum((x+y)**2-x*x for x, y in zip(rem, diff))
              == sum(y*y for y in diff))
        check('injective', any(u) == any(diff))


def spectral():
    for x in product([F(0), F(1, 13), F(1, 2), F(4, 5), F(1)], repeat=4):
        X = sum(x)
        if not X:
            continue
        W = 2*X
        Fq = W**2+sum(4*t*(1-t) for t in x)
        pol = sum((1-t)*(1-t/X) for t in x)
        check('limit', 3/(4*X)+pol/Fq == 2/(4*X)+4/Fq)
        for rho in (1, 3, 11, 127, 2**30):
            t = rho*W/(W+rho*Fq)
            check('uniform contraction', 0 < t <= F(1, 2))
            delta = pol/Fq-2*t*pol/(4*X)
            check('coefficient loss', 0 <= delta <= pol/(2*rho*Fq))
            check('exact remainder', delta == pol/Fq*W/(W+rho*Fq))
    for k in range(1, 65):
        check('four-dimensional shells', (2*k+1)**4-(2*k-1)**4 == 64*k**3+16*k)


def product_matrix(a, b):
    return [[sum(u*v for u, v in zip(x, y)) for y in zip(*b)] for x in a]


def complement(v):
    s = sum(t*t for t in v)
    return [[(i == j)-F(x*y, s) for j, y in enumerate(v)] for i, x in enumerate(v)]


def square(a):
    return sum(t*t for row in a for t in row)


def projections():
    # Noncommuting input and output restrictions of a map with one low mode.
    for L in (2, 5, 17):
        H = [[L, 0, 0], [0, 1, 0], [0, 0, -2]]
        for u, v in product(list(product((1, -2, 0), repeat=3)), repeat=2):
            if not any(u) or not any(v):
                continue
            Q, P = complement(u), complement(v)
            hq = product_matrix(H, Q)
            a = product_matrix(P, hq)
            check('orthogonal loss', square(H)-square(a)
                  == sum((x-y)**2 for m, n in [(H, hq), (hq, a)]
                         for r, s in zip(m, n) for x, y in zip(r, s)))
            gram = product_matrix(list(zip(*a)), a)
            check('variance', square(gram) <= L*L*square(a) <= L*L*square(H))


def scales():
    # delta = epsilon^44, g = epsilon^100. Entries are powers of epsilon.
    L, rho, g, delta = -2, -2, 100, 44
    check('stationarity', 15*L+delta == 14 and 12*L+g == 76)
    check('Taylor', min(21*L+delta, 18*L+g) == 2)
    check('weight', g-4+8*L == 80)
    check('drift', rho//2+min(9*L+delta, g+6*L)+6*L == 13)
    check('rough action', 1-4*L+2*delta-2*g == -103 < -1-g)
    check('projection loss', -L//2 == 1 and -2*L-2 == 2)
    for M in range(5, 90):
        for r in range(1, M+1):
            # k! >= (k/e)^k, with e < 3.
            check('union cost', comb(M, r)*r**r <= (3*M)**r)
    for z in range(1, 32):
        eps = F(1, (32*z)**2)
        check('missing norm', (F(1, 32*z)+4*z*eps)**2 <= 2*eps)
        for c in range(1, 11):
            check('threshold', (z*z-c*eps)*(1-2*eps) > z*z-(c+2*z*z)*eps)


if __name__ == '__main__':
    for length in (3, 4, 5, 6):
        cell(length)
    spectral()
    projections()
    scales()
    print(dict(counts))
    print(sum(counts.values()), 'exact checks passed')

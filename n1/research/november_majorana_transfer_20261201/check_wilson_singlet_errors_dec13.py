"""Wilson two-end color trace and minimum-tree exact arithmetic."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod

counts = Counter()


def check(name, good):
    if not good:
        raise ArithmeticError(name)
    counts[name] += 1


ids = range(3)
pairs = list(product(ids, repeat=2))


def trans(x):
    return [list(r) for r in zip(*x)]


def mm(x, y):
    return [[sum(u*v for u, v in zip(r, c)) for c in zip(*y)] for r in x]


def add(x, y, u=1, v=1):
    return [[a*u+b*v for a, b in zip(r, s)] for r, s in zip(x, y)]


def sc(x, y):
    return sum(x[i][j]*y[i][j] for i, j in pairs)


def sign(p):
    return (-1)**sum(i < j and p[i] > p[j] for i, j in pairs)


def det(x):
    return sum(sign(p)*prod(x[i][p[i]] for i in ids) for p in permutations(ids))


I = [[int(i == j) for j in ids] for i in ids]
mats = [[[int(j == p[i])*s[i] for j in ids] for i in ids]
        for p in permutations(ids) for s in product((-1, 1), repeat=3)
        if prod(s)*sign(p) == 1]
for i, j in pairs:
    check("one open color", sum(x[i][j] for x in mats) == 0)
    e = [[int((a, b) == (i, j)) for b in ids] for a in ids]
    avg = [[0]*3 for _ in ids]
    for x in mats:
        avg = add(avg, mm(mm(x, e), trans(x)))
    check("same component", avg == [[8*(i == j)*k for k in row] for row in I])
for p, s in product(mats, range(17)):
    Q = add(p, mats[s], F(2, 5), F(3, 5))
    R = add(mats[23-s], I, F(3, 7), F(4, 7))
    D = add(mm(p, R), Q, 1, -1)
    U = mm(mats[s], trans(p))
    H = add(U, Q, 1, -1)
    check("hop subtraction", sc(U, D) == sc(H, D)+sc(Q, D))
    check("quadratic term", 2*sc(Q, D) == sc(R, R)-sc(Q, Q)-sc(D, D))
    check("mixed error", sc(H, D)**2 <= sc(H, H)*sc(D, D))
    E = add(U, I, 1, -1)
    check("real trace", 2*sc(I, E) == -sc(E, E))


def pf(a):
    if not a:
        return 1
    return sum((-1)**(k-1)*a[0][k]*pf([[a[i][j] for j in range(1, len(a)) if j != k]
                                        for i in range(1, len(a)) if i != k])
               for k in range(1, len(a)))


# Odd invariant factors at the two endpoints, with no same-end contraction.
O = [[0]*3 for _ in ids]
for r in range(1, 20):
    a = F(1, r**3)
    for i, j in pairs:
        e = [[int((x, y) == (i, j)) for y in ids] for x in ids]
        value = []
        for t in (-1, 0, 1):
            X = add(I, e, a, t)
            A = [z+w for z, w in zip(O, X)]
            A += [[-k for k in z]+w for z, w in zip(trans(X), O)]
            check("odd Pfaffian", pf(A) == -det(X))
            value.append(pf(A))
            B = [[A[x][y] for y in (1, 1, 2, 3, 4, 5)] for x in (1, 1, 2, 3, 4, 5)]
            check("repetition", pf(B) == 0)
        check("linear coefficient", value[2]-value[0] == -2*a*a*(i == j))
        check("distance compensation", a*a*r*r <= 1)


def distance(x, y):
    return sum(min(abs(i-j), 19-abs(i-j)) for i, j in zip(x, y))


for n, seed in product(range(2, 10), range(31)):
    sites = [((i*7+seed) % 19, (i*i+seed*i) % 19, (5*i*i+seed) % 19,
              (i+seed*i**3) % 19) for i in range(n)]
    edges = sorted((distance(x, y), i, j) for (i, x), (j, y)
                   in combinations(enumerate(sites), 2))
    T = [[] for _ in sites]
    reached = {0}
    while len(reached) < n:
        d, i, j = next(e for e in edges if (e[1] in reached) != (e[2] in reached))
        T[i].append((j, d))
        T[j].append((i, d))
        reached.update((i, j))
    for d, i, j in edges:
        paths = {i: []}
        frontier = [i]
        for h in frontier:
            for z, u in T[h]:
                if z not in paths:
                    paths[z] = paths[h]+[(u, h, z)]
                    frontier.append(z)
        check("length", sum(v[0] for v in paths[j]) <= (n-1)*d)
        m, a, b = max(paths[j])
        check("bottleneck", m <= d <= (n-1)*m)
        left = {k for k in range(n) if (m, a, b) not in paths[k]}
        check("minimum cut", i in left and j not in left and
              min(u for u, x, y in edges if (x in left) != (y in left)) == m)

print("Wilson singlet errors:", sum(counts.values()), "exact checks passed")

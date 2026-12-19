"""Exact finite diagnostics for collective real opening. No gauge quadrature."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod
from pathlib import Path
from random import Random
from runpy import run_path

checks = Counter()
rng = Random(30519)
# Reuse the quaternionic multiplication and complex Cauchy--Binet routines
# from the reviewed finite fixtures of #653, without running their mains.
folder = Path(__file__).resolve().parent
quat = run_path(str(folder / "check_overlap_quartet_tree_dec19.py"))
minor = run_path(str(folder / "check_overlap_cluster_dec19.py"))
mul, adj, add, scale = (quat[k] for k in ("mul", "dagger", "add", "scale"))
units = [quat["one"]] + quat["axes"]


def check(key, ok):
    if not ok:
        raise AssertionError(key)
    checks[key] += 1


def randq():
    return tuple(rng.randrange(-3, 4) for _ in range(4))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def norm(a):
    return dot(a, a)


def transpose(m):
    return list(zip(*m))


def matmul(a, b):
    return [[dot(x, y) for y in transpose(b)] for x in a]


def plus(*mats):
    return [[sum(entries) for entries in zip(*rows)] for rows in zip(*mats)]


def neg(a):
    return [[-x for x in row] for row in a]


def iid(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def inverse(a):
    n = len(a)
    m = [list(map(F, x+y)) for x, y in zip(a, iid(n))]
    for i in range(n):
        j = next(j for j in range(i, n) if m[j][i])
        m[i], m[j] = m[j], m[i]
        m[i] = [x/m[i][i] for x in m[i]]
        for j in range(n):
            if j != i and m[j][i]:
                m[j] = [x-m[j][i]*y for x, y in zip(m[j], m[i])]
    return [row[n:] for row in m]


def block(a, low, high):
    return [row[high] for row in a[low]]


def moving_frames():
    # At a completely null low block take a real skew chiral matrix K,
    # D=1-(1+K)^(-1). Move its singular frame by exp(y O) and perturb
    # the rectangular block by xE before rotation. The derivative in
    # this moving frame is zero. Both mixed Schur legs must cancel.
    for q, h, r in product((1, 2), (0, 2), (1, 2)):
        t = 2*q+h
        n = t+2*r
        low, high = slice(t), slice(t, n)
        I = iid(n)
        for rep in range(9):
            K = [[0]*n for _ in range(n)]
            O = [[0]*n for _ in range(n)]
            E = [[0]*n for _ in range(n)]
            for i in range(r):
                K[t+i][t+i+r] = i+1
                K[t+i+r][t+i] = -i-1
            left = list(range(q+h)) + list(range(t, t+r))
            right = list(range(q+h, t)) + list(range(t+r, n))
            for i, j in product(left, right):
                E[i][j] = rng.randrange(-2, 3)
                E[j][i] = -E[i][j]
            for group in (left, right):
                for i, j in combinations(group, 2):
                    if i < t <= j:
                        O[i][j] = rng.randrange(-2, 3)
                        O[j][i] = -O[i][j]
            R = inverse(plus(K, I))
            D = plus(I, neg(R))
            check("circle", plus(D, transpose(D)) ==
                  plus(*[matmul(transpose(D), D)]*2))
            Dx = matmul(matmul(R, E), R)
            Dy = plus(matmul(O, D), neg(matmul(D, O)))
            Dxy = plus(matmul(O, Dx), neg(matmul(Dx, O)))
            H = inverse(block(D, high, high))

            def leg(A, B):
                return matmul(matmul(block(A, low, high), H),
                              block(B, high, low))

            check("moving Schur derivative",
                  block(Dxy, low, low) == plus(leg(Dx, Dy), leg(Dy, Dx)))
            check("incoming projector derivative",
                  block(O, high, low) == neg(matmul(H, block(Dy, high, low))))
            check("outgoing projector derivative",
                  block(O, low, high) == matmul(block(Dy, low, high), H))


def rank_one():
    for q, h in product((1, 2, 3), (0, 2)):
        # Real axis list with noncommutative quaternion entries.
        for rep in range(40):
            w = [randq() for _ in range(q+h)]
            u = [randq() for _ in range(q)]
            axes = [[[randq() for _ in range(q)] for _ in range(q+h)]
                    for _ in range(7)]
            weights = [rng.randrange(1, 5) for _ in axes]
            image = 0
            quadratic = [0]*4
            for A, weight in zip(axes, weights):
                Au = [add(*(mul(x, y) for x, y in zip(row, u))) for row in A]
                pair = add(*(mul(adj(x), y) for x, y in zip(w, Au)))
                image += weight*norm(pair)
                for k, unit in enumerate(units):
                    value = sum(dot(A[i][j], mul(mul(x, unit), adj(y)))
                                for i, x in enumerate(w) for j, y in enumerate(u))
                    check("real rank-one contraction", value == pair[k])
                    quadratic[k] += weight*value**2
            check("four-direction gain", sum(quadratic) == image <= 4*max(quadratic))
    # Explicit quaternionic two-pair Schur elimination.
    for _ in range(90):
        a = add((10, 0, 0, 0), randq())
        b, c, d = (randq() for _ in range(3))
        inv = scale(F(1, norm(a)), adj(a))
        schur = add(d, scale(-1, mul(mul(c, inv), b)))
        x, y = randq(), randq()
        first = add(mul(a, x), mul(b, y))
        second = add(mul(c, x), mul(d, y))
        check("ordered quaternion Schur",
              add(second, scale(-1, mul(mul(c, inv), first))) == mul(schur, y))
    for s, j in product(range(1, 10), range(1, 8)):
        d = F(1, 2**s)
        a = F(1, 4)
        C = 3
        radius = F(0)
        for _ in range(j):
            rho = a*d/(32*C*C)
            radius += rho
            check("pivot lower", 3*rho*d/4-2*C*C*rho**2/a >= rho*d/2)
            check("elimination cost", 1+2*C*rho/a <= 2)
            a = rho*d/8
        check("total parameter radius", radius <= F(1, 2))


def collective_volume():
    # Incoming columns are normalized by sqrt(1+V*s0^2). Use rational
    # points so that the normalization and every complex minor are exact.
    gram = minor["gram"]
    minors = minor["full_minors"]
    for q, h in product((1, 2, 3), (0, 2)):
        key = tuple(range(2*q))
        for rep in range(9):
            incoming = [rng.choice(((F(0), F(1)), (F(3, 4), F(4, 5)),
                                    (F(5, 12), F(12, 13)))) for _ in range(q)]
            # Columns are sqrt(V)*Y(t). The missing complex pair is
            # included at zero. The h excess quaternion rows are never cut.
            columns = []
            for i in range(q+h):
                row = [randq() if rep or k else (0,)*4 for k in range(q)]
                columns.append([v for a, b, c, d in row for v in [(a, b), (c, d)]])
                columns.append([v for a, b, c, d in row for v in [(-c, d), (a, -b)]])
            cols = transpose(columns)
            raw = minors(gram(cols))[key]
            scaled = [[(r*x, r*y) for x, y in col]
                      for col, (_, r) in zip(cols, [v for v in incoming for _ in range(2)])]
            det = minors(gram(scaled))[key]
            mass = prod((1+s*s)**2 for s, _ in incoming)
            check("Cauchy-Binet", det == (sum(x*x+y*y for x, y in minors(scaled).values()), 0))
            check("volume lift", raw == tuple(mass*x for x in det))
            check("accidental zero", rep != 0 or det == (0, 0))
            for n in (96, 288, 864):
                V = n**4
                right = prod((F(1, V)+(F(s, n**2))**2)**2 for s, _ in incoming)
                check("square-root volume scale", mass == V**(2*q)*right)
    for n, q, h in product((96, 288, 864), range(4), (0, 2, 4)):
        V = n**4
        for s in combinations_with_replacement((F(0), F(1, n**2), F(1, 4*n)), q):
            lift = prod(x*x+F(1, V) for x in s)
            B = prod((2*n*x)**2+F(4, n*n) for x in s)
            check("one hard factor", B == lift*(2*n)**(2*q))
            check("lower floor", B >= F(4, n*n)**q)
            pairs = [F(0)]*h+[z for z in s for _ in range(2)]
            for l in range(2*q+h+1):
                for deleted in combinations(range(len(pairs)), l):
                    part = prod(x for i, x in enumerate(pairs) if i not in deleted)
                    if l < h:
                        check("forced Pfaffian zero", part == 0)
                    else:
                        check("increased complementary product", part <= n**(2*(l-h))*lift)
                if l >= h:
                    check("physical power", F(32, n)**l * n**(2*(l-h)) ==
                          32**l * F(n)**(l-2*h))


def transverse_volume():
    for beta, d in product(range(2, 13), range(1, 18)):
        radius = F(1, beta**4)
        tube = F(1, beta**8)
        check("fiber volume powers",
              (radius**(5*d)*tube**d)/(radius**(6*d)) == F(1, beta**(4*d)))
        check("bad-axis discard", F(1, beta**24)/tube**2 == F(1, beta**8))
    # Rank bounds for one-parameter derivatives by finite differences.
    for k in range(1, 9):
        for degree in range(k+1):
            diff = sum((-1)**(k-j)*comb(k, j)*j**degree for j in range(k+1))
            check("rank difference weights", diff == (prod(range(1, k+1)) if degree == k else 0))


if __name__ == "__main__":
    moving_frames()
    rank_one()
    collective_volume()
    transverse_volume()
    print(dict(checks))
    print(sum(checks.values()), "exact checks passed")

"""Exact tests of the weighted frame and shortest-pair comparison."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

checks = Counter()


def test(label, ok):
    if not ok:
        raise AssertionError(label)
    checks[label] += 1


def determinant(A):
    if not A:
        return F(1)
    return sum((-1)**j*v*determinant([r[:j]+r[j+1:] for r in A[1:]])
               for j, v in enumerate(A[0]))


def xpose(A):
    return list(map(list, zip(*A)))


def mm(A, B):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*B)] for row in A]


def scale(c, A):
    return [[c*x for x in row] for row in A]


def add(*matrices):
    return [[sum(z) for z in zip(*rows)] for rows in zip(*matrices)]


def frames():
    # Construct the reweighted frame first. Four bases of two quaternionic
    # lines, some pairs of rows at one site and others at separate sites.
    I = [[F(1), F(0)], [F(0), F(1)]]
    for c, s in [(F(3, 5), F(4, 5)), (F(5, 13), F(12, 13)),
                 (F(7, 25), F(24, 25))]:
        B = [[c, s], [-s, c]]
        for weights in [(1, 1, 2, 3), (2, 1, 3, 2), (1, 2, 2, 1)]:
            for mask in range(1, 15):
                groups, site, rows = [], [], []
                for j, (basis, w) in enumerate(zip((I, B, I, B), weights)):
                    for i, row in enumerate(basis):
                        if i == 0 or mask & (1 << j):
                            groups.append([])
                        site.append(len(groups)-1)
                        groups[-1].append(len(rows))
                        rows.append((row, F(w, sum(weights))))
                gram = [scale(w, mm(xpose([r]), [r])) for r, w in rows]
                tilde = [add(*(gram[i] for i in g)) for g in groups]
                test("isometry", add(*tilde) == I)
                V = 32**4
                h = [V*(A[0][0]+A[1][1])/2 for A in tilde]
                test("simplex", sum(h) == V)
                # C=sum h A_tilde. The original frame is
                # sqrt(h) E_tilde C^(-1/2). Traces use cyclicity.
                C = add(*(scale(x, A) for x, A in zip(h, tilde)))
                D = determinant(C)
                inv = scale(1/D, [[C[1][1], -C[0][1]], [-C[1][0], C[0][0]]])
                test("inverse", mm(C, inv) == I)
                old, new = Counter(), Counter()
                for i, j in combinations(range(8), 2):
                    x, y = site[i], site[j]
                    r, u = rows[i]
                    t, v = rows[j]
                    p = determinant([r, t])**2*u*v
                    old[x, y] += p*h[x]*h[y]/D
                    new[x, y] += p
                test("mass", sum(old.values()) == sum(new.values()) == 1)
                test("contact", 0 < sum(p for (x, y), p in new.items() if x == y) < 1)
                for x, A in enumerate(tilde):
                    T = scale(h[x], mm(A, inv))
                    s_old = T[0][0]+T[1][1]
                    s_new = sum(k.count(x)*p for k, p in new.items())
                    test("old rows", s_old == sum(k.count(x)*p for k, p in old.items()))
                    test("stationarity", s_new/h[x] == F(2, V))
                    if h[x] == max(h):
                        test("maximum", s_new <= s_old)
                for (x, y), p in old.items():
                    test("reweight", p == new[x, y]*h[x]*h[y]/D)
                # Evaluate nonconstant insertions before and after normalization.
                for t in (-2, 2, 5):
                    poly = sum(p*t**(x+y) for (x, y), p in old.items())
                    test("Gram law", poly == determinant(add(*(
                        scale(h[x]*t**x, A) for x, A in enumerate(tilde))))/D)


def geometry():
    for N in (8, 9, 15):
        shells = Counter(sum(min(t, N-t)**2 for t in r)
                         for r in product(range(N), repeat=4))
        vs = 0
        for u in sorted(shells):
            if not u:
                continue
            vs += shells[u]
            # Chord >= 4 sqrt(u)/N, so any ball counted is inside
            # this comparison. Count nonzero displacements only.
            test("balls", vs <= 4**4*u*u)
    for i, j in product(range(16), repeat=2):
        # The count bound is squared to avoid irrational intermediate powers.
        H = F(2)**(i-3)
        a = F(1, 97)
        R8 = a*a*2**(j+1)/(H*H)
        test("shell", R8*(H/2**j)**2 == a*a*F(2, 2**j))
    test("series", 8 < (5-2)**2)
    for n in range(2, 50):
        c = F(1, 3**n)
        a = c/(12*n*n)
        test("loss", c-n*a-10*a*(n*(n-1)//2)*F(n, n-1) >= c/2)
    for j in range(2, 14):
        b = 3**j
        test("two lines", F(1, 16)+F(6, b**4) < 1)
        test("eighth", F(16, b**4)**2 * b**8 == 256)


def edges():
    pairs = list(combinations(range(4), 2))
    graphs = []
    for w in product(range(5), repeat=6):
        degrees = [sum(u for e, u in zip(pairs, w) if i in e) for i in range(4)]
        if max(degrees) <= 4:
            graphs.append((w, degrees))
    for v in [(0, 0, 0, 0), (0, 2, 3, 5), (0, 1, 1, 7), (3, 6, 4, 1)]:
        # h_i/a = 2^(4v_i). Take equality in every pair constraint.
        H = [2**(4*k) for k in v]
        chords = [F(1, 2**(v[i]+v[j])) for i, j in pairs]
        for w, degrees in graphs:
            z = prod(H)*prod(q**j for q, j in zip(chords, w))
            test("edges", z == 2**sum((4-u)*k for u, k in zip(degrees, v)) >= 1)
        test("all pairs", prod(H)**3*prod(chords)**4 == 1)


if __name__ == "__main__":
    frames()
    geometry()
    edges()
    print(dict(checks))
    print(sum(checks.values()), "exact checks passed")

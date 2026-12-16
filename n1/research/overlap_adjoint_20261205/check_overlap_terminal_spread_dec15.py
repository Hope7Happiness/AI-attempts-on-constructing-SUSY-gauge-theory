"""Real-stable deletions and positive tuple estimates at fixed rank."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod

checks = Counter()


def test(key, ok):
    if not ok:
        raise AssertionError(key)
    checks[key] += 1


def means(law, sites):
    total = sum(law.values())
    return [F(sum(T.count(x)*p for T, p in law.items()), total) for x in range(sites)]


def delete(law, sites):
    mean = means(law, sites)
    distinct = {T: v for T, v in law.items() if len(set(T)) == len(T)}
    final = means(distinct, sites)
    for x, (a, b) in enumerate(zip(mean, final)):
        test("marginal", b >= a/(1+a))
        for order in (range(sites), reversed(range(sites))):
            p = a
            now = law
            for y in order:
                if x == y:
                    continue
                now = {T: v for T, v in now.items() if T.count(y) <= 1}
                q = means(now, sites)[x]
                test("monotone", q >= p)
                p = q
            test("last", b >= p/(1+p))


def examples():
    # Products of nonnegative linear forms, including forced site choices.
    for seed in range(15):
        weights = [[(seed*i+i+j*j+3*j+1) % 7 for j in range(5)] for i in range(4)]
        if seed % 3 == 0:
            weights[0] = [1, 0, 0, 0, 0]
        law = Counter()
        for T in product(range(5), repeat=4):
            law[tuple(sorted(T))] += prod(row[t] for row, t in zip(weights, T))
        delete(law, 5)
    # Nonorthogonal rank-three determinants with interlaced site rows.
    def det(M):
        return sum((-1)**sum(i > j for i, j in combinations(o, 2))
                   * prod(M[i][j] for i, j in enumerate(o))
                   for o in permutations(range(3)))
    for seed in range(12):
        rows = [[1, i, (i*i+seed*i**3) % 17] for i in range(10)]
        p = Counter()
        for S in combinations(range(10), 3):
            p[tuple(sorted(i % 5 for i in S))] += det([rows[i] for i in S])**2
        delete(p, 5)


def tails():
    # Two disjoint groups, with each tilted line drawn from its own group.
    # After squaring the common root factor the test is rational.
    for j in range(1, 9):
        V = 2*(j*j+2)
        z = (j, 1, 1)
        h = [V*F(v*v, 2*sum(x*x for x in z)) for v in z]*2
        test("simplex", sum(h) == V and 2*max(h) <= V)
        B = (V/(2*sum(x*x for x in h[:3])))**2
        t = {(x, y): 2*h[x]*h[y]/V**2 for x, y in permutations(range(6), 2)
             if (x < 3) != (y < 3)}
        p = {(x, y): B*t[x, y]*h[x]*h[y] for x, y in t}
        test("laws", sum(p.values()) == sum(t.values()) == 1)
        D = {(x, y): F(1, V) if (x-y) % 3 == 0 else F(1) for x, y in t}
        # D denotes a chord in this finite algebra test.
        for R in (1, 2, 10, 100):
            high = sum(x for x in h if x > R)/V
            for a in (F(1, 100), F(1, 5), F(1)):
                for rho in (F(1, V), F(1, 3), F(1)):
                    H = [(x, y) for x, y in t if h[x] > R]
                    bad = [u for u in H if min(h[i] for i in u) < a
                           or prod(h[i] for i in u)*D[u]**8 < a*a]
                    near = sum(p[u]*D[u]**8 for u in H if D[u] <= rho)
                    full = sum(p[u]*D[u]**8 for u in H)
                    test("split", B*high <= B*sum(t[u] for u in bad) +
                         near/a**2+full/(R*a*rho**8))
                    selected = [u for u in t if D[u] <= rho]
                    # p=2B*(h_x*h_y/V)^2 on each tuple.
                    lhs = 2*B*(sum(h[x]*h[y] for x, y in selected)/V**2)**2
                    test("product", lhs <= B*(2*high+R*R*len(selected)/V**2))


if __name__ == "__main__":
    examples()
    tails()
    print(dict(checks))
    print(sum(checks.values()), "exact checks passed")

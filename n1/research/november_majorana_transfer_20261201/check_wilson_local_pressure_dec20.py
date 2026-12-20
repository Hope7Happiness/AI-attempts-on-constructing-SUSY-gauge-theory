"""Exact finite shell, representation, and compression checks for local pressure."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

counts = Counter()


def check(name, ok):
    assert ok, name
    counts[name] += 1


def edges(vertices):
    for v in vertices:
        for i in range(3):
            w = v[:i]+(v[i]+1,)+v[i+1:]
            if w in vertices:
                yield v, w


def singlet(slots):
    # Coupling multiplicities are computed from doubled-spin intervals.
    reachable = {0}
    for j in slots:
        reachable = {v for k in reachable for v in range(abs(j-k), j+k+1, 2)}
    return 0 in reachable


def boundary():
    for M in range(8, 21):
        # Intervals in each coordinate at the endpoints of a positive bond.
        levels = range(-2*M, 3*M)
        d = {x: max(-x, x-M+1, 0) for x in levels}
        for x in levels:
            for y in range(2*M):
                j = max(d[x], d[x+1], y) if x+1 in d else 2*M
                hits = [k for k in range(M, 2*M) if x+1 in d and
                        max(d[x], d[x+1], y) <= k and
                        (max(d[x], y) == k or max(d[x+1], y) == k)]
                check("annulus", hits == ([j] if M <= j < 2*M else []))
        for k in range(M, 2*M):
            L = M+2*k
            internal = 3*L*L*(L-1)
            layer = internal-3*(L-2)**2*(L-3)
            check("area", layer <= 18*25*M*M)
            check("core", L**3-(L-4)**3 <= 12*25*M*M)
            check("identity", internal <= 3*(5*M)**3)
        for seed in range(67):
            E = [((j+seed)*(j+2*seed+1)) % 79 for j in range(M)]
            check("first_good", sum(E) > 35*M or min(E) <= 35)


def tiling(n):
    # Tile the interval with two endpoint tiles and all remaining lengths 2 or 3.
    lengths = [2]+[2]*((n-4-3*(n % 2))//2)+[3]*(n % 2)+[2]
    assert sum(lengths) == n
    return [i for i, l in enumerate(lengths) for _ in range(l)]


def shell(n, seed):
    coords = tiling(n)
    dist = lambda v: min(min(v), n-1-max(v))
    V = {v for v in product(range(n), repeat=3) if dist(v) < 2}
    boundary = sorted(v for v in V if dist(v) == 0)
    tile = {v: tuple(coords[i] for i in v) for v in V}
    E = list(edges(dict.fromkeys(sorted(V))))
    adj = defaultdict(list)
    for x, y in E:
        adj[x].append(y)
        adj[y].append(x)
    root = boundary[0]
    seen = [root]
    parents = {root: None}
    for x in seen:
        for y in adj[x]:
            if y not in parents:
                parents[y] = x
                seen.append(y)
    check("connected", len(seen) == len(V))
    q2 = {v: (sum((k+1)*u for k, u in enumerate(v))+seed*3) % 9
          if dist(v) == 0 else 0 for v in V}
    q2[root] += sum(q2.values()) % 2
    parity = {x: q2[x] % 2 for x in seen}
    tree = {}
    for x in reversed(seen[1:]):
        y = parents[x]
        tree[tuple(sorted((x, y)))] = parity[x]
        parity[y] ^= parity[x]
    check("root", parity[root] == 0)
    H = defaultdict(int)
    for x in V:
        H[tile[x]] = max(H[tile[x]], 2+2*((q2[x]+3)//4))
    l = {(x, y): tree.get((x, y), 0)+(H[tile[x]] if tile[x] == tile[y] else 0)
         for x, y in E}
    for v in sorted(V):
        spins = [l[tuple(sorted((u, v)))] for u in adj[v]]
        check("tiles", sum(tile[u] == tile[v] for u in adj[v]) >= 3)
        check("parity", (sum(spins)+q2[v]) % 2 == 0)
        check("polygon", 2*max(spins+[q2[v]]) <= sum(spins)+q2[v])
        check("Clebsch", singlet(spins+[q2[v]]))


def sectors():
    # Exact multiplicities and endpoint duality for a chain with static ends.
    for n in range(1, 6):
        for legs in product(range(5), repeat=n):
            mult = Counter({0: 1})
            for j in legs:
                d = Counter()
                for k, count in mult.items():
                    for v in range(abs(j-k), j+k+1, 2):
                        d[v] += count
                mult = d
            dim = prod(t+1 for t in legs)
            check("dimension", sum((l+1)*v for l, v in mult.items()) == dim)
            check("multiplicity", max(mult.values()) <= dim)
            for q in range(sum(legs)+2):
                check("exterior", (q in mult) ==
                      ((sum(legs)+q) % 2 == 0 and 2*max(legs+(q,)) <= sum(legs)+q))
    # A common exterior trace may be used only after matching every contributing sector.
    for t in range(1, 91):
        rest = (1, t, t*t)
        for A in combinations(range(3), 2):
            upper = sum(rest[i]*2 for i in A)
            lower = sum(rest[i]*3 for i in A)
            check("common", 3*upper == 2*lower)
            if 2 in A and t > 2:
                check("missing", upper > 2*sum(rest[:2]))


def squares():
    # Equality of the two positive squares, using the characteristic polynomial.
    # L = [[a,b],[b,a]] is the convolution square root; B^(1/2) = diag(c,d).
    for a in range(1, 10):
        for b in range(a):
            for c, d in product(range(1, 9), repeat=2):
                x, z = a*a*c*c+b*b*d*d, b*b*c*c+a*a*d*d
                y = a*b*(c*c+d*d)
                X, Z = (a*a+b*b)*c*c, (a*a+b*b)*d*d
                Y = 2*a*b*c*d
                check("squares", x+z == X+Z and x*z-y*y == X*Z-Y*Y >= 0)
                check("vector", X+Z+2*Y >= 2*min(c*c, d*d)*(a+b)**2)
    for beta in range(4, 75):
        for l in range(1, 220):
            # The retained half of adjacent log lower bounds.
            j = l//2
            check("energy", 2*F(2*j+3, 2*beta) >= F(l, beta))
            check("log", (1+F(l, 2*beta))**2 >= 1+F(l, beta))


if __name__ == "__main__":
    boundary()
    for n in (8, 9, 11, 12, 17, 24):
        for seed in range(3):
            shell(n, seed)
    sectors()
    squares()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")

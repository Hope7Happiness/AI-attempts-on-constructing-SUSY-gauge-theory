"""Exact finite tests for the translated spin and connecting-walk estimates."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from sympy import Matrix

counts = Counter()


def check(key, passed):
    if not passed:
        raise AssertionError(key)
    counts[key] += 1


def cover(walk):
    first = {}
    for i, x in enumerate(walk):
        first.setdefault(x, i)
    items = list(first)
    for q in range(2, len(items)+1, 2):
        for subset in combinations(items, q):
            for R in (1, 2, 3, 5, 9):
                flips = set()
                m = 0
                lengths = 0
                for a, b in zip(subset[::2], subset[1::2]):
                    lengths += first[b]-first[a]
                    for j in range(first[a], first[b], R):
                        u, v = walk[j], walk[min(j+R, first[b])]
                        if u != v:
                            flips ^= {u, v}
                            m += 1
                check("pairing", flips == set(subset))
                check("cost", m <= q//2+Q(len(walk)-1, R))
                check("disjoint segments", lengths <= len(walk)-1)


def paths():
    for n in range(4, 11):
        walk = [(x % n, 0, 0) for x in range(n+1)]
        check("winding", walk[0] == walk[-1] and len(set(walk)) == n)
        cover(walk)
    path = [(0, 0, 0)]
    for axis in range(3):
        arm = [tuple(t if j == axis else 0 for j in range(3)) for t in range(1, 4)]
        path.extend(arm+arm[-2::-1]+[(0, 0, 0)])
    cover(path)
    for n in range(1, 45):
        for L in (4, 8, 16, 32):
            path = [(i, 0, 0) for i in range(n)]
            pieces = [path[j:j+L+1] for j in range(0, n, L)]
            check("segment count", len(pieces) <= Q(n-1, L)+1)
            check("cover", set.union(*map(set, pieces)) == set(path))
            N = 24*L
            for t in range(N):
                hits = [i for i in range(n) if min((i-t) % N, (t-i) % N) <= L]
                if hits:
                    check("centers", any(min((p[0][0]-t) % N, (t-p[0][0]) % N) <= 2*L
                                         for p in pieces))
            for p in pieces:
                for r in range(1, 2*L+1):
                    # Number in the max-distance tube about this straight piece.
                    count = (len(p)+2*r)*(2*r+1)**2
                    check("tube", count <= 54*L*r*r)
    for a, b, c, d in product(range(9), repeat=4):
        check("maximum", (max(a, c)-max(b, d))**2 <= (a-b)**2+(c-d)**2)


def spin_energy():
    # Dirichlet Green forms on small three-dimensional boxes.
    for n in (2, 3):
        sites = list(product(range(n), repeat=3))
        size = len(sites)
        lap = Matrix(size, size, lambda i, j: 6*(i == j) -
                     int(sum(abs(x-y) for x, y in zip(sites[i], sites[j])) == 1))
        G = lap.inv()
        check("inverse", lap*G == Matrix.eye(size))
        for k in range(1, 24):
            signal = Matrix(size, 3, lambda i, j: ((i+j*k) % 5 - 2) if i % 4 == 0 else 0)
            f = Matrix([1 if i % 4 == 0 else (k*i % 7) for i in range(size)])
            total = (f.T*signal)
            check("support", total == Matrix.ones(1, size)*signal)
            value = (total*total.T)[0]
            work = (f.T*lap*f)[0]
            energy = (signal.T*G*signal).trace()
            check("Dirichlet", value <= work*energy)
            check("normalization", value <= work*(2*energy)/2)
    for k in range(101):
        check("doubled", k*k <= 4*Q(k*(k+2), 4))


def unions():
    for N in range(2, 5):
        size = N**3
        for j in range(size+1):
            check("all supports", comb(size, j) <= size**j)
    sites = range(8)
    parts = [frozenset(x) for j in (2, 4) for x in combinations(sites, j)]
    decompositions = Counter(a | b for a, b in combinations(parts, 2) if not a & b)
    check("multiple witnesses", max(decompositions.values()) > 1)
    for j in (4, 6, 8):
        check("one per union", sum(len(a) == j for a in decompositions) == comb(8, j))


def comparison():
    for d in range(1, 128):
        for m in range(1, 30):
            en = Q(9, 104)+Q(m, d)
            c = Q(9, 52)-Q(1, 52*d)
            check("strict sign", 2*en-4*en < -c)
            check("reverse sign fails", 2*en+4*en > -c)
            n = 2*d
            check("odd patch", c*(n-2)+1 <= c*(n-1)+1)
    for n in range(1, 31):
        for q in range(3, 20):
            check("geometric", Q(1, q*q)**n/(1-Q(1, q*q)) <= Q(1, q)**n)
            check("neutral conversion", Q(1, 2)*q*n-q*n <= -Q(1, 2)*q*n)


if __name__ == "__main__":
    paths()
    unions()
    spin_energy()
    comparison()
    print(dict(counts))
    print("PASS", sum(counts.values()))

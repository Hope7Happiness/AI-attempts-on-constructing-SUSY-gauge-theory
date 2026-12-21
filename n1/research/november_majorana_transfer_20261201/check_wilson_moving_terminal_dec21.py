"""Exact tests of the Wilson terminal estimates with variable radii."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod

counts = Counter()


def check(test, ok):
    assert ok, (test, counts)
    counts[test] += 1


def root_partners():
    # Include n=2, where opposite orientations of a link have
    # the same two endpoints and different outgoing roots.
    for n, dim, max_edges in [(2, 4, 3), (3, 2, 4), (4, 1, 4)]:
        cells = list(product(range(n), repeat=dim))
        edges = [(x, tuple((a+(i == k)) % n for k, a in enumerate(x)))
                 for x in cells for i in range(dim)]
        dist = {(x, y): sum(min(abs(a-b), n-abs(a-b)) for a, b in zip(x, y))
                for x in cells for y in cells}
        check("distinct", len(set(edges)) == len(edges))
        for k in range(1, max_edges+1):
            for subset in combinations(edges, k):
                active = {x for x, y in subset}
                incoming = defaultdict(set)
                for x, y in subset:
                    incoming[y].add(x)
                singleton = {y for y, origins in incoming.items()
                             if len(origins)==1 and y not in active}
                marked = active | singleton
                check("neighbor", all(any(0 < dist[x, y] <= 2 for y in marked)
                                      for x in marked))
                if dim > 1 and k <= 2:
                    for z in product(range(n), repeat=dim-1):
                        block = {(t,)+z for t in range(n)}
                        rest = marked-block
                        for x in rest:
                            if not any(0 < dist[x, y] <= 2 for y in rest):
                                check("boundary", min(dist[x, y] for y in block) <= 2)


def components():
    for n in range(3, 11):
        adj = [{(i+s) % n for s in (-2, -1, 1, 2)}-{i} for i in range(n)]
        d = max(map(len, adj))
        weights = [F((i*i+3) % 5+1, 20*(1+d)**2) for i in range(n)]
        no_single, connected = F(0), F(0)
        by_size = Counter()
        for mask in range(1, 1 << n):
            vertices = {i for i in range(n) if (mask >> i) & 1}
            if not all(adj[i] & vertices for i in vertices):
                continue
            term = prod(weights[i] for i in vertices)
            no_single += term
            seen = {min(vertices)}
            while True:
                more = set().union(*(adj[i] for i in seen)) & vertices - seen
                if not more:
                    break
                seen.update(more)
            if seen == vertices:
                connected += term
                by_size[len(seen)] += term
        pairs = sum(weights[i]*weights[j] for i in range(n) for j in adj[i])
        square = sum(t*t for t in weights)
        check("edge", pairs <= d*square)
        for j, value in by_size.items():
            check("walk", value <= pairs*max(weights)**(j-2)*(1+d)**(2*j-3))
        check("connected", connected <= 2*(1+d)*d*square)
        # Every actual set has at most floor(n/2) nontrivial components.
        term, partial = F(1), F(0)
        for k in range(1, n//2+1):
            term *= connected/k
            partial += term
        check("exponential", no_single <= partial)


def powers():
    for p in range(1, 13):
        u = (p-1)//2
        check("anchor", -5*p+8*u == -p-8+4*(p % 2))
        check("anchor", 4*(p-u) == 2*p+4-2*(p % 2))
        for b, beta, r in product((9, 81, 729), (1, 3, 9),
                                  (F(0), F(1, 9), F(3, 11), F(11))):
            t = beta*beta*r/isqrt(b)
            # Use squares to check the actual half powers exactly.
            check("weights", t*t*b == beta**4*r*r)
            check("long", b**(3*p)*r**(2*p) == t**(2*p)*F(b, beta)**(4*p))
            if p >= 6:
                check("six", F(beta**(4*p+24), b**(p+24))*r**(2*p)
                      == t**(2*p)*F(beta, b)**24)
    for n in (2, 3, 4, 7):
        for row in product((F(0), F(1, 3), F(1)), repeat=n):
            check("circle", prod(row) <= (row[0]**2+row[1]**2)/2)
    for n, b in product((2, 4, 6, 12, 32), (3, 9, 27, 81)):
        a, R, v = F(1, n*b), F(1, n), n**4
        for beta in (2, 3, 11):
            check("smearing", beta**4*R**5/b == a*beta**4*R**4)
            check("physical tag", v*F(beta**4, b)/R**3 == F(beta**4*n**8, n*b))
            check("volume", v*R**4 == 1)


if __name__ == "__main__":
    root_partners()
    components()
    powers()
    print(dict(counts))
    print(f"PASS {sum(counts.values())} exact assertions")

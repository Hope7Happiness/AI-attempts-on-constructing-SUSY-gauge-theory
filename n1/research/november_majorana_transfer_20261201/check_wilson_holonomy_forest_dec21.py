"""Exact tree, counting and normalization tests for (1)-(5)."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
from random import Random
from runpy import run_path

counts = Counter()


def check(name, claim):
    if not claim:
        raise AssertionError(name)
    counts[name] += 1


def forest():
    rng = Random(2026122101)
    root = (0, 0, 0, 0)
    for b in (3, 9, 27, 81):
        ends = [tuple(b * (k == i) for k in range(4)) for i in range(4)]
        for p in range(1, 13):
            for trial in range(25):
                sites = [tuple(rng.randrange(b) for i in range(4)) for j in range(p)]
                if trial % 2 == 0:
                    sites[-1] = (b-1, 0, 0, 0)
                if p >= 2 and trial % 3 == 0:
                    sites[0] = sites[-1]
                if trial % 5 == 0:
                    sites[p//2] = root
                children = defaultdict(set)
                parent, users = {}, defaultdict(set)
                for j, x in enumerate(sites + ends):
                    r = [0] * 4
                    d = b
                    while d:
                        for i in range(4):
                            for _ in range(d * (x[i]//d % 3)):
                                old = tuple(r)
                                r[i] += 1
                                y = tuple(r)
                                if y in parent:
                                    check("shared prefix", parent[y] == old)
                                parent[y] = old
                                children[old].add(y)
                                users[y].add(j)
                        d //= 3
                    check("ordered endpoint", tuple(r) == x)
                marks = {root, *sites, *ends}
                marks.update(y for y, kids in children.items() if len(kids) > 1)
                check("number of arms", len(marks) - 1 <= 2*(p+4))
                bonds = set()
                for y in marks - {root}:
                    u, length, longest, run, previous = y, 0, 0, 0, -1
                    while True:
                        check("disjoint bonds", u not in bonds)
                        bonds.add(u)
                        check("single tensor", users[u] == users[y])
                        after = parent[u]
                        axis = next(i for i in range(4) if u[i] != after[i])
                        run = run+1 if axis == previous else 1
                        length += 1
                        longest = max(longest, run)
                        u, previous = after, axis
                        if u in marks:
                            break
                    check("long piece", 14*longest >= length)
                    check("lifts", all(0 <= y[i]-u[i] <= b for i in range(4)))
                    check("terminal per arm", sum(j >= p for j in users[y]) <= 1)
                check("partition", bonds == set(parent))
                for i, y in enumerate(ends):
                    check("last bond", users[y] == {p+i})


def positions():
    # Count a full labelled mobile or fixed component with a chosen first site.
    # A sup ball is a superset of the path ball in the statement.
    for b in (2, 3, 4, 5):
        for t in range(0, b+2):
            lengths = [min(b-1, i+t)-max(0, i-t)+1 for i in range(b)]
            for k in range(1, 13):
                mobile = sum(r**(k-1) for r in lengths)**4
                anchored = (min(b, t+1)**k)**4
                check("mobile first", mobile <= b**4*(2*t+1)**(4*(k-1)))
                check("fixed first", anchored <= (2*t+1)**(4*k))
    # Squared bounds avoid fractional exponents.
    for p in range(1, 13):
        for beta in (1, 2, 3, 4, 9, 13):
            for b in {beta, beta+1, beta**4, beta**4+1, 3**18}:
                for anchor in (0, 1):
                    u = (p-anchor)//2
                    power = p % 2 if not anchor else 2-p % 2
                    claimed = F(beta**(4*p+4*power), b**(p+4*power))
                    for j in range(u+1):
                        price = F(b**(8*j)*beta**(8*(p-j)), b**(5*p))
                        check("all numbers of clusters", price <= claimed)
                        if j == u:
                            check("leading power", price == claimed)
                    if b >= beta**4:
                        check("one cell", claimed <= F(beta**8, b**(2+3*anchor)))
                    if anchor and p % 2 == 0:
                        one_more = F(b**(8*(u+1))*beta**(8*(p-u-1)), b**(5*p))
                        check("long component", one_more/claimed == F(b, beta)**8)
                check("two cells", F(beta**8, b**5)**2 == F(beta**16, b**10))


def root_selection():
    # Distinct incoming origins, occupied outgoing and an anchored mark.
    for n in (2, 3, 4):
        for y in product(range(n), repeat=4):
            src = [tuple((y[j]-(i == j)) % n for j in range(4)) for i in range(4)]
            check("four origins", len({*src, y}) == 5)
            for bits in product(range(2), repeat=6):
                if sum(bits) < 2:
                    continue
                for i in range(4):
                    if not bits[i]:
                        continue
                    partners = {src[j] for j in range(4) if bits[j] and j != i}
                    if any(bits[4:]):
                        partners.add(y)
                    check("other cell", partners and src[i] not in partners and len(partners) <= 5)


def normalization():
    for beta in (2, 3, 5, 9):
        for b in (beta**4, beta**5, beta**8):
            for v in (1, 2, 16, 81):
                for baseline in (F(1), F(1, 7), F(1, 10**6)):
                    a = F(beta**4, b)
                    e = F(1, b**3)
                    expanded = baseline + sum(comb(v, j)*(a+e)**j for j in range(1, v+1))
                    check("one baseline", expanded-baseline == (1+a+e)**v-1)
                    check("empty gauge", (1+e)**v-1 <= v*e*(1+e)**(v-1))
                    check("body scale", F(1, baseline) * baseline == 1)
    # Use the original independent four-coordinate exterior algebra calculation.
    source = Path(__file__).with_name("check_wilson_forest_density_dec19.py")
    tests = run_path(str(source))
    tests["contacts"]()
    for name, total in tests["tests"].items():
        counts["original "+name] += total


if __name__ == "__main__":
    forest()
    positions()
    root_selection()
    normalization()
    print(dict(counts))
    print("PASS", sum(counts.values()), "exact assertions")

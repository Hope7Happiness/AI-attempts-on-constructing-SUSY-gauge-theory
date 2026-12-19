"""Finite ternary, representation and counting checks, independent of the integral."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from random import Random

counts = Counter()


def check(category, condition):
    if not condition:
        raise AssertionError(category)
    counts[category] += 1


def moves(x, b):
    d = b // 3
    while d:
        for i, value in enumerate(x):
            length = d * ((value // d) % 3)
            if length:
                yield i, length
        d //= 3


def vertices(x, b):
    u = [0] * len(x)
    yield tuple(u)
    for i, distance in moves(x, b):
        for _ in range(distance):
            u[i] += 1
            yield tuple(u)


def paths():
    for b in (3, 9):
        for x in product(range(b), repeat=4):
            path = tuple(vertices(x, b))
            check("end", path[-1] == x)
            for j, u in enumerate(path):
                check("prefix", tuple(vertices(u, b)) == path[:j+1])
    rng = Random(305270)
    for j in (2, 3, 5, 9, 14):
        b = 3**j
        for _ in range(1000):
            x = tuple(rng.randrange(b) for _ in range(4))
            lens = [d for _, d in moves(x, b)]
            if not lens:
                continue
            start = rng.randrange(len(lens))
            end = rng.randrange(start, len(lens))
            pieces = lens[start:end+1]
            pieces[0] = rng.randint(1, pieces[0])
            pieces[-1] = rng.randint(1, pieces[-1])
            d = sum(pieces)
            level = 0
            while 3**(level+1) <= d:
                level += 1
            check("arm pieces", len(pieces) <= 2 + 4*(1+level))
            for threshold in (1, 2, 5, 17, 77, 101, 500, 2011):
                check("short length", sum(v for v in pieces if v < threshold)
                      <= 14*threshold)


def fuse(labels):
    # Dictionary of doubled spins and their multiplicities, not magnetic states.
    mult = Counter({0: 1})
    for j in labels:
        out = Counter()
        for k, frequency in mult.items():
            for h in range(abs(j-k), j+k+1, 2):
                out[h] += frequency
        mult = out
    return mult


def representations():
    for l in range(56):
        for p in range(13):
            m = fuse([l] + [2]*p)
            check("dimension", sum((v+1)*n for v, n in m.items()) == (l+1)*3**p)
            check("triangle", min(m) >= l-2*p and max(m) <= l+2*p)
            if l > 4*p:
                check("large label", 2*min(m) > l)
    for k in range(1, 9):
        for v in range(1, 28):
            check("single charge", 0 not in fuse([0]*k + [v]))
    # In a product of two adjoints both the singlet and the quintet must be retained.
    check("triplet product", fuse([2, 2]) == Counter({0: 1, 2: 1, 4: 1}))


def components(sites, labels, b):
    # Generate the complete list of allowed internal labels one vertex at a time.
    root = (0, 0)
    children = defaultdict(set)
    fixed = {root, (b, 0), (0, b)}
    occurrences = Counter(sites)
    for x in sites:
        path = tuple(vertices(x, b))
        for u, v in zip(path, path[1:]):
            children[u].add(v)
    for i in range(2):
        for j in range(b):
            u = (j, 0) if not i else (0, j)
            v = (j+1, 0) if not i else (0, j+1)
            children[u].add(v)
    leaves = {(b, 0): labels[0], (0, b): labels[1]}

    def terms(u):
        if u in leaves:
            yield leaves[u], ()
            return
        kids = sorted(children[u])
        for states in product(*(terms(v) for v in kids)):
            active = tuple(pair for label, edges in states for pair in edges)
            active += tuple((u, v) for v, (l, _) in zip(kids, states) if l)
            if u == root:
                yield 0, active
            else:
                for l in fuse([l for l, _ in states] + [2]*occurrences[u]):
                    yield l, active

    for _, active in terms(root):
        adj = defaultdict(set)
        for u, v in active:
            adj[u].add(v)
            adj[v].add(u)
        seen, free, anchored = set(), 0, 0
        for u in occurrences:
            if u in seen:
                continue
            comp = {u}
            todo = [u]
            while todo:
                for v in adj[todo.pop()] - comp:
                    comp.add(v)
                    todo.append(v)
            seen |= comp
            total = sum(occurrences[v] for v in comp)
            if fixed & comp:
                anchored += total
            else:
                check("free cluster", total >= 2)
                free += 1
        check("positions", 2*free <= len(sites))
        if any(labels) and len(active) < b:
            check("terminal anchor", anchored and 2*free <= len(sites)-1)


def enumeration():
    for b, p in ((3, 1), (3, 2), (3, 3), (3, 4), (9, 2)):
        for sites in combinations_with_replacement(product(range(b), repeat=2), p):
            for labels in ((0, 0), (2, 0), (0, 1), (4, 2)):
                components(sites, labels, b)
    check("anchor attained", counts["terminal anchor"] > 0)
    for power in range(2, 12):
        for rate in (2, 3, 5):
            # Bound the series at and past m, with weight (l+1)^power * rate^(-l).
            m = 4*power
            ratio = F(m+2, m+1)**power/rate
            check("tail ratio", ratio < 1)
            cap = F((m+1)**power, rate**m)/(1-ratio)
            partial = sum(F((j+1)**power, rate**j) for j in range(m, m+40))
            check("geometric bound", partial <= cap)


if __name__ == "__main__":
    paths()
    representations()
    enumeration()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")

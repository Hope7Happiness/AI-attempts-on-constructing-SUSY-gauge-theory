"""Exact finite tests of the suffix, nested height and low-minor estimates."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import prod
from random import Random

counts = Counter()


def check(label, valid):
    if not valid:
        raise AssertionError(label)
    counts[label] += 1


def path(site, side):
    y = [0]*4
    vertices = [tuple(y)]
    width = side
    while width > 1:
        width //= 3
        for i in range(4):
            for _ in range((site[i]//width % 3)*width):
                y[i] += 1
                vertices.append(tuple(y))
    return vertices


def branches():
    rng = Random(30521)
    for side in (3, 9, 27, 81):
        parent = {}
        original = {}
        sites = list(product(range(side), repeat=4)) if side <= 9 else [
            tuple(rng.randrange(side) for _ in range(4)) for i in range(1000)]
        for site in sites:
            vertices = path(site, side)
            original[site] = vertices
            check("path", vertices[-1] == site and len(vertices) == 1+sum(site))
            for start, end in zip(vertices, vertices[1:]):
                check("unique parent", parent.setdefault(end, start) == start)
        root = (0,)*4
        for trial in range(120):
            p = rng.randint(1, 5)
            length = rng.randint(1, side*3)
            marks = rng.choices(sites, k=2*p)
            if trial % 3 == 0:
                marks[1] = marks[0]
            if trial % 4 == 0:
                marks[-1] = root
            all_paths = [original[x] if x in original else path(x, side) for x in marks]
            children = defaultdict(set)
            for route in all_paths:
                for u, v in zip(route, route[1:]):
                    children[u].add(v)
            splits = {root, *marks} | {u for u in children if len(children[u]) > 1}
            pieces = []
            for u in splits:
                for v in children[u]:
                    piece = [v]
                    while piece[-1] not in splits:
                        piece.append(next(iter(children[piece[-1]])))
                    pieces.append(piece)
            check("segment count", len(pieces) <= 6*p)
            inside = {x: i for i, piece in enumerate(pieces) for x in piece}
            check("segment partition", len(inside) == sum(map(len, pieces)))
            check("full coverage", set(inside) == set().union(*map(set, all_paths))-{root})
            # Speeds have common denominator 240p. eta = 1/2. Kept segments
            # have speed sum <= eta L/(24p), i.e. integer sum <= 5L.
            speed = {x: rng.choice((0, 1, 2, 3, 5, 240*p)) for x in inside}
            if trial % 2:
                speed.update({x: 2 for x in inside if sum(x) % 13})
            kept = {i for i, piece in enumerate(pieces)
                    if sum(speed[x] for x in piece[-length:]) <= 5*length}
            for route in all_paths:
                if len(route)-1 >= length:
                    end = route[-length:]
                    for x in end:
                        check("suffix inside segment tail", x in pieces[inside[x]][-length:])
                    if all(inside[x] in kept for x in end):
                        check("inactive end", sum(speed[x] for x in end) <= 30*p*length)
            for i, a in enumerate(all_paths):
                for b in all_paths[i:]:
                    joint = sum(x == y for x, y in zip(a, b))
                    check("common prefix", a[:joint] == b[:joint])
                    if any(inside[x] not in kept for x in a[joint:]+b[joint:]):
                        continue
                    positive = all(len(r)-1 < length or
                        sum(speed[x] for x in r[-length:]) > 60*p*length for r in (a, b))
                    if positive:
                        check("both branches short", max(len(a), len(b))-joint < length)
                        check("graph diameter", sum(abs(x-y) for x, y in zip(a[-1], b[-1])) < 2*length)


def coeffs(values):
    # coefficients in ascending powers of row pair strength
    out = [F(1)]
    for s in values:
        extended = [F(0)]*(len(out)+1)
        for i, a in enumerate(out):
            extended[i] += s*a
            extended[i+1] += a
        out = extended
    return out


def exterior():
    values = (F(0), F(1, 100000), F(1, 7), F(1))
    for q in range(7):
        for sigmas in combinations_with_replacement(values, q):
            for j, k in product(range(q+1), range(3)):
                h = 2*k
                active = [F(0)]*h + [s for s in sigmas[:j] for _ in range(2)]
                other = [s for s in sigmas[j:] for _ in range(2)]
                for slots in active, other:
                    c = coeffs(slots)
                    for i in range(len(slots)+1):
                        check("largest complementary product", prod(slots[i:]) <= c[i])
                        if slots is active and i < h:
                            check("unsaturated forced", c[i] == 0)
                    check("complete saturation", c[-1] == 1)
                if not other or min(other) > 0:
                    x = F(1, 100)
                    exact = prod(y+x for y in active+other)
                    floor = prod(s*s for s in sigmas[j:])
                    bound = floor*x**h*prod((s+x)**2 for s in sigmas[:j])
                    bound *= prod((1+x/s)**2 for s in sigmas[j:])
                    check("paired product identity", exact == bound)


def scales():
    for i in range(1, 40):
        kappa = F(i, 80)
        for j in range(1, i+1):
            theta = F(j, 81)
            for r in range(1, 8):
                check("frame derivative", -4 + theta*(r+1)/2 <= -4+kappa+theta*r/2)
                check("height contour", r*(theta/2-kappa) < 0)
            check("outer rows", -1+4*theta-3*kappa < 0)
    for j, k in product(range(16), range(5)):
        for d in range(j % 2, j+1, 2):
            h, m = 2*k, j-d+k
            if not m:
                continue
            for delta in (F(1, 19), F(1, 106), F(1, 100000)):
                tau = (delta*m+2*d)/(2*(2*j+h))
                theta = tau/5
                price = 8*d+(10-delta)*m
                check("saturated strength", price+(-5+4*theta)*(2*j+h)
                      == -2*d-delta*m+4*theta*(2*j+h))
                check("partial saturation", price+(-5+tau)*(2*j+h) < 0)
                check("suffix mask cost", 4*theta <= tau and theta < F(1, 2))


if __name__ == "__main__":
    branches()
    exterior()
    scales()
    for label, value in counts.items():
        print(label, value)
    print("PASS", sum(counts.values()), "exact assertions")

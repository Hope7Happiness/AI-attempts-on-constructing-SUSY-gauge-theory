"""Exact rational geometry checks for masks.md. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import factorial, prod


counts = Counter()
pi_lo = F(3141592653589793, 10**15)
pi_hi = F(3141592653589794, 10**15)


def check_pi():
    # Machin's identity with alternating arctangent tails.
    def atan(x, n):
        return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
    lower = 16*atan(F(1, 5), 14)-4*atan(F(1, 239), 15)
    upper = 16*atan(F(1, 5), 15)-4*atan(F(1, 239), 14)
    assert pi_lo < lower < upper < pi_hi


def tails():
    # Each dyadic atom is a difference. Check the telescoping mass and
    # atom lower bound for powers 2, 3 and the log-corrected fourth power.
    for power, a in ((2, 0), (3, 0), (4, 0), (4, F(1, 2)), (4, 1)):
        def weight(h):
            return F(1, 2**(power*h))*(1+h*a)**2
        total = 0
        for h in range(128):
            q = weight(h)-weight(h+1)
            assert q >= F(3, 4)*weight(h)
            total += q
            assert total+weight(h+1) == 1
            counts["dyadic atoms"] += 1


@lru_cache(None)
def coordinate(q):
    # Squared chord intervals on a half period. Cosine is decreasing
    # there. Even and odd truncations bound the alternating tail.
    if q == F(1, 2):
        return F(4), F(4)
    assert 0 <= q < F(1, 2)
    def chord_part(x, n):
        return sum(2*(-1)**(i+1)*x**(2*i)/factorial(2*i)
                   for i in range(1, n+1))
    return chord_part(2*pi_lo*q, 14), chord_part(2*pi_hi*q, 15)


def distances(points, n):
    edges = []
    for i, j in combinations(range(len(points)), 2):
        delta = tuple(sorted(min(abs(x-y), n-abs(x-y))
                             for x, y in zip(points[i], points[j])))
        lo, hi = (min(1, sum(side)) for side in
                  zip(*(coordinate(F(t, n)) for t in delta)))
        assert 0 < lo <= hi
        h = 0
        while F(1, 4**h) > lo:
            h += 1
        assert hi < F(4, 4**h)
        edges.append((lo, hi, delta, i, j, h))
        counts["certified chords"] += 1
    edges.sort()
    for a, b in zip(edges, edges[1:]):
        assert a[1] < b[0] or a[2] == b[2] or a[0] == b[1] == 1
    return edges


@lru_cache(None)
def trees(mask):
    """All labelled binary splits, left-right symmetry factored out."""
    if mask.bit_count() == 1:
        return (mask,)
    result = []
    low = mask & -mask
    u = (mask-1) & mask
    while u:
        if u & low:
            result.extend((a, b) for a in trees(u) for b in trees(mask ^ u))
        u = (u-1) & mask
    return tuple(result)


def kruskal(edges, selected):
    blocks = [1 << i for i in range(selected.bit_length()) if selected >> i & 1]
    records = []
    for lo, hi, delta, i, j, h in edges:
        if not (selected >> i & selected >> j & 1):
            continue
        a, b = (next(z for z in blocks if z >> r & 1) for r in (i, j))
        if a == b:
            continue
        blocks.remove(a)
        blocks.remove(b)
        blocks.append(a | b)
        records.append((a, b, h, lo))
    assert blocks == [selected]
    return records


def cross(a, b, i, j):
    return ((a >> i & b >> j) | (a >> j & b >> i)) & 1


def surviving(tree, selected, cut):
    """Prune unary nodes and propagate the minimum ancestral cap."""
    if isinstance(tree, int):
        return tree & selected, ()
    a, p = surviving(tree[0], selected, cut)
    b, q = surviving(tree[1], selected, cut)
    if not a or not b:
        return a | b, p+q
    level = cut(a, b)
    return a | b, (level,)+tuple(max(level, v) for v in p+q)


def colored(points, n, h, a, b):
    """Exact shift probabilities by axis, then independent cube colors."""
    k = len(points)
    cells = 32*(2**h)
    strip = F(1, 32*k)
    pairs = tuple(combinations(range(k), 2))
    all_ties = (1 << len(pairs))-1
    opposite = sum(1 << t for t, (i, j) in enumerate(pairs) if cross(a, b, i, j))
    law = Counter({all_ties: F(1)})
    for axis in range(4):
        values = [F(x[axis]*cells, n) for x in points]
        ends = sorted({F(0), F(1)} |
                      {(x+s) % 1 for x in values for s in (-strip, 0, strip)})
        masks = Counter()
        for u, v in zip(ends, ends[1:]):
            shifted = [x-(u+v)/2 for x in values]
            if any(min(x % 1, 1-x % 1) < strip for x in shifted):
                continue
            boxes = [(x//1) % cells for x in shifted]
            mask = sum(1 << t for t, (i, j) in enumerate(pairs)
                       if boxes[i] == boxes[j])
            masks[mask] += v-u
        new = Counter()
        for x, p in law.items():
            for y, q in masks.items():
                new[x & y] += p*q
        law = new
    assert F(3, 4) <= sum(law.values()) <= 1
    total = F(0)
    for mask, p in law.items():
        if mask & opposite:
            continue
        # Require interiors for every point. Only the two child groups
        # need prescribed colors, one independent coin per occupied cube.
        used = a | b
        duplicates = {j for t, (i, j) in enumerate(pairs)
                      if mask >> t & 1 and used >> i & used >> j & 1}
        total += p/2**(used.bit_count()-len(duplicates))
    counts["exact shift laws"] += 1
    return total


def exercise(n, points):
    edges = distances(points, n)
    k = len(points)
    full = (1 << k)-1
    @lru_cache(None)
    def cut(a, b):
        return next(-t for t, (_, _, _, i, j, _) in enumerate(edges)
                    if cross(a, b, i, j))
    for selected in range(1, full+1):
        mst = kruskal(edges, selected)
        levels = tuple(cut(a, b) for a, b, h, lo in mst)
        assert levels == tuple(sorted(levels, reverse=True))
        for tree in trees(full):
            survivors, caps = surviving(tree, selected, cut)
            assert survivors == selected and len(caps) == len(levels)
            # Larger levels mean shorter chords in the certified order.
            assert all(u >= v for u, v in zip(sorted(caps, reverse=True), levels))
            counts["trees with subsets"] += 1
    for a, b, h, lo in kruskal(edges, full):
        assert h == edges[-cut(a, b)][-1]
        assert colored(points, n, h, a, b) >= F(3, 4*2**k)
        counts["Kruskal splits"] += 1
    assert colored(points+[points[0]], n, 0, 1, 1 << k) == 0
    for lo, hi, _, i, j, h in edges:
        for q in sorted({0, max(h-13, 0), max(h-1, 0), h, h+1}):
            p = colored(points, n, q, 1 << i, 1 << j)
            if p:
                assert lo*(128*k)**2 >= F(1, 4**q)
            else:
                counts["excluded close pairs"] += 1


def sampling():
    # Generic nonnegative even coefficients on ordered, disjoint leaves.
    # The second field has zero vacuum and can contribute only via marks.
    n = (6, 12, 6, 6)
    line_choices = tuple(range(m) for m in n)
    def coefficient(field, subset, lines):
        if not subset:
            return 1-field
        return prod((i+1)*(x+field+1) for i, x in zip(subset, lines))
    mass = empty = 0
    for field in (0, 1):
        subsets = [u for j in (0, 2, 4) for u in combinations(range(4), j)]
        averaged = Counter()
        for lines in product(*line_choices):
            polynomial = {}
            for u in subsets:
                value = (coefficient(field, u, tuple(lines[i] for i in u)) *
                         prod(n[i] for i in u))
                averaged[u] += value
                polynomial[u] = value
            weight = sum(polynomial.values())
            mass += weight
            empty += weight*F(polynomial[()], weight)
            counts["line draws"] += 1
        for u in subsets:
            direct = sum(coefficient(field, u, lines)
                         for lines in product(*(line_choices[i] for i in u)))
            assert averaged[u] == prod(n)*direct
            counts["leaf subsets"] += 1
    assert F(empty, mass) == 1/F(mass, prod(n))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    tails()
    check_pi()
    sampling()
    for power in (1, 8, 13):
        n = 32*3**power
        points = [(0, 0, 0, 0), (n-1, 0, 0, 0),
                  (1, 1, 2, 0), (n//9, 3, 2, 1),
                  (n//9, 3, 2, 2), (n//2, 1, n-1, 4)]
        exercise(n, points)
    print(dict(counts))

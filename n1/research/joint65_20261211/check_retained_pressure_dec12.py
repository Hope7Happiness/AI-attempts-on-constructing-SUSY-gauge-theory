"""Exact finite tests for retained_pressure_dec12.md. Only the standard library."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random


def require(truth):
    if not truth:
        raise AssertionError("finite identity failed")


def path(x, b):
    # Each coarser step precedes its child and traverses a full straight run.
    steps = []
    while b > 1:
        b //= 3
        for i in range(4):
            steps.extend([i] * (b * (x[i] // b % 3)))
    return steps


def face_sort(x, b):
    # Bubble the next unit step left across higher labels, recording real faces.
    ordered, faces, end = [], set(), [0]*4
    for i in path(x, b):
        j = len(ordered)
        at = end.copy()
        while j and ordered[j-1] > i:
            axis = ordered[j-1]
            at[axis] -= 1
            key = (tuple(at), i, axis)
            require(key not in faces and 0 <= at[axis] < b-1 and 0 <= at[i] < b-1)
            faces.add(key)
            j -= 1
        ordered.insert(j, i)
        end[i] += 1
    require(tuple(end) == x and ordered == sorted(path(x, b)))
    return faces


def ordered_run(x, y):
    edges, faces = [], set()
    at = list(x)
    for i in range(4):
        step = 1 if at[i] < y[i] else -1
        while at[i] != y[i]:
            base = at.copy()
            base[i] += min(step, 0)
            edges.append((tuple(base), i))
            # Move this signed step left past the as yet unchanged later runs.
            for j in range(3, i, -1):
                while base[j] > 0:
                    base[j] -= 1
                    key = (tuple(base), i, j)
                    require(key not in faces)
                    faces.add(key)
            at[i] += step
    require(tuple(at) == y)
    return edges, faces


def geometry():
    count, rng = 0, Random(1212)
    for b in (3, 9, 27, 81):
        points = list(product(range(b), repeat=4)) if b <= 9 else [
            tuple(rng.randrange(b) for _ in range(4)) for _ in range(50)]
        cache = {x: face_sort(x, b) for x in points}
        count += len(cache)
        pairs = product(points, repeat=2) if b == 3 else (
            (rng.choice(points), rng.choice(points)) for _ in range(200))
        used = Counter()
        for x, y in pairs:
            edges, grid = ordered_run(x, y)
            used.update(edges)
            mult = Counter(cache[x])
            mult.update(cache[y])
            mult.update(grid)
            require(max(mult.values(), default=0) <= 3 and mult.total() <= 18*b*b)
            require(len(edges) == sum(abs(a-c) for a, c in zip(x, y)))
            count += 1
        if b == 3:
            for (at, i), n in used.items():
                # Both directions of traversal, with the other three axes free.
                require(n == 2*(at[i]+1)*(b-at[i]-1)*b**3 and n <= b**5)
                count += 1
    return count


def clipped():
    count = 0
    grid = (Q(0), Q(1, 8), Q(1, 2), Q(1), Q(3, 2))
    for raw in product(grid, repeat=4):
        edited = tuple(max(v, Q(1, 2)) for v in raw)
        rank = sum(a != b for a, b in zip(raw, edited))
        require(rank <= 4*sum((s-1)**2 for s in raw))
        before = sorted((s*Q(j+1, 4) for j, s in enumerate(raw)), reverse=True)
        after = sorted((s*Q(j+1, 4) for j, s in enumerate(edited)), reverse=True)
        require(all(a <= b for a, b in zip(before, after)))
        require(all(a >= b for a, b in zip(before, after[rank:])))
        for u in (Q(1, 100), Q(1, 4), Q(1, 2), Q(1)):
            # Once per skew pair, including saturated zero coefficients.
            weight = prod(max(u, s) for s in before)
            require(weight == max(u**k * prod(before[:4-k]) for k in range(5)))
            upper = prod(max(u, s) for s in after)
            require(weight <= upper <= weight * (Q(3, 2)/u)**rank)
            require(upper == prod(after) * prod(max(1, u/s) for s in after))
            count += 1
    return count


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def add(a, b, sign=1):
    return [[x + sign*y for x, y in zip(r, s)] for r, s in zip(a, b)]


def scale(a, t):
    return [[t*x for x in r] for r in a]


def det(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]


def inv(a):
    return scale([[a[1][1], -a[0][1]], [-a[1][0], a[0][0]]], Q(1)/det(a))


def matrix_tests():
    count = 0
    identity = [[1, 0], [0, 1]]
    p0 = [[1, 0], [0, 0]]
    # Noncommuting left/right factors of 1+A, chosen with known singular values.
    left = [[Q(3, 5), Q(-4, 5)], [Q(4, 5), Q(3, 5)]]
    right = [[Q(5, 13), Q(12, 13)], [Q(-12, 13), Q(5, 13)]]
    p = mul(mul(right, p0), inv(right))
    require(mul(p, p) == p and mul(p0, p) != mul(p, p0))
    for s, v, b, z in product((0, Q(1, 5), Q(1, 2), 1, 2),
                               (0, Q(1, 3), 1, 3), (3, 9, 27), (1, 7, 51)):
        a = mul(mul(left, [[s, 0], [0, v]]), right)
        y = mul(mul(left, [[max(s, Q(1, 2)), 0], [0, max(v, Q(1, 2))]]), right)
        j = add(mul(a, inv(y)), identity, -1)
        d0 = [[Q(1, z), Q(1, 7)], [Q(-1, 7), Q(3, 5)]]
        d, x = mul(a, d0), mul(y, d0)
        require(mul(add(identity, j), x) == d)
        t = Q(2, b-1)
        k = scale(inv(d0), t)
        g = add(identity, mul(p0, k))
        h = add(identity, mul(mul(p0, k), p0))
        require(det(g) == det(h))
        require(inv(g) == add(identity, mul(inv(h), mul(p0, k)), -1))
        delta = add(mul(add(p, p0, -1), k), mul(mul(p, k), add(inv(y), identity, -1)))
        require(mul(add(d, scale(p, t)), inv(x)) == add(add(g, j), delta))
        if det(d):
            require(det(add(d, scale(p, t))) == det(d)*det(
                add(identity, scale(mul(mul(p, inv(d)), p), t))))
        count += 1
    return count


def normalization():
    count = 0
    c = Q(0)
    for s in range(1, 16):
        b = 3**s
        c = (1+c)/3
        require(c == Q(b-1, 2*b) and 1/(b*c) == Q(2, b-1))
        for power in (2, 4):
            require(sum(3**(power*l) for l in range(1, s+1)) ==
                    Q(3**power, 3**power-1)*(b**power-1))
        for slope, factor in ((Q(1), Q(3, 64)), (Q(1, 2), Q(3, 4))):
            # Coefficient after multiplying the limit in (2) by pi^2.
            require(Q(6, 4*32) / slope**4 == factor)
            # A Clifford pair represented by a real skew two-by-two block.
            for q in (Q(1, 3), Q(5, 7), Q(8)):
                k = 1/(q*slope)
                require(det([[1, 2*k], [-2*k, 1]]) == 1+4*k*k)
                count += 1
    return count


if __name__ == "__main__":
    results = {f.__name__: f() for f in (geometry, clipped, matrix_tests, normalization)}
    print(results)
    print("Retained pressure: %d exact finite cases passed" % sum(results.values()))

"""Rational tests of the cube projection, rooted tree sums and exponents."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import prod


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def norm_sq(x):
    return dot(x, x)


def project(x, axes):
    return tuple(sum(dot(x, a)*z for z, a in zip(column, axes))
                 for column in zip(*axes))


def difference(x, y):
    return tuple(a-b for a, b in zip(x, y))


def cube_projection():
    # Two cells. Their separate eigenbases are rotated in opposite senses.
    a = (Q(3, 5), Q(-4, 5), 0, 0)
    b = (Q(4, 5), Q(3, 5), 0, 0)
    c = (0, 0, Q(3, 5), Q(4, 5))
    d = (0, 0, Q(-4, 5), Q(3, 5))
    axes = (a, b, c, d)
    rows = []
    for i, j, reps in ((0, 2, 8), (0, 3, 2), (1, 2, 1), (1, 3, 1)):
        rows.extend([tuple(Q(3, 5)*u+Q(4, 5)*v for u, v in zip(axes[i], axes[j]))]*reps)
    assert all(norm_sq(r) == 1 for r in rows)

    def avg(x, y):
        return sum(dot(r, x)*dot(r, y) for r in rows)/len(rows)

    threshold = Q(1, 5)
    assert avg(a, b) == avg(c, d) == 0 and avg(a, c) > 0
    keep = [v for v in axes if avg(v, v) >= threshold]
    assert keep == [a, c]
    assert len(keep)*threshold <= sum(avg(v, v) for v in axes)
    for x in product(range(-2, 3), repeat=4):
        high = difference(x, project(x, keep))
        assert avg(high, high) <= 2*threshold*norm_sq(x)
    for r in rows:
        u = project(r, keep)
        for i in range(4):
            e = tuple(Q(j == i) for j in range(4))
            start = 2*(i//2)
            mass = norm_sq(r[start:start+2])
            assert u[i]**2 <= avg(e, e)*mass/threshold
    return [tuple(v*v for v in project(r, keep)) for r in rows]


def trees(k):
    for edges in combinations(combinations(range(k), 2), k-1):
        seen = {0}
        for _ in range(k-1):
            for i, j in edges:
                if i in seen or j in seen:
                    seen.update((i, j))
        if len(seen) == k:
            yield edges


def tree_checks(masses):
    def cost(i, j):
        return 16**3 if i == j else 8**3 if i//2 == j//2 else 1

    def max_potential(v, cutoff):
        return max(sum(x*cost(i, j) for j, x in enumerate(v) if cost(i, j) >= cutoff)
                   for i in range(4))

    tests = 0
    for k in (2, 3, 4):
        edges = list(trees(k))
        assert len(edges) == k**(k-2)
        values = []
        for labels in product(range(4), repeat=k):
            weights = [[cost(labels[a], labels[b]) for a, b in t] for t in edges]
            actual = max(map(prod, weights))
            closest = max(map(max, weights))
            assert actual == max(prod(row) for row in weights if closest in row)
            values.append((labels, actual, closest))
        for shift in range(4):
            slots = [masses[(shift+3*j) % len(masses)] for j in range(k)]
            leaf = max(max_potential(v, 1) for v in slots)
            for cutoff in (1, 8**3, 16**3):
                actual = sum(w*prod(v[i] for v, i in zip(slots, labels))
                             for labels, w, near in values if near >= cutoff)
                short = max(max_potential(v, cutoff) for v in slots)
                assert actual <= len(edges)*(k-1)*sum(slots[0])*short*leaf**(k-2)
                if cutoff == 1:
                    assert actual <= len(edges)*sum(slots[0])*leaf**(k-1)
                tests += 1
    return tests


def shells_and_powers():
    count = 0
    for exp in (32, 64, 96, 128):
        N = 2**exp
        scale = Q(1, 2**(exp//4))
        loss = Q(1, 2**(5*exp//32))
        shells = [Q(1, 2**j) for j in range(exp+1)]
        small = sum(min(scale**4/t**3, 2**(exp//8)*t) for t in shells if t < scale)
        assert small <= 4*loss
        for j in range(exp+1):
            a = Q(1, 2**(4*j))
            large = sum(min(t, a/t**3) for t in shells if t >= scale)
            assert large <= 4*Q(1, 2**j)
            count += 1
    assert Q(9, 8) < Q(12, 7)-Q(1, 2)
    assert Q(3, 50)*Q(5, 4) == Q(3, 40)
    assert Q(3, 50)*Q(4, 3) == Q(2, 25)
    assert Q(4, 3)*Q(15, 16) == Q(5, 4)
    assert -Q(1, 8) + Q(3, 48) == -Q(1, 16)
    return count


if __name__ == "__main__":
    measures = cube_projection()
    print(f"cube rows {len(measures)}, tree bounds {tree_checks(measures)}, "
          f"dyadic bounds {shells_and_powers()}")

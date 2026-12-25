"""Exact finite controls for the thermal volume estimates of Issue 305.

Use the directly evaluated integer Wilson hops of the plane fixture.
Solve the stopped reflection equations independently over the rationals.
No simulation of a continuum or volume limit, and no score calculation.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import factorial, prod
from pathlib import Path
import json
import runpy


plane = runpy.run_path(str(Path(__file__).with_name("check_overlap_gram_plane_dec25.py")))


def require(ok, data):
    if not ok:
        raise AssertionError(data)


def signed_kernel(mass, raw):
    """A periodic exit vs an antiperiodic exit at fixed interior."""
    words = plane["WORDS"]
    read = plane["read_rows"]
    left, right = read(raw, True), read(raw, False)
    channels = plane["amplitudes"](mass)
    width = len(plane["channels"](1))
    ket = plane["joint"](mass, (1, -1))
    good = plane["joint"](mass)
    evaluate = plane["value"]
    rows = [[sum(w * v.get(i, 0) for i, w in bra.items()) for v in channels]
            for bra in right]
    norm = [sum(x*x for x in row) for row in rows]
    odd = sum(x*x for t, x in enumerate(rows[0]) if t % width)
    unit = evaluate(ket, left, right, 0, 0)
    positive = evaluate(good, left, right, 0, 0)
    require(2*odd == positive-unit and positive == norm[0], "exit mass")
    failures, negative, active = 0, 0, 0
    for i, j in product(range(len(words)), repeat=2):
        n, k = len(words[i]), len(words[j])
        val = evaluate(ket, left, right, i, j)
        signed = sum((-x if t % width else x)*y
                     for t, (x, y) in enumerate(zip(rows[i], rows[j])))
        require(signed == 0 if (k-n) % 2 else
                (1 if (k-n) % 4 == 0 else -1)*signed == val,
                ("channel", mass, raw, i, j))
        require(val*val <= norm[i]*norm[j], ("Schwarz", mass, raw, i, j))
        if i == j:
            require(evaluate(good, left, right, i, i) == norm[i], "square")
            negative += int(val < 0)
        if val:
            active += 1
            failures += int(val != evaluate(good, left, right, i, j))
    require(negative and failures, "exit control")
    return dict(mass=mass, raw=raw, count=len(words)**2, active=active,
                odd=odd, unit=unit, positive=positive, negative=negative,
                detected=failures)


def canonical(a):
    return min(a[i:]+a[:i] for i in range(len(a)))


def successors(a):
    n = len(a)

    def run(i):
        return next(k for k in range(1, n) if a[i] != a[(i+k) % n])

    i = max(range(n), key=run)
    seq = a[i:]+a[:i]
    return tuple(canonical(x+x[::-1]) for x in (seq[:n//2], seq[n//2:]))


def absorption(n, colors):
    """Solve (1-Q)P=R. Columns of P give the terminal symbol laws."""
    states = sorted({canonical(a) for a in product(range(colors), repeat=n)})
    transient = {a: i for i, a in enumerate(a for a in states if len(set(a)) > 1)}
    size = len(transient)
    matrix = [[Fraction(0)]*(size+colors) for _ in range(size)]
    for a, i in transient.items():
        matrix[i][i] = Fraction(2)
        for b in successors(a):
            if b in transient:
                matrix[i][transient[b]] -= 1
            else:
                matrix[i][size+b[0]] += 1
    for col in range(size):
        pivot = next(i for i in range(col, size) if matrix[i][col])
        matrix[pivot], matrix[col] = matrix[col], matrix[pivot]
        diag = matrix[col][col]
        matrix[col] = [a/diag for a in matrix[col]]
        for i, line in enumerate(matrix):
            if i != col and line[col]:
                matrix[i] = [a-line[col]*b for a, b in zip(line, matrix[col])]
    for a, i in transient.items():
        require(matrix[i][size:] == [Fraction(a.count(x), n) for x in range(colors)],
                ("absorption", a))
    return size


def projections():
    """All binary arrays on a grid with two tiles on each axis."""
    points = list(product(range(2), repeat=4))  # 4, 1, 2, 3 in this order
    masks = [[sum(1 << i for i, a in enumerate(points) if a[:k] == w)
              for w in product(range(2), repeat=k)] for k in range(1, 5)]
    counts = Counter()
    for occupied in range(1 << 16):
        used = [points[i] for i in range(16) if (occupied >> i) & 1]
        # At each axis choose a random half, then keep its mirror too.
        for k in range(1, 5):
            pay = sum(bool(occupied & m) for m in masks[k-1])*(16 >> k)
            required = len({a[:k] for a in used})*(16 >> k)
            require(pay == required, ("projection", occupied, k))
            if k < 4 and pay < 16 and used:
                counts[k] += 1
        require(pay == len(used), ("full", occupied))
    require(min(counts.values()) > 0, "nontrivial probabilities")
    return (1 << 16)


def arithmetic():
    counts = Counter()
    for side, base, L in product((1, 3, 9), (32, 96), (3, 9, 27)):
        n0 = side*base
        for costs in product((0, n0, n0**2+1, n0**4), repeat=3):
            j, n = 0, n0
            while any(d > n**power for power, d in enumerate(costs, 1)):
                j, n = j+1, n*L
            require(n == n0*L**j and all(d <= n**power
                    for power, d in enumerate(costs, 1)), "seam costs")
            if j:
                require(any(L**power*d > n**power
                        for power, d in enumerate(costs, 1)), "minimal grid")
            counts["costs"] += 1
        for j, gap in product(range(4), range(5)):
            v = (n0*L**j)**4
            m = L**gap
            total = sum((n0*L**s)**4 for s in range(j, j+gap))
            require((L**4-1)*total == v*(m**4-1), "pending scalar")
            counts["offsets"] += 1
            vl = (n0*L**(j+gap))**4
            require(vl == v*m**4, "radius power")
            require((3*L**4+1)*v-4*v == 3*((n0*L**(j+1))**4-v),
                    "scalar logarithm")
            counts["Haar"] += 1
    for margin in (1, 3):
        for m, k in product((9, 27, 81), (1, 2, 3)):
            if m <= (2*margin+6)*k:
                continue
            for support in combinations(range(m), k):
                # Each closed interval has radius one, the margin is extra.
                forbidden = {((x+a) % m) for x in support
                             for a in range(-margin-1, margin+1)}
                require(len(forbidden) < m, ("no good offset", m, support))
                y = next(i for i in range(m) if i not in forbidden)
                for x in support:
                    d = (2*x-2*y-1) % (2*m)
                    require(min(d, 2*m-d) > 2*margin+2, "wrong offset")
                counts["placements"] += 1
    for order in range(1, 11):
        weights = [Fraction(i, order*(order+1)//2) for i in range(1, order+1)]
        for k in range(1, order+1):
            amount = sum(prod(terms) for terms in combinations(weights, k))
            require(factorial(k)*amount <= 1, ("subset", order, k))
            require(k**k <= 3**k*factorial(k), "factorial")
            counts["subsets"] += 1
    for H in range(1, 20):
        for k in range(1, H**3+1):
            require(H**8*k**13 <= H**44*k, "radius")
            counts["degrees"] += 1
    return dict(counts)


if __name__ == "__main__":
    print(json.dumps(dict(
        signs=[signed_kernel(m, raw) for m, raw in ((0, False), (1, True), (-1, False))],
        transient={str((n, colors)): absorption(n, colors)
                   for n, colors in ((4, 3), (6, 3), (8, 2), (10, 2))},
        projections=projections(),
        arithmetic=arithmetic(),
    ), sort_keys=True))

"""Exact independent controls for the all-antiperiodic Ward reading, #305.

The first calculation works over the integer polynomial ring on four
indeterminates in the Euclidean Clifford algebra. No spin matrices, random
vectors, estimates of infinite sums or weak-coupling extrapolations.
"""
from collections import Counter
from itertools import combinations, permutations, product
import json


def check(value, data):
    if not value:
        raise ValueError(data)


def clean(d):
    return {k: v for k, v in d.items() if v}


def add(*polys):
    out = Counter()
    for poly in polys:
        out.update(poly)
    return clean(out)


def times(k, poly):
    return clean({i: k*v for i, v in poly.items()})


def mul(*polys):
    result = {(0, ()): 1}
    for poly in polys:
        out = Counter()
        for (a, x), f in result.items():
            for (b, y), g in poly.items():
                # Move the right generators to their ordered positions.
                inversions = sum((a >> (i+1)).bit_count() for i in range(4) if b >> i & 1)
                out[a ^ b, tuple(sorted(x+y))] += (-1)**inversions*f*g
        result = clean(out)
    return result


def derivative(poly, i):
    d = Counter()
    for (mask, xx), c in poly.items():
        if i in xx:
            pos = xx.index(i)
            d[mask, xx[:pos]+xx[pos+1:]] += c*xx.count(i)
    return clean(d)


def trace(poly):
    return times(4, {key: v for key, v in poly.items() if not key[0]})


AXES = tuple(range(4))
PLANES = tuple(combinations(AXES, 2))
ONE = mul()
G = [{(1 << i, ()): 1} for i in AXES]
Y = [{(0, (i,)): 1} for i in AXES]
Q = add(*(mul(y, y) for y in Y))
V = add(*(mul(g, y) for g, y in zip(G, Y)))
P = [mul(G[i], G[j]) for i, j in PLANES]


def exact_spin(out):
    check(mul(V, V) == Q, "square")
    for i, j in product(AXES, repeat=2):
        check(add(mul(G[i], G[j]), mul(G[j], G[i])) == times(2*(i == j), ONE), "Clifford")
        out["clifford"] += 1
    reflection = [[add(times(i == j, Q), times(-2, mul(Y[i], Y[j]))) for j in AXES]
                  for i in AXES]
    rotated = []
    for (i, j), plane in zip(PLANES, P):
        r = add(*(mul(add(mul(reflection[i][u], reflection[j][v]),
                           times(-1, mul(reflection[i][v], reflection[j][u]))), p)
                  for (u, v), p in zip(PLANES, P)))
        check(r == mul(Q, V, plane, V), ("two form", i, j))
        rotated.append(r)
        out["bivectors"] += 1

    def pair(row, middle):
        return times(3, add(*(mul(a, middle, b) for a, b in zip(row, rotated))))

    # Two extra powers of |y| in the reflected plane polynomial.
    # Vector term has denominator |y|^12, scalar term |y|^10.
    check(pair(P, V) == times(-18, mul(Q, Q, V)), "chi vector")
    check(not pair(P, ONE), "chi scalar")
    readings = {}
    for kind, mid in product(("S", "T"), ("vector", "scalar")):
        v = mid == "vector"
        power = 12 if v else 10
        pieces = []
        for mu in AXES:
            t = [G[j] if i == mu else times(-1, G[i]) if j == mu else {}
                 for i, j in PLANES]
            s = [mul(p, G[mu]) for p in P]
            for m, t0, p in zip(s, t, P):
                check(add(m, times(2, t0)) == mul(G[mu], p), "S current")
                out["current_entries"] += 1
            row = t if kind == "T" else s
            numerator = pair(row, V if v else ONE)
            if v:
                expected = times(-9 if kind == "T" else 0, mul(Q, Q, G[mu], V))
            else:
                expected = times(3 if kind == "T" else -6,
                                 mul(Q, add(times(4, mul(Y[mu], V)), times(-1, mul(Q, G[mu])))))
            check(numerator == expected, ("sink", kind, mid, mu))
            out["sink_polynomials"] += 1
            pieces.append(add(mul(Q, derivative(numerator, mu)),
                              times(-power, mul(Y[mu], numerator))))
        readings[kind, mid] = add(*pieces)
    for k in AXES:
        actual = [trace(mul(G[k], pair(P, V))), trace(readings["T", "vector"]),
                  trace(mul(G[k], readings["S", "scalar"])),
                  trace(mul(G[k], readings["T", "scalar"])), trace(readings["S", "vector"])]
        p = mul(Y[k], Q, Q)
        expected = [times(-72, p), times(144, mul(Q, Q, Q)), times(144, p), times(-72, p), {}]
        check(actual == expected, ("residues", k))
        out["traces"] += len(actual)
        check(add(actual[2], times(2, actual[0])) == {}, "bare slope")
        check(mul(actual[2], actual[1]) == times(20736, mul(Q, Q, Q, p)), "derivative")
        out["slope_identities"] += 1


def seams(out):
    for signs in product((-1, 1), repeat=4):
        if all(i == 1 for i in signs):
            continue
        for axis in AXES:
            for n in (4, 6, 8, 10):
                # Integer signed shifts on a full basis of point weights.
                def get(w, i):
                    a, b = divmod(i, n)
                    return (-1 if signs[axis] == -1 and a % 2 else 1)*w[b]

                for i, j in product(range(n), repeat=2):
                    a = [int(r == i) for r in range(n)]
                    b = [int(r == j) for r in range(n)]
                    left = sum(a[r]*(get(b, r+1)-get(b, r-1)) for r in range(n))
                    right = sum(b[r]*(get(a, r-1)-get(a, r+1)) for r in range(n))
                    check(left == right, (signs, axis, n, i, j))
                    out["summations_by_parts"] += 1
    diagonals = set(product((-1, 1), repeat=4))
    for perm in permutations(AXES):
        for eps in diagonals:
            image = {tuple(eps[i]*s[perm[i]] for i in AXES) for s in diagonals}
            check(image == diagonals, "diagonal orbit")
            out["axis_symmetries"] += 1
            for n in (3, 9, 81):
                for u in (1, 3):
                    e = tuple(n*s for s in eps)
                    check(all(t % 2 for t in e), "odd mesh")
                    for x in ((0, -1, 3, 2), (1, -1, 2, -3), (-5, 13, 19, -7)):
                        w = tuple(divmod(y, 2*u)[0] for y in x)
                        lhs = sum(z*t for z, t in zip(e, w)) % 2
                        check(lhs == sum(w) % 2, "seam law")
                        out["lift_signs"] += 1


def main():
    out = Counter()
    exact_spin(out)
    seams(out)
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()

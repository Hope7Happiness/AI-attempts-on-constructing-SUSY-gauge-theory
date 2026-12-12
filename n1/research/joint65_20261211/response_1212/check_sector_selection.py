"""Exact finite algebra tests for the overlap D12 sector-selection proof."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import prod

counts = Counter()


def check(section, condition):
    if not condition:
        raise AssertionError(section)
    counts[section] += 1


def check_reflection():
    # Two fixed labels have a symmetric Markov pair of binary observations.
    # The other two labels are exchanged by reflection. The fixed-label
    # minimum for |f|<=1 is min(0,r), by separating mean and difference.
    # For exchanged labels the minimum -1 is attained by opposite constants.
    tests = tuple(product((-1, 0, 1), repeat=2))
    parameters = [Q(-1), Q(-2, 3), Q(-1, 5), Q(0), Q(1, 4), Q(1)]
    for r in parameters:
        pair = {(i, j): (1 + r * (-1)**(i+j)) / 4
                for i, j in product(range(2), repeat=2)}
        check("reflection", sum(pair.values()) == 1 and min(pair.values()) >= 0)
        for f in tests:
            lhs = sum(pair[i, j] * f[i] * f[j] for i, j in pair)
            rhs = Q(sum(f), 2)**2 + r * Q(f[0]-f[1], 2)**2
            check("reflection", lhs == rhs and lhs >= min(r, 0))
        for s in parameters:
            for weights in ((1, 2, 3, 3), (5, 1, 0, 0), (0, 0, 1, 1)):
                # Common denominator clears every entry. Finite sign and zero
                # witnesses attain the minima derived over the full disk.
                den = 4 * r.denominator * s.denominator * sum(weights)
                matrix = [[0]*6 for _ in range(6)]
                for offset, param, w in [(0, r, weights[0]), (2, s, weights[1])]:
                    for i, j in product(range(2), repeat=2):
                        value = w * (1 + param * (-1)**(i+j)) * den / (4*sum(weights))
                        check("reflection", value.denominator == 1)
                        matrix[offset+i][offset+j] = value.numerator
                matrix[4][5] = matrix[5][4] = weights[2] * den // sum(weights)
                entries = [(i, j, w) for i, row in enumerate(matrix)
                           for j, w in enumerate(row) if w]
                check("reflection", sum(w for _, _, w in entries) == den)
                minimum = min(sum(w*f[i]*f[j] for i, j, w in entries)
                              for f in product((-1, 0, 1), repeat=6))
                rhs = Q(2*weights[2], sum(weights))
                rhs += (weights[0]*max(Q(0), -r)+weights[1]*max(Q(0), -s))/sum(weights)
                check("reflection", Q(-minimum, den) == rhs)
                # If observers cannot distinguish the two exchanged labels
                # their sector contribution is nonnegative.
                for f in (-1, 0, 1):
                    check("reflection", 2 * matrix[4][5] * f*f >= 0)


def check_weighted_ratios():
    for law in ((1, 1, 1), (1, 17, 29), (1, 500, 10000)):
        for h in product((Q(0), Q(1, 3), Q(1)), repeat=3):
            def integrate(values):
                return sum(x*y for x, y in zip(law, values)) / sum(law)
            p = integrate(h)
            if not p:
                continue
            for eps in [Q(1, 32), Q(1, 256), Q(1, 4096)]:
                for j, d in product(range(3), (-1, 1)):
                    g = list(h)
                    g[j] = min(Q(1), max(Q(0), h[j]+d*eps*p*sum(law)/law[j]))
                    q = integrate(g)
                    check("ratio", integrate([abs(x-y) for x, y in zip(g, h)]) <= eps*p)
                    check("ratio", q >= p*(1-eps) > 0)
                    # L1 difference controls all complex readings of modulus <=1.
                    error = integrate([abs(x/q-y/p) for x, y in zip(g, h)])
                    check("ratio", error <= 2*eps/(1-eps))
    # Reflection-symmetric insertion with exchanged labels 1 and 2.
    for a, b, c, x, y in product((Q(0), Q(1, 3), Q(1)), repeat=5):
        check("paired selector", abs(a*a-x*x)+2*abs(b*c-y*y) <=
              2*(abs(a-x)+abs(b-y)+abs(c-y)))


def check_plane_projections():
    # In F_2^4, offsets in distinct hyperplanes have a uniform sum.
    planes = [[x for x in range(16) if (x & n).bit_count() % 2 == 0]
              for n in range(1, 16)]
    for i, p in enumerate(planes):
        for j, q in enumerate(planes):
            distribution = Counter(x ^ y for x in p for y in q)
            expected = Counter({k: 8 for k in p} if i == j else
                               {k: 4 for k in range(16)})
            check("plane", distribution == expected)


def check_contact_signs():
    for k, l in product(range(5), repeat=2):
        for a, b in product(permutations(range(k)), permutations(range(l))):
            # Tags in actual two-list order E,A,E,A. Move each mixed pair
            # adjacent in its original orientation, one pair at a time.
            pairing = [(i, k+a[i]) for i in range(k)]
            pairing += [(2*k+i, 2*k+l+b[i]) for i in range(l)]
            crossings = sum(x < z < y < w for x, y in pairing for z, w in pairing)
            def sign(p):
                return prod(-1 if x > y else 1 for i, x in enumerate(p)
                            for y in p[i+1:])
            expected = (-1)**(k*l+(k+l)*(k+l-1)//2)*sign(a)*sign(b)
            check("contact", (-1)**crossings == expected)


if __name__ == "__main__":
    check_reflection()
    check_weighted_ratios()
    check_plane_projections()
    check_contact_signs()
    print(dict(counts))
    print("Total exact assertions:", sum(counts.values()))

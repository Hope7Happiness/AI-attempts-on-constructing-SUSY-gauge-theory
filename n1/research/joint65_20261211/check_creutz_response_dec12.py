"""Finite algebra and counting tests for the two 12 December pressure notes.

From the repository root with python3 -I -B. No extrapolation in these checks.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random


totals = Counter()


def require(tag, condition):
    if not condition:
        raise AssertionError(tag)
    totals[tag] += 1


def shift(x, i):
    y = list(x)
    y[i] += 1
    return tuple(y)


def box_edges(sides):
    for x in product(*map(range, sides)):
        for i, side in enumerate(sides):
            if x[i] + 1 < side:
                yield x, i


def tree_word(x):
    y = (0,) * len(x)
    word = []
    for i, steps in enumerate(x):
        for _ in range(steps):
            word.append((y, i))
            y = shift(y, i)
    return word


def update(current, e, sign):
    current[e] += sign
    if not current[e]:
        del current[e]


def face(current, x, i, j, s):
    update(current, (x, i), s)
    update(current, (shift(x, i), j), s)
    update(current, (shift(x, j), i), -s)
    update(current, (x, j), -s)


def boxes():
    for sides in product((2, 3, 4, 5), repeat=4):
        edges = set(box_edges(sides))
        tree = set()
        for x in product(*map(range, sides)):
            tree.update(tree_word(x))
        require("tree", len(tree) == prod(sides)-1)
        # One differing step moved across each later unit level.
        for x, i in edges:
            boundary = Counter(tree_word(x))
            update(boundary, (x, i), 1)
            for e in tree_word(shift(x, i)):
                update(boundary, e, -1)
            y, count = list(x), 0
            for j in reversed(range(i+1, 4)):
                while y[j]:
                    y[j] -= 1
                    face(boundary, tuple(y), i, j, 1)
                    count += 1
            require("tree_fill", not boundary and count <= 3*max(sides))
        # The forest of final axes and base-slice recursion need not be
        # the same gauge choice as used above. Reconstruct every non-tree
        # transverse edge in the triangular order.
        fixed = {(x, i) for x, i in edges if not any(x[i+1:])}
        known = fixed.copy()
        faces = set()
        for j in range(1, 4):
            for level in range(1, sides[j]):
                for x, i in edges:
                    if i >= j or any(x[j+1:]) or x[j] != level:
                        continue
                    y = list(x)
                    y[j] -= 1
                    y = tuple(y)
                    boundary = Counter()
                    face(boundary, y, i, j, 1)
                    require("triangle", set(boundary) - known == {(x, i)})
                    faces.add((y, i, j))
                    known.add((x, i))
        require("open_rank", known == edges and
                len(faces) == len(edges)-prod(sides)+1)


def dimensions():
    for d in range(1, 5):
        for sides in product(range(3, 10), repeat=d):
            count = 0
            for i in range(1, d):
                k = prod(sides[:i])
                count += i * k * (sides[i]-1) + k-1
            require("periodic_rank", count == (d-1)*(prod(sides)-1))
    for sides in [(12, (3, 3, 6)), (17, (5, 5, 7)), (35, (7, 7, 7, 7, 7))]:
        n, lengths = sides
        labels = [i for i, v in enumerate(lengths) for _ in range(v)]
        for length in range(1, min(lengths)):
            for x in range(n):
                kept = sum(all(labels[(x+j-h) % n] == labels[(x-h) % n]
                               for j in range(length+1)) for h in range(n))
                require("translated_partition", kept == n - len(lengths)*length)


def spectrum():
    rng = Random(731)
    for _ in range(3000):
        values = [rng.randrange(21) for i in range(rng.randint(1, 18))]
        values.append(1)
        largest = max(values)
        n = rng.randint(3, 25)
        sums_n = sum(v**n for v in values)
        sums_3 = sum(v**3 for v in values)
        require("spectral_bracket",
                largest**n <= sums_n <= largest**(n-3)*sums_3)
        # Multiplying all four endpoint estimates in any axis order
        # leaves the logarithmic plaquette factor only at the first.
        sizes = [rng.randrange(3, 50) for i in range(4)]
        rng.shuffle(sizes)
        coeff = Q(3, sizes[0]) * Q(9, 6*prod(sizes[1:]))
        require("surface", coeff == Q(9, 2*prod(sizes)))


def grid(n, cos2):
    """Exact doubled cosines, so no rounding of a periodic symbol."""
    area_momenta = list(product(range(n), repeat=2))
    inverse = {}
    for p, q in area_momenta:
        value = Q(0)
        for j, k in area_momenta:
            denominator = 8-cos2[p]-cos2[q]-cos2[j]-cos2[k]
            if denominator:
                value += Q(1, denominator)
        inverse[p, q] = value / n**4

    def cosine(k):
        return Q(cos2[k % n], 2)

    def green(x, y):
        return sum(v*cosine(x*p+y*q) for (p, q), v in inverse.items())

    def length_square(x, p):
        return sum(cosine((i-j)*p) for i in range(x) for j in range(x))

    def fourier(l, t):
        return Q(3, 2)*sum(
            v*((2-2*cosine(q*t))*length_square(l, p)
               +(2-2*cosine(p*l))*length_square(t, q))
            for (p, q), v in inverse.items())

    def parallel(l, t):
        return sum(green(i-j, 0)-green(i-j, t)
                   for i in range(l) for j in range(l))

    table = {}
    for l, t in product(range(1, n), repeat=2):
        table[l, t] = fourier(l, t)
        require("parallel_currents", table[l, t] ==
                3*(parallel(l, t)+parallel(t, l)))
    require("one_face", table[1, 1] == Q(3, 4)*(1-Q(1, n**4)))
    for l, t in product(range(1, n-1), repeat=2):
        def side(x, y):
            return sum(green(i, y)-green(i, y+1)
                       for i in range(-x, x+1))
        diff = table[l+1, t+1]-table[l+1, t]-table[l, t+1]+table[l, t]
        require("mixed_unit", diff == 3*(side(l, t)+side(t, l)))
        if l == t:
            require("square_factor", diff == 6*side(l, l))


def weights():
    for r in range(1, 1001):
        offsets = Counter(i-j for i in range(r+1) for j in [r])
        offsets.update(r-j for j in range(r))
        require("offsets", offsets == Counter(range(-r, r+1)))
        z = Q(r, r+1)
        require("fourier_difference", (1-z)/(1/z-z) == z/(1+z))
        # Derivative of y/(2(1+y^2)) + arctan(y)/2.
        require("primitive", (1-z*z)/(2*(1+z*z)**2)
                + 1/(2*(1+z*z)) == 1/(1+z*z)**2)
    # Exact exponents of R ignoring the explicit logarithms.
    require("action_chart", 5*Q(1, 12)-Q(1, 2) == -Q(1, 12))
    require("mixed_cost", Q(9, 2)-Q(144, 24) == -Q(3, 2))
    require("image_exclusion", 1-2*Q(3, 12) == Q(1, 2))


if __name__ == "__main__":
    boxes()
    dimensions()
    spectrum()
    grid(3, [2, -1, -1])
    grid(4, [2, 0, -2, 0])
    grid(6, [2, 1, -1, -2, -1, 1])
    weights()
    print(dict(totals))
    print(sum(totals.values()), "finite identities passed")

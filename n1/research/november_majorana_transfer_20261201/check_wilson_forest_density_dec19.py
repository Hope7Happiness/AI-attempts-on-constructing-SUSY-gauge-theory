"""Exact finite tests of the path order, root rules, weights and contacts."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial

tests = Counter()


def check(kind, valid):
    if not valid:
        raise AssertionError(kind)
    tests[kind] += 1


def step(site, i, n):
    out = list(site)
    out[i] = (out[i]+1) % n
    return tuple(out)


def composition():
    for b in (3, 9):
        n = 2*b
        root = (n-1, n-3, 2, 0)

        def walk(y, i, length):
            w = []
            for _ in range(length):
                w.append((y, i, (-1 if i == 0 and y[0] == n-1 else 1)))
                y = step(y, i, n)
            return y, w

        def composed(y, x, width):
            if width == 1:
                return y, [], F(1)
            d = width//3
            path = []
            for i, r in enumerate(x):
                for _ in range(r//d):
                    y, block = walk(y, i, d)
                    path += block
            end, tail, sq_weight = composed(y, tuple(r % d for r in x), d)
            return end, path+tail, sq_weight/243

        for x in product(range(b), repeat=4):
            y, path, value = composed(root, x, b)
            z, direct = root, []
            d = b//3
            while d:
                for i in range(4):
                    z, more = walk(z, i, (x[i]//d % 3)*d)
                    direct += more
                d //= 3
            check("ordered products", direct == path and y == z)
            check("thermal seam", sum(s < 0 for _, _, s in path) == int(x[0] > 0))
            check("squared weight", value == F(1, b**5))


def roots():
    for n in (2, 3, 4):
        points = list(product(range(n), repeat=4))
        incoming = {y: [] for y in points}
        for x in points:
            targets = [step(x, i, n) for i in range(4)]
            check("four distinct", len(set(targets)) == 4 and x not in targets)
            for y in targets:
                incoming[y].append(x)
        for y, sources in incoming.items():
            check("four origins", len(sources) == len(set(sources)) == 4)
            # Active representation on each of four incoming edges, the
            # outgoing bundle and the root contribution of local triplets.
            for bits in product((0, 1), repeat=6):
                if not any(bits[:4]) or sum(bits) == 1:
                    continue
                i = bits.index(1)
                partners = [x for j, x in enumerate(sources) if bits[j] and j != i]
                if bits[4] or bits[5]:
                    partners.append(y)
                check("partner", partners and sources[i] not in partners)
    for p in range(1, 13):
        check("clusters", F(-5*p, 2) + 4*(p//2) == F(-p, 2)-2*(p % 2))
        check("anchored", F(-5*p, 2) + 4*((p-1)//2) == F(-p, 2)-4+2*(p % 2))
        for i in range(101):
            theta = F(i, 200)
            check("tag exponent", -p*(F(1, 2)-theta)-2*(p % 2) <= -1+2*theta)
            check("Fourier exponent", -p*(F(1, 2)-theta)-4+2*(p % 2)+theta <= -1+2*theta)


def plus(*args):
    a = Counter()
    for value in args:
        a.update(value)
    return {k: v for k, v in a.items() if v}


def scale(c, poly):
    return {k: c*v for k, v in poly.items() if c*v}


def mul(left, right):
    out = Counter()
    for i, u in left.items():
        for j, v in right.items():
            if i & j:
                continue
            inversions = sum((i >> (p+1)).bit_count() for p in range(j.bit_length()) if j >> p & 1)
            out[i | j] += u*v*(-1)**inversions
    return {k: v for k, v in out.items() if v}


def expo(poly):
    power = {0: F(1)}
    terms = []
    for n in range(7):
        terms.append(scale(F(1, factorial(n)), power))
        power = mul(power, poly)
    check("terminating", not power)
    return plus(*terms)


def skew(x, y):
    return plus(*(scale((-1)**i, mul(x[i], y[i ^ 1])) for i in range(4)))


def contacts():
    # chi, means, left sources in separate sets of four exterior generators.
    # C = diag(epsilon,epsilon), Pf(C)=1, C inverse = -C.
    def group(start):
        return [{1 << i: F(1)} for i in range(start, start+4)]
    chi, means, z = (group(i) for i in (0, 4, 8))
    diff = [plus(x, scale(-1, m)) for x, m in zip(chi, means)]
    for j in range(1, 15):
        b = 3**j
        c = F(b-1, 2*b)
        check("composition of contact", F(1, 3)+c/3 == F(3*b-1, 6*b))
        kernel = scale(c**2, expo(scale(-1/(2*c), skew(diff, diff))))
        factored = mul(scale(c**2, expo(scale(-1/(2*c), skew(chi, chi)))),
                       expo(plus(scale(1/c, skew(chi, means)),
                                 scale(-1/(2*c), skew(means, means)))))
        check("unintegrated", kernel == factored)
        coupled = mul(expo(plus(*(mul(x, y) for x, y in zip(z, chi)))), kernel)
        integrated = {k ^ 15: v for k, v in coupled.items() if k & 15 == 15}
        expected = mul(expo(scale(c/2, skew(z, z))),
                       expo(plus(*(mul(x, y) for x, y in zip(z, means)))))
        check("left-source signs", expected == integrated)
        check("unit integral", integrated[0] == 1)


if __name__ == "__main__":
    composition()
    roots()
    contacts()
    print(dict(tests))
    print(sum(tests.values()), "exact checks passed")

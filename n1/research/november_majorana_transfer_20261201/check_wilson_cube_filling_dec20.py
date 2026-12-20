"""Finite tests for the SU(2) spatial cube filling, issue 270."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

counts = Counter()


def check(key, predicate):
    if not predicate:
        raise AssertionError(key)
    counts[key] += 1


# Elements of the unit quaternions, using rational coordinates.
one = (1, 0, 0, 0)
basis = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
pool = basis + tuple(tuple(F(x, 5) for x in p)
                     for p in ((3, 4, 0, 0), (0, -3, 4, 0), (4, 0, 0, 3)))
rng = Random(270)


def mul(q, r):
    w, x, y, z = q
    u, f, g, h = r
    return (w*u - x*f - y*g - z*h, w*f + x*u + y*h - z*g,
            w*g + y*u + z*f - x*h, w*h + z*u + x*g - y*f)


def inv(q):
    return (q[0], -q[1], -q[2], -q[3])


def chain(items):
    q = one
    for x in items:
        q = mul(q, x)
    return q


def cost(q):
    return 1 - q[0]


def edges(path):
    return zip(path, path[1:] + path[:1])


def quad(x, y, d):
    return [(x, y), (x+d, y), (x+d, y+d), (x, y+d)]


def reverse_if_needed(p, q, table):
    return table[p, q] if p < q else inv(table[q, p])


def face_grid(n):
    nodes = list(product(range(n + 1), repeat=2))
    links = {(p, q): rng.choice(pool) for p in nodes for q in
             ((p[0]+1, p[1]), (p[0], p[1]+1)) if max(q) <= n}
    gauges = {p: rng.choice(pool) for p in nodes}

    def line(p, q):
        d = max(abs(p[i] - q[i]) for i in range(2))
        pts = [tuple(p[i] + j * (q[i] - p[i]) // d for i in range(2))
               for j in range(d + 1)]
        return chain(reverse_if_needed(a, b, links) for a, b in zip(pts, pts[1:]))

    def loop(x, y, d):
        return chain(line(p, q) for p, q in edges(quad(x, y, d)))

    energy = {(x, y): cost(loop(x, y, 1)) for x, y in product(range(n), repeat=2)}
    for j in range(n.bit_length()):
        d = 1 << j
        for x, y in product(range(0, n, d), repeat=2):
            ps = quad(x, y, d)
            a = loop(x, y, d)
            transformed = []
            for p, q in edges(ps):
                u = line(p, q)
                check("edge reversal", mul(u, line(q, p)) == one)
                transformed.append(chain((gauges[p], u, inv(gauges[q]))))
                if d > 1:
                    m = tuple((i+k)//2 for i, k in zip(p, q))
                    check("radial trapezoid", chain(
                        (line(p, m), line(m, q), one, line(q, p), one)) == one)
            check("frame order", chain(transformed) ==
                  chain((gauges[ps[0]], a, inv(gauges[ps[0]]))))
            small = sum(energy[x+i, y+k] for i, k in product(range(d), repeat=2))
            check("squared chord", cost(a) <= d*d*small)
            check("chord identity", sum((u-v)**2 for u, v in zip(a, one)) == 2*cost(a))
            if d > 1:
                b = d//2
                sides = []
                for p, q in edges(ps):
                    m = tuple((i+k)//2 for i, k in zip(p, q))
                    sides += [[(p, 0), (m, 0), (q, 0), (q, 1), (p, 1)]]
                shell = [[(p, 0) for p in reversed(quad(u, v, b))]
                         for u, v in product((x, x+b), (y, y+b))]
                shell += [[(p, 1) for p in ps]] + sides
                incidence = Counter(e for face in shell for e in edges(face))
                check("oriented sphere", all(incidence[u, v] == incidence[v, u] == 1
                                              for u, v in incidence))
                check("Euler count", len({u for u, v in incidence}) -
                      len(incidence)//2 + len(shell) == 2)


def run():
    check("order witness", mul(basis[1], basis[2]) != mul(basis[2], basis[1]))
    for u, v in product(pool, repeat=2):
        check("unit", mul(u, inv(u)) == one)
        check("product bound", cost(mul(u, v)) <= 2*(cost(u)+cost(v)))
    for n in (1, 2, 4, 8, 16):
        for _ in range(3):
            face_grid(n)
    for j in range(18):
        n = 2**j
        ds = [2**i for i in range(j+1)]
        for d in ds[:-1]:
            check("layer count", 6 * (n//(2*d))**2 * 4 == 6*(n//d)**2)
            t = F(2*n-d+1, 2*n)
            s = F(2*n-2*d+1, 2*n)
            check("height", n*(t-s)/2 == F(d, 4) and 1 >= t > s >= F(1, 2))
        for e in [F(0), F(12*n*n)] + [F(2)**i for i in range(-50, 2*j+5)]:
            val = sum(min(d*e, F(n*n, d**3)) for d in ds)
            check("geometric sum", val**4 <= 4**4*n*n*e**3)
    print(dict(counts))
    print("PASS", sum(counts.values()))


if __name__ == "__main__":
    run()

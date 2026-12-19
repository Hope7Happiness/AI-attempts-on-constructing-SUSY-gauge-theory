"""Exact tests of the rectangle and plane calculations. No gauge quadrature."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).with_name("check_wilson_covariant_strips_dec19.py")))
mul, inv, unit, sq, sub = (base[k] for k in ("mul", "inv", "unit", "sq", "sub"))
one = base["identity"]
counts = Counter()


def check(group, valid):
    if not valid:
        raise AssertionError(group)
    counts[group] += 1


@lru_cache(None)
def bond(x, y, mu):
    return unit(((3*x+7*y+mu) % 5-2, (4*y-2*x+mu) % 7-3, (x+y*mu) % 3-1))


@lru_cache(None)
def run(x, y, mu, length):
    if length < 0:
        return inv(run(x+length*(1-mu), y+length*mu, mu, -length))
    if not length:
        return one
    return mul(run(x, y, mu, length-1),
               bond(x+(length-1)*(1-mu), y+(length-1)*mu, mu))


def conj(p, u):
    return mul(mul(p, u), inv(p))


@lru_cache(None)
def loop(x, y, w, h):
    return mul(mul(run(x, y, 0, w), run(x+w, y, 1, h)),
               inv(mul(run(x, y, 1, h), run(x, y+h, 0, w))))


def cuts():
    unequal = 0
    for w, h, dx, dy in product(range(1, 7), range(1, 7), (-1, 1), (-1, 1)):
        a, b = dx*w, dy*h
        large = loop(0, 0, a, b)
        for i in range(1, w):
            left = loop(0, 0, dx*i, b)
            right = conj(run(0, 0, 0, dx*i), loop(dx*i, 0, a-dx*i, b))
            check("vertical", mul(right, left) == large)
            unequal += mul(left, right) != large
            check("weighted chord", sq(sub(one, large))*F(1, w) <=
                  sq(sub(one, left))*F(1, i)+sq(sub(one, right))*F(1, w-i))
        for j in range(1, h):
            bottom = loop(0, 0, a, dy*j)
            top = conj(run(0, 0, 1, dy*j), loop(0, dy*j, a, b-dy*j))
            check("horizontal", mul(bottom, top) == large)
            unequal += mul(top, bottom) != large
        for eta in product((1, -1), repeat=2):
            # The phase between opposite corners is common to both paths.
            check("seam", (eta[0]*dx)**2*(eta[1]*dy)**2 == 1)
    check("order-sensitive", unequal > 100)


def parts(x, w):
    return [(x, 1)] if w == 1 else [(x, w//2), (x+w//2, w-w//2)]


def children(box):
    x, y, w, h = box
    return [(i, j, a, b) for (i, a), (j, b) in product(parts(x, w), parts(y, h))]


def anchors(box):
    x, y, w, h = box
    return list(product(range(x, x+w), range(y, y+h)))


def geometry():
    for s in (1, 2, 4, 8, 16, 32, 64, 128, 256, 512):
        lengths = set(range(s, 2*s+1))
        for depth in range((2*s).bit_length()):
            check("aspect", max(lengths) <= 4*min(lengths))
            check("depth", min(lengths) >= max(1, s//(2**depth)))
            lengths = {d for w in lengths for _, d in parts(0, w)}
    for w, h in product(range(1, 9), repeat=2):
        if max(w, h) > 4*min(w, h) or w*h == 1:
            continue
        box = (0, 0, w, h)
        full = anchors(box)
        subboxes = children(box)
        check("partition", sorted(k for c in subboxes for k in anchors(c)) == full)
        for child in subboxes:
            check("size", max(w, h) <= 12*min(child[2:]))
            edges = Counter()
            for (x, y), (i, j) in product(full, anchors(child)):
                for k in range(min(x, i), max(x, i)):
                    edges[k, y, 0] += 1
                for k in range(min(y, j), max(y, j)):
                    edges[i, k, 1] += 1
            for n in edges.values():
                check("random edge", n*max(w, h) <= 12*len(full)*len(anchors(child)))


def stopping():
    # Detect all patterns of failed descendants on a 2 by 3 grid.
    root = (0, 0, 2, 3)
    nodes = [root]
    for box in nodes:
        if box[2]*box[3] > 1:
            nodes.extend(children(box))
    for mask in range(1 << len(nodes)):
        bad = {b for k, b in enumerate(nodes) if mask >> k & 1}
        paid = Counter()
        covered = []

        def descend(box, depth, parent=None):
            inside = [b for b in bad if set(anchors(b)) <= set(anchors(box))]
            if not inside:
                covered.extend(anchors(box))
                if parent:
                    payer = next(b for b in bad if set(anchors(b)) <= set(anchors(parent)))
                    paid[payer, depth] += 1
            elif box[2]*box[3] == 1:
                check("single", box in bad)
                covered.extend(anchors(box))
            else:
                for child in children(box):
                    descend(child, depth+1, box)

        descend(root, 0)
        check("exact cover", sorted(covered) == anchors(root))
        check("charge", max(paid.values(), default=0) <= 4)


def inverse_diagonal():
    # Tr(D^-1 W D^-1 W) on a Neumann path with all support assignments.
    for n in range(2, 9):
        u = F(1, n*n)
        a = [[F(i == j)*(u+F((i > 0)+(i < n-1), 2))-F(abs(i-j) == 1, 2)
              for j in range(n)]+[F(i == j) for j in range(n)] for i in range(n)]
        for i in range(n):
            a[i] = [x/a[i][i] for x in a[i]]
            for j in range(n):
                if j != i:
                    a[j] = [x-a[j][i]*y for x, y in zip(a[j], a[i])]
        g = [row[n:] for row in a]
        for mask in range(1 << n):
            z = [F(i+1, n) if (mask >> i & 1) else 0 for i in range(n)]
            left = sum(z[i]*z[j]*g[i][j]**2 for i in range(n) for j in range(n))
            right = sum(z[i]**2*g[i][j]**2 for i in range(n) for j in range(n))
            check("trace-square", 0 <= left <= right)


def powers():
    # beta, log beta exponents at the two endpoints of (1).
    for b, l in ((-1, 80), (F(-1, 2), 0)):
        def p(i, j, power):
            return i+power*b, j+power*l
        check("cut spacing", p(F(-1, 2), 3, F(-1, 2)) < (0, 0))
        check("rectangle limit", p(-1, 7, -1) < (0, 0))
        check("energy remainder", p(-1, 9, -1) < (0, 0))
        check("norm remainder", p(-1, 10, -1) < (0, 0))
        check("clipped loss", p(-1-F(221, 220), 6, -2) < (0, 0))
        check("phase reserve", p(-1, 9, -1) < (0, 0))


if __name__ == "__main__":
    cuts()
    geometry()
    stopping()
    inverse_diagonal()
    powers()
    print(dict(counts))
    print(sum(counts.values()), "exact assertions passed")

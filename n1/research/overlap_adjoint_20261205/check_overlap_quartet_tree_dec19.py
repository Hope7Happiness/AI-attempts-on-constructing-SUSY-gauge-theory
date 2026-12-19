"""Exact finite algebra for the moving word, masks, and actual tree shape."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import prod
from random import Random

counts = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError(label)
    counts[label] += 1


def paths(width):
    # Coarse to fine. One composed path to each offset of the terminal cell.
    steps = []
    l = width
    while l > 1:
        l //= 3
        steps.append(l)
    root = (0,)*4
    result = {}
    parent = {}
    for x in product(range(width), repeat=4):
        y = root
        path = []
        for h in steps:
            for axis, coord in enumerate(x):
                for _ in range((coord//h % 3)*h):
                    next_y = tuple(v+(j == axis) for j, v in enumerate(y))
                    parent.setdefault(next_y, y)
                    check("one parent", parent[next_y] == y)
                    path.append((y, next_y))
                    y = next_y
        check("actual endpoint", y == x and len(path) == sum(x))
        result[x] = path
    check("tree edge count", len(parent) == width**4-1 and root not in parent)
    return result


def segments(walks, marks, L):
    children = defaultdict(set)
    for mark in marks:
        for u, v in walks[mark]:
            children[u].add(v)
    root = (0,)*4
    vertices = {x for x in children if len(children[x]) > 1} | set(marks) | {root}
    neighbors = defaultdict(set)
    edge_count = 0
    lengths = []
    for u in vertices:
        for v in children[u]:
            length = 1
            while v not in vertices:
                v, = children[v]
                length += 1
            if length < L:
                neighbors[u].add(v)
                neighbors[v].add(u)
            edge_count += 1
            lengths.append(length)
    check("compression", edge_count == len(vertices)-1 and
          edge_count <= 3*len(marks) and sum(lengths) == sum(map(len, children.values())))
    todo = set(vertices)
    isolated = False
    while todo:
        stack = [todo.pop()]
        comp = set(stack)
        while stack:
            for v in neighbors[stack.pop()]:
                if v in todo:
                    todo.remove(v)
                    stack.append(v)
                    comp.add(v)
        group = [x for x in marks if x in comp]
        isolated |= len(group) == 1
        for x, y in combinations(group, 2):
            check("component diameter",
                  sum(abs(a-b) for a, b in zip(x, y)) <= 3*len(marks)*L)
    if not isolated:
        for j, x in enumerate(marks):
            check("survivor has neighbor", any(
                i != j and sum(abs(a-b) for a, b in zip(x, y)) <= 3*len(marks)*L
                for i, y in enumerate(marks)))


# Quaternion multiplication in the convention (a,b,c,d)=a+b i+c j+d k.
def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def dagger(x):
    return (x[0], -x[1], -x[2], -x[3])


def add(*xs):
    return tuple(map(sum, zip(*xs)))


one = (1, 0, 0, 0)
axes = [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]


def scale(a, x):
    return tuple(a*y for y in x)


def conjugate(x, y):
    return mul(mul(x, y), dagger(x))


def power(x, n):
    r = one
    for _ in range(n):
        r = mul(r, x)
    return r


def prefix():
    # Arbitrary integer velocities at an orbit point. Discrete quaternion
    # rotation checks the exact group composition, not just its derivative.
    for X in axes:
        rotation = add(scale(F(3, 5), one), scale(F(4, 5), X))
        for n in range(1, 8):
            for k in range(8):
                base = one
                changed = one
                derivative = (0,)*4
                total = 0
                for j in range(n):
                    U = add(scale(F(5, 13), one), scale(F(12, 13), axes[(2*j+k) % 3]))
                    speed = (j*k+j+2*k) % 4
                    Y = conjugate(dagger(base), X)
                    dU = mul(scale(speed, Y), U)
                    actual = mul(conjugate(dagger(base), power(rotation, speed)), U)
                    derivative = add(mul(derivative, U), mul(base, dU))
                    base = mul(base, U)
                    changed = mul(changed, actual)
                    total += speed
                    check("prefix derivative", derivative == mul(scale(total, X), base))
                    check("prefix rotation", changed == mul(power(rotation, total), base))
                    check("fixed axis", conjugate(dagger(changed), X) ==
                          conjugate(dagger(base), X))
    # A lone adjoint vector has no singlet even for the four half-turn lifts.
    for x in axes:
        check("one-leg invariant", add(*(conjugate(u, x) for u in [one]+axes)) == (0,)*4)


def schur():
    # Six-coordinate real cube. Project a quadratic onto a mixed term.
    for i, j in product(range(3), range(3, 6)):
        for d in range(3):
            for idx in combinations_with_replacement(range(6), d):
                exp = Counter((i, j)+idx)
                moment = prod(F(1, t+1) if t % 2 == 0 else F(0)
                              for t in exp.values())
                check("two-link moment", moment == (F(1, 9) if idx == (i, j) else 0))
    for n in (96, 288, 864, 2592):
        V = n**4
        for beta in (2, 3, 7, 79):
            h = F(1, beta)
            check("fiber price", (h**6/n**2)/(h**10/V**2) == n**6*beta**4)
            for ell in (2, 3, 5):
                check("second opening", n**6*beta**4*F(ell**4, V)**2
                      == F(ell**8*beta**4, n**2))
                check("first opening", n**2*beta*F(ell**4, V)**2
                      == F(ell**8*beta, n**6))
            for low in (0, F(1, V), F(1, n)):
                for u, w in product((F(0), F(1, V), F(1, 4), F(1)), repeat=2):
                    b = n//32
                    X = 2*(u+w)
                    check("saturation", u*w/b**2 <= 64*X**2/n**2)
                    check("one pair", low*(u+w)/b <= 16*low*X/n)
    # Every differentiated score term beyond the score itself.
    for k in range(1, 129):
        check("score power", 4+2*k <= 3*(k+1))
        check("log determinant power", 2*k <= 4+2*(k-1))
    for p in range(1, 20):
        for v in product((F(0), F(1, 8), F(1, 2), F(1)), repeat=4):
            near = sum(v[i]*v[j] for i, j in product(range(4), repeat=2)
                       if abs(i-j) <= p)
            check("local pair", near <= min(4, 2*p+1)*sum(x*x for x in v))


if __name__ == "__main__":
    schur()
    prefix()
    rng = Random(305)
    for b in (3, 9):
        walks = paths(b)
        all_sites = sorted(walks)
        for q in range(1, 6):
            for L in (1, 2, 3, 5, 9):
                for _ in range(150):
                    points = [rng.choice(all_sites) for _ in range(2*q)]
                    segments(walks, points, L)
                segments(walks, [(0,)*4]*(2*q), L)
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")

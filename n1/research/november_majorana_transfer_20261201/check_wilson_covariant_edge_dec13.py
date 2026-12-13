"""Exact checks of box, tree, curl and edge arguments at finite sizes."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

count = 0


def check(value):
    global count
    if not value:
        raise AssertionError(count)
    count += 1


def step(x, i, n=None, sign=1):
    y = list(x)
    y[i] += sign
    if n is not None:
        y[i] %= n
    return tuple(y)


axes = range(4)
planes = list(combinations(axes, 2))


def faces():
    for sizes in [(3, 4, 5, 6), (5, 5, 5, 5), (6, 8, 7, 9)]:
        sites = list(product(*map(range, sizes)))
        tree = set()
        for x in sites[1:]:
            i = max(j for j in axes if x[j])
            tree.add((step(x, i, sign=-1), i))
        check(len(tree)+1 == prod(sizes))
        opposite = dict.fromkeys(sites, 0)
        for i, j in planes:
            used = [set(), set()]
            for x in sites:
                if x[i]+1 == sizes[i] or x[j]+1 == sizes[j]:
                    continue
                edges = {(x, i), (x, j), (step(x, i), j), (step(x, j), i)}
                check(bool(edges-tree))
                color = (x[i]+x[j]) % 2
                check(not (used[color] & edges))
                used[color].update(edges)
                opposite[step(step(x, i), j)] += 1
            check(min(map(len, used)) >= len(sites))
        check(max(opposite.values()) == 6)


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def square(v):
    return dot(v, v)


def curl():
    # Noncommuting signed permutation rotations of the three colors.
    n = 4
    points = list(product(range(n), repeat=4))
    v = {x: (x[0]-3*x[2], x[1]+x[3]+1, 2*x[0]-x[1]*x[2]) for x in points}
    for seam in product((1, -1), repeat=4):
        def move(x, i, w, star=False):
            s = seam[i] if x[i] == n-1 else 1
            k = (sum(x)+i+x[(i+1) % 4]) % 3
            eps = (s, -s, -s) if (sum(x)+i) % 2 else (s, s, s)
            if star:
                return tuple(eps[(j-k) % 3]*w[(j-k) % 3] for j in range(3))
            return tuple(eps[j]*w[(j+k) % 3] for j in range(3))

        def shift(u, i, star=False):
            if star:
                return {step(x, i, n): move(x, i, u[x], True) for x in points}
            return {x: move(x, i, u[step(x, i, n)]) for x in points}

        def diff(u, i, star=False):
            r = shift(u, i, star)
            return {x: sub(u[x], r[x]) for x in points}

        def inner(a, b):
            return sum(dot(a[x], b[x]) for x in points)

        A = [diff(v, i) for i in axes]
        for i in axes:
            check(shift(shift(v, i), i, True) == v)
        left = 0
        for i, j in planes:
            first, second = diff(A[j], i), diff(A[i], j)
            for x in points:
                y, z = step(x, i, n), step(x, j, n)
                w = v[step(y, j, n)]
                a = move(x, i, move(y, j, w))
                b = move(x, j, move(z, i, w))
                check(sub(first[x], second[x]) == sub(a, b))
                check(square(sub(w, move(z, i, move(x, j, a, True), True)))
                      == square(sub(a, b)))
                left += square(sub(a, b))
        for trial in range(2):
            if trial:
                # Auxiliary array with removed vertices.
                for x in points:
                    if (x[1]+x[2]) % 3 == 1 or x[0] == 0:
                        for i in axes:
                            A[i][x] = (0, 0, 0)
            grad = [[diff(A[j], i) for j in axes] for i in axes]
            total = sum(square(sub(grad[i][j][x], grad[j][i][x]))
                        for i, j in planes for x in points)
            if not trial:
                check(left == total)
            diagonal = sum(inner(a, a) for row in grad for a in row)
            check(diagonal <= 16*sum(inner(a, a) for a in A))
            D = [diff(A[i], i, True) for i in axes]
            div2 = sum(inner(a, b) for a, b in product(D, D))
            comm = 0
            for i, j in product(axes, repeat=2):
                comm += inner(A[j], diff(D[i], j))-inner(A[j], diff(grad[j][i], i, True))
            check(total == diagonal-div2+comm)


def constants():
    check(F(6, 60*32) == F(1, 320))
    for j in range(1, 80):
        eps = F(1, 60+j)
        lam = 100*eps
        check(-lam*(F(1, 60)-eps/4)+lam*lam/1800+lam*(F(1, 60)-eps/2) < 0)
        check(32*F(1, 320+j) < F(1, 10))
    for n in range(2, 100):
        g = F(1, n**4)
        check(g**2*n**6 == F(1, n**2))
        check(g**3*g**8 == g**11)


if __name__ == "__main__":
    faces()
    curl()
    constants()
    print("Wilson covariant edge:", count, "exact assertions passed")

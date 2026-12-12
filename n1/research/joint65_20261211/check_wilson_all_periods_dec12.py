"""Exact finite tests for the all-period Wilson estimates. Standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

checks = Counter()


def check(name, value):
    assert value, name
    checks[name] += 1


def volume():
    for N in range(36, 1201):
        n = 2*(N//8)
        sizes = Counter({5: N-4*n, 4: 5*n-N})
        check("positive lengths", min(sizes.values()) >= 0 and n % 2 == 0)
        check("slabs", sum(sizes.values()) == n)
        V = M = S = 0
        for d in product(sizes, repeat=4):
            mult = prod(sizes[j] for j in d)
            V += mult*prod(k*n for k in d)
            M += mult*d[0]
            S += mult*sum(prod(n*d[j] for j in range(4) if j != i)
                          for i in range(4))
        check("replicated volumes", V == n**4*N**4)
        check("marks", M == N*n**3)
        check("surface", S == 4*n**4*N**3)


def geometry():
    # A two-slab quotient retains both reflection parities in each axis.
    for d in product((4, 5), repeat=4):
        for a, b in combinations(range(4), 2):
            c = next(i for i in range(1, 4) if i not in (a, b))

            def shift(x, i):
                return tuple((z+(i == j)) % (2*d[j]) for j, z in enumerate(x))

            def face(x, i, j):
                return x, tuple(sorted((i, j)))

            layers = []
            for t in range(d[0]):
                marks = set()
                for par in product((0, 1), repeat=4):
                    # Time placement is a slice or a crossing, both reverse.
                    x = (2*d[0]-1-t if par[0] else t,)
                    x += tuple(2*d[i]-1-int(i in (a, b)) if par[i] else 1
                               for i in range(1, 4))
                    marks.add(face(x, a, b))
                layers.append(marks)
            for mask in range(1, 1 << d[0]):
                marks = set().union(*(s for i, s in enumerate(layers)
                                      if (mask >> i) & 1))
                check("marks after reflection", len(marks) == 16*mask.bit_count())
                used = Counter()
                for x, _ in marks:
                    used.update((face(shift(x, c), a, b), face(x, a, c),
                                 face(shift(x, b), a, c), face(x, b, c),
                                 face(shift(x, a), b, c)))
                check("other faces retained", set(used).isdisjoint(marks))
                check("overlap count", max(used.values()) <= 2)


def mul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in zip(*b))
                 for row in a)


def word(letters):
    r = ((1, 0), (0, 1))
    for t in letters:
        r = mul(r, t)
    return r


def tr(a):
    return a[0][0]+a[1][1]


def cuts():
    # Half of the unmarked factor and two symmetric marked factors.
    for h in (((3, 1), (1, 2)), ((1, 0), (0, 2))):
        for m in ((((1, 2), (2, 1)), ((-3, 2), (2, 0))),
                  (((2, 1), (1, 2)), ((0, 0), (0, 3)))):
            for d in (4, 5):
                for bits in product((0, 1), repeat=d):
                    A = [word((h, m[i], h)) for i in bits]
                    W = word(A)
                    check("reflected operator", word(reversed(A)) == tuple(zip(*W)))
                    check("time cut", tr(W) == tr(word(word((h, h, m[i]))
                                                      for i in bits)))
                    check("cyclic seam", tr(W) == tr(word(A[1:]+A[:1])))


def tree():
    for R in (1, 2, 3, 4):
        for d in product((R, 2*R), repeat=3):
            used = Counter()
            for x in product(*(range(s) for s in d)):
                for i in range(3):
                    if x[i]+1 == d[i]:
                        continue
                    charges = []
                    y = list(x)
                    for j in reversed(range(i+1, 3)):
                        while y[j]:
                            y[j] -= 1
                            charges.append((tuple(y), i, j))
                    check("sort length", len(charges) <= 4*R)
                    check("internal", all(y[i]+1 < d[i] and y[j]+1 < d[j]
                                          for y, i, j in charges))
                    used.update(charges)
            check("translation average", sum(used.values()) <= 12*R*prod(d))


def moment():
    # Compare both sides of the radical inequality by rational squaring.
    for l in range(81):
        c = l+F(3, 2)
        check("Casimir shift", c*c-l*(l+2) == l+F(9, 4))
        for b in (4, 11, 64, 97, 10000):
            high = b+c*c/(2*b)
            low = high-c**4/(8*b**3)
            check("square root", max(0, low)**2 <= b*b+c*c <= high**2)


if __name__ == "__main__":
    volume()
    geometry()
    cuts()
    tree()
    moment()
    print(dict(checks))
    print("Total", sum(checks.values()))

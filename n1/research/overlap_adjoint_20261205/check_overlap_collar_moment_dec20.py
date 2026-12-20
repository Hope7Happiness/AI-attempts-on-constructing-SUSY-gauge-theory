"""Exact finite tests for the unrestricted inverse-margin calculation."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
from random import Random

counts = Counter()


def check(tag, ok):
    assert ok, tag
    counts[tag] += 1


# x + y sqrt(5)
def add(u, v):
    return u[0]+v[0], u[1]+v[1]


def mul(u, v):
    return u[0]*v[0]+5*u[1]*v[1], u[0]*v[1]+u[1]*v[0]


def scale(c, u):
    return c*u[0], c*u[1]


def pos(u):
    x, y = u
    if y == 0 or x == 0 or x*y > 0:
        return x+y > 0
    return x*x > 5*y*y if x > 0 else x*x < 5*y*y


def exponents():
    one = (1, 0)
    a = (F(-1, 2), F(1, 2))
    gap = (-2, 1)
    b = add(one, scale(-1, a))
    check("quadratic", mul(a, a) == b)
    check("pressure", mul(a, b) == gap)
    check("finite", mul(add((2, 0), a), b) == one)
    check("boundary", add(one, scale(-2, b)) == gap)
    check("log powers", pos(add(one, scale(-1, a))))
    exponent = add(one, scale(F(-1, 4), gap))
    check("rank", exponent == (F(3, 2), F(-1, 4)))
    for n in range(2, 10001):
        p = F(n+1, n)
        q = add(one, scale(-p, exponent))
        check("strict", pos(q) == (5*(n+1)**2 > (2*n+6)**2))
        check("window", pos(q) == (n >= 16))
    check("endpoint fails", not pos(add(one, scale(F(-17, 16)*F(101, 100), exponent))))


def split():
    rng = Random(620305)
    # One active root with arbitrary marks. Include every unaffected root in the counts.
    roots = 32**4
    for j in range(2, 19):
        L = 3**j
        N = 32*L
        for M in (1, 2, 9, 33, 128):
            points = [tuple(rng.randrange(L) for _ in range(4)) for _ in range(M)]
            leaves = Counter({L: roots})
            d = L
            while d > 9:
                occ = {tuple(p//d for p in v) for v in points}
                leaves[d] -= len(occ)
                leaves[d//3] += 81*len(occ)
                d //= 3
            check("partition", sum(n*l**4 for l, n in leaves.items()) == N**4)
            check("count", all(n <= roots*M and n*l**4 <= N**4
                               for l, n in leaves.items()))
            missing = sum(n*(6*l**4-6*(l-1)**2*l*l) for l, n in leaves.items())
            internal = sum(n*6*(l-1)**2*l*l for l, n in leaves.items())
            cost = sum(n*l**3 for l, n in leaves.items())
            check("additive", missing+internal == 6*N**4)
            check("seams", 0 <= missing <= 12*cost)
            check("even", all(N % (2*l) == 0 for l in leaves))
            check("surface", cost**4 <= 100**4*N**12*M)
            check("end", d == 9 and len({tuple(p//d for p in v)
                                         for v in points}) <= M)
    for N in (4, 6, 8):
        # Geometric crossing count in a nonuniform periodic partition.
        def cell(x):
            high = tuple(y//(N//2) for y in x)
            if any(high):
                return high
            return x+(0,)

        def step(x, i):
            return tuple((a+(k == i)) % N for k, a in enumerate(x))
        face_count = 0
        for x in product(range(N), repeat=4):
            for i, k in combinations(range(4), 2):
                y, z = step(x, i), step(x, k)
                t = step(y, k)
                face_count += len({cell(x), cell(y), cell(z), cell(t)}) > 1
        L = N//2
        check("direct", face_count == 15*(6*L**4-6*(L-1)**2*L**2)+6*L**4)


def mass():
    for q in (8, 32, 256):
        for n in range(1, 5):
            for old in (F(0), F(1, q**2), F(1, 2), F(1)):
                new = max(old, F(1, q))
                for raw in product((F(0), F(1, q), F(1, 2), F(1)), repeat=n):
                    v = sorted(raw)
                    # Fourth power of the Majorana product for complex slots.
                    s = [old*old+(1-old*old)*x*x for x in v]
                    high = prod(new*new+(1-new*new)*x*x for x in v)
                    for r in range(n+1):
                        check("through kernel", prod(s[r:]) <= q**(2*r)*high)
                        if v[0] == 0 and old == 0 and all(v[r:]):
                            check("minor", prod(s[r:]) > 0 and prod(s) == 0)
    for L in range(4, 211):
        check("missing", 3*L**4-3*L**2*(L-1)**2 == 3*L**2*(2*L-1))
        for beta in (0, 1, 7, L):
            check("gauge shift", F(beta, 1+beta) <= 1)
            check("circle range", (F(beta, L**120) <= F(1, L**119)) == (beta <= L))


def ranks():
    for n in range(1, 80):
        for k in range(1, n+1):
            check("subsets", comb(n, k)*k**k <= (3*n)**k)
    for z in (0, 3, 13):
        for n in range(1, 10):
            vals = [1+(i*i+5*i+z) % 19 for i in range(n)]
            x = sorted(vals, reverse=True)
            for k in range(1, n+1):
                top = sum(x[:k])
                check("sorted", k*x[k-1] <= top ==
                      max(sum(v) for v in combinations(vals, k)))
    for V in range(1, 280):
        bins = Counter()
        for i in range(1, V+1):
            j = (V//i).bit_length()-1
            bins[j] += 1
            check("dyadic", i*2**j <= V < i*2**(j+1))
        check("volume", all(n*2**j <= V for j, n in bins.items()))


def domain():
    positive = 0
    for n in range(1, 6):
        for weights in product((F(0), F(1, 3), F(1)), repeat=n):
            gauge = prod(weights)
            for k in range(3):
                # One square-root pair per number in the ordered list.
                singular = [F(0)]*k+[F(1, 5), F(2, 3)]
                for r in range(len(singular)+1):
                    x = gauge*prod(singular[r:])
                    check("domain", 0 <= x <= gauge)
                    if not gauge:
                        check("no boundary", x == 0)
                    elif k and r >= k:
                        check("interior zero", prod(singular) == 0 and x > 0)
                        positive += 1
    check("nonempty", positive > 0)
    for m in range(2, 52):
        # Non-coordinate real orthogonal eigenframe via rank-one reflection.
        u = list(range(1, m+1))
        norm = sum(x*x for x in u)
        for j in range(m):
            coeff = [(norm*int(j == i)-2*u[j]*u[i])**2 for i in range(m)]
            cells = [sum(coeff[start::3]) for start in range(3)]
            check("trace log coefficient", sum(cells) == norm**2)
        for l in range(1, 11):
            n = 2*m*l
            per = 6*n**3*l-3*n**3
            crossing = 6*m*n**3
            check("shift extraction", 2*m*per+crossing == 6*n**4)


def locality():
    q = F(97, 98)
    for k in range(160):
        check("binomial coefficient", 0 < F(comb(2*k, k), 4**k) <= 1)
        check("tail", q**(k+1)/(1-q) == 98*q**(k+1))
    for h in (F(5, 7), F(1), F(11, 4), F(7)):
        v = 1-h*h/49
        partial = F(0)
        for n in range(100):
            partial += h/7*F(comb(2*n, n), 4**n)*v**n
            check("sign remainder", 0 <= 1-partial <= 98*q**(n+1))
    for R in (1, 2, 7, 29, 103):
        for j in range(2*R+1, 101*R+1):
            n = (j-1-2*R)//(4*R)
            check("slot cut", 2*(2*n+1)*R < j <= 2*(2*n+3)*R)
    for L in (4, 9, 27):
        # A face in any coordinate plane, with all positions relative to the joins.
        def fold(x):
            y = x % (2*L)
            return min(y, 2*L-1-y)
        for i, j in product(range(2*L), repeat=2):
            vertices = ((i, j), (i+1, j), (i+1, j+1), (i, j+1), (i, j))
            proj = [(fold(x), fold(y)) for x, y in vertices]
            bonds = [(a, b) for a, b in zip(proj, proj[1:]) if a != b]
            check("fold", len(bonds) in (0, 2, 4))
            if len(bonds) == 2:
                check("inverse", bonds[0] == bonds[1][::-1])
            if len(bonds) == 4:
                check("internal", len(set(proj)) == 4 and all(
                    abs(a[0]-b[0])+abs(a[1]-b[1]) == 1 for a, b in bonds))
            for axis in (0, 1):
                crossings = sum(abs(a[axis] % (2*L)-b[axis] % (2*L)) > 1
                                for a, b in zip(vertices, vertices[1:]))
                check("flat spin", crossings % 2 == 0)


if __name__ == "__main__":
    locality()
    domain()
    exponents()
    split()
    mass()
    ranks()
    print(dict(counts))
    print("PASS", sum(counts.values()), "exact checks")

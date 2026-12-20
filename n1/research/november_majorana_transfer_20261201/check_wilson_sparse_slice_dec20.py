"""Exact finite translation, thermal trace and polynomial checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt


counts = Counter()


def check(name, ok):
    assert ok, name
    counts[name] += 1


def shift(x, y, n):
    return tuple((i+j) % n for i, j in zip(x, y))


def minus(x, y, n):
    return tuple((i-j) % n for i, j in zip(x, y))


def pack():
    for n in range(3, 9):
        sites = list(product(range(n), repeat=3))
        for b in range(1, n+1):
            for q in (1, 2, 4, 6):
                paths = [((i//3, i//3, (i//3)*2), i % 3) for i in range(q)]
                bonds = {(shift(x, tuple(t*(k == j) for k in range(3)), n), j)
                         for x, j in paths for t in range(b)}
                check("distinct", len(bonds) == q*b)
                blocked = {minus(x, y, n) for x, i in bonds for y, j in bonds if i == j}
                check("offsets", len(blocked) <= q*q*(2*b-1))
                used, covered = set(), set()
                p = 0
                for x in sites:
                    image = {(shift(v, x, n), i) for v, i in bonds}
                    check("greedy", (x in covered) == bool(image & used))
                    if not image & used:
                        p += 1
                        used.update(image)
                        covered.update(shift(x, v, n) for v in blocked)
                check("cover", covered == set(sites) and 2*q*q*b*p >= n**3)
                check("layers", 6*q*q*b*p*(n//2) >= n**4)
                f = {x: (7*x[0]+3*x[1]-x[2]) % 9-4 for x in sites}
                norm = sum(t*t for t in f.values())
                for z in blocked:
                    check("collision", sum(abs(t*f[shift(x, z, n)]) for x, t in f.items()) <= norm)


def haar():
    # Independent cyclic Haar variables, including coincident vertices.
    for size in range(2, 9):
        for q in range(1, 4):
            vals = [int((sum(x)+2*x[0]) % size <= size//3)
                    for x in product(range(size), repeat=q)]
            centered = [v*len(vals)-sum(vals) for v in vals]
            check("centering", sum(centered) == 0)
            check("disjoint", sum(u*v for u in centered for v in centered) == 0)
            check("duplicate", sum(u*u for u in centered) <= len(vals)**3)
            for k in range(1, 9):
                # Masses of nonempty label subsets of each copy.
                a = F(1, size)
                check("lists", ((1+a)**q-1)**k ==
                      sum(comb(q, i)*a**i for i in range(1, q+1))**k)


def mul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in zip(*b))
                 for row in a)


def power(a, n):
    out = ((1, 0), (0, 1))
    for _ in range(n):
        out = mul(out, a)
    return out


def trace(a):
    return a[0][0]+a[1][1]


def thermal():
    # Orthogonal symmetric eigenvectors, positive eigenvalues u,v.
    for u in range(1, 6):
        for v in range(1, u+1):
            t = ((u+v, u-v), (u-v, u+v))
            for n in range(3, 14):
                h, r = divmod(n, 2)
                z0 = trace(power(t, n))
                check("partition", z0 == (2*u)**n+(2*v)**n)
                for a, b in product((-2, -1, 0, 1, 2), repeat=2):
                    # Two diagonal multiplications on one slice at z=1/4.
                    x, y = (4+a)*(4+b), (4-a)*(4-b)
                    m = ((x, 0), (0, y))
                    Q = trace(mul(power(t, r), power(mul(mul(t, m), t), h)))
                    check("cyclic", Q == trace(mul(power(t, r), power(mul(m, mul(t, t)), h))))
                    check("power", 2**h*Q >= z0*(x+y)**h)
                    check("positive", Q**2 >= z0*z0*(x*y)**h)


def interpolation():
    # T_j(i) = i^j c_j, c_{j+1} = 2 c_j + c_{j-1}.
    a, b = 1, 1
    for j in range(1, 145):
        check("chebyshev", b <= 3**j)
        a, b = b, a+2*b
    for D in range(1, 260):
        for k in range(1, D+1):
            check("binomial", comb(D, k)*k**k <= (3*D)**k)
        # Use 1/2^s for the geometric majorant and 2^R for the seam.
        for s in range(1, 6):
            for q in (1, 2, 4):
                R = isqrt(D)
                l = max(1, (R+2*s-1)//(2*s), (3*D*q+2**s-1)//2**s)
                if l < D:
                    k = l+1
                    check("tail", comb(D, k)*q**k*2**R <= 2**(3*s*k))


if __name__ == "__main__":
    pack()
    haar()
    thermal()
    interpolation()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")

"""Exact sewing geometry, Clifford actions, and count budgets for overlap boxes."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random

counts = Counter()


def check(tag, ok):
    assert ok, tag
    counts[tag] += 1


def steps():
    # Each interior edge is (reference base, axis, sign).
    for sides, copies in [((4, 5, 6, 3), (2, 2, 2, 1)), ((4, 4, 5, 2), (4, 2, 2, 1))]:
        size = tuple(a*b for a, b in zip(sides, copies))

        def advance(x, i):
            y = list(x)
            y[i] = (y[i]+1) % size[i]
            return tuple(y)

        def frame(x):
            return tuple((w-1-z % w if (z//w) % 2 else z % w) for z, w in zip(x, sides))

        def edge(x, i):
            a, b = frame(x), frame(advance(x, i))
            if (x[i]+1) % sides[i] == 0:
                return None
            return (min(a, b), i, 1 if a < b else -1)

        flat = Counter()
        for x in product(*(range(m) for m in size)):
            for i in range(4):
                if i == 3 and x[i]+1 == size[i]:
                    continue
                y = advance(x, i)
                if edge(x, i) is None:
                    check("frame", frame(x) == frame(y))
                else:
                    check("unit step", abs(frame(x)[i]-frame(y)[i]) == 1)
                    flat[edge(x, i)[:2]] += 1
            for i, j in combinations(range(4), 2):
                if j == 3 and x[j]+1 == size[j]:
                    continue
                a, b = edge(x, i), edge(x, j)
                c, d = edge(advance(x, j), i), edge(advance(x, i), j)
                if a is None or b is None:
                    check("match", a == c and b == d)
        check("independent", set(flat.values()) == {prod(copies)})
        a = (sides[0]-1, 0, 0, 0)
        for t in range(size[3]):
            a = a[:3]+(t,)
            crossings = [(x, 0) for x in (a, advance(a, 1), advance(a, 2))]
            check("probe", len(set(crossings)) == 3 and
                  all(edge(x, j) is None for x, j in crossings))


def clifford():
    # Ordered monomials in the Euclidean Clifford algebra, encoded by bit sets.
    def mul(a, b):
        s, i = a
        t, j = b
        e = sum((j & ((1 << k)-1)).bit_count() for k in range(4) if i & (1 << k))
        return (s*t*(-1)**e, i ^ j)

    gamma = [(1, 1 << i) for i in range(4)]
    chi = (1, 15)
    for axis in range(4):
        R = mul(chi, gamma[axis])
        check("square", mul(R, R) == (-1, 0))
        for j, g in enumerate(gamma):
            val = mul(mul(R, g), (-R[0], R[1]))
            check("reflection", val == (-1 if axis == j else 1, g[1]))
    for mask in range(16):
        R, inv = (1, 0), (1, 0)
        for j in range(4):
            if mask & (1 << j):
                t = mul(chi, gamma[j])
                R, inv = mul(t, R), mul(inv, (-t[0], t[1]))
        check("inverse", mul(inv, R) == (1, 0))
        check("chirality", mul(mul(R, chi), inv) == ((-1)**mask.bit_count(), 15))
        for j, g in enumerate(gamma):
            check("hop", mul(mul(R, g), inv) == (-1 if mask & (1 << j) else 1, g[1]))


def axes():
    # Two rational unit quaternions rotate about orthogonal axes.
    for q in (2000, 10000, 30000):
        s, c = F(2*q, q*q+1), F(q*q-1, q*q+1)
        check("chord", c*c+s*s == 1 and 2-2*c < F(1, 480**2))
        for x, y, z in product(range(-4, 5), repeat=3):
            def deviation(a, b):
                return ((c*c-s*s-1)*a-2*c*s*b)**2+((c*c-s*s-1)*b+2*c*s*a)**2
            check("axes", deviation(y, z)+deviation(z, x) >= 4*s*s*(x*x+y*y+z*z))


def singular():
    # Diagonal models of the two-sided rank plus norm comparison, including kernels.
    rng = Random(305020)
    for d in range(1, 65):
        for r in range(0, d+1, 3):
            a = [rng.randrange(31) for _ in range(d)]
            b = [rng.randrange(31) if i < r else max(0, min(30, q+rng.randrange(-1, 2)))
                 for i, q in enumerate(a)]
            for u in range(0, 31):
                check("forward", sum(v <= u for v in a) <= r+sum(v <= u+1 for v in b))
                check("back", sum(v <= u for v in b) <= r+sum(v <= u+1 for v in a))
            a.sort()
            b.sort()
            check("sorted", all(a[i] <= b[i+r]+1 and b[i] <= a[i+r]+1
                                for i in range(d-r)))
    for N in (32, 96, 288, 864):
        K = 10
        m, u = F(1, N**(K+8)), F(1, 2*N**K)
        check("rank translate", u+F(1, N**(K+16)) <= 2*u)
        check("norm price", 12*N**4*F(1, N**(K+16))/m <= 1)
        for v in (u, 2*u, F(1, N), F(1, 2), F(1)):
            ratio = (m*m+(1-m*m)*v*v)/(v*v)
            check("circle", 1 <= ratio <= 1+m*m/(u*u))
            check("bulk", 12*N**4*(ratio-1) <= 48*F(1, N**12))


def budgets():
    for j in range(1, 25):
        N = 32*3**j
        divisors = [2**a*3**b for a in range(5) for b in range(j+1) if 2**a*3**b >= 4]
        for z, l in enumerate(divisors):
            d = tuple(divisors[(z+q) % len(divisors)] for q in (0, 1, 3))
            area = sum(x*y for x, y in combinations(d, 2))
            A = prod(d)
            k = N**3//A
            check("even", all(N % (2*r) == 0 for r in (*d, l)))
            check("copy", 8*(2*l*N**3) == k*16*l*A)
            check("root", F(l, N*k) == F(l*A, N**4))
            T = 10+j
            for h in (0, 1, (j+1)**3, 192*l*A):
                low, cut = k*(h+l*area*T), N**3*T**2
                price = cut+low*T+low*l*T+k*l*area*T**2
                budget = k*((A+l*l*area)*T*T+h*l*T)
                check("loss", price <= 3*budget)


if __name__ == "__main__":
    steps()
    clifford()
    axes()
    singular()
    budgets()
    print(dict(counts))
    print("PASS", sum(counts.values()), "exact checks")

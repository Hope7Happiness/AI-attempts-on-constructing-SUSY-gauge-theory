"""Exact Wilson shared-link, ordered contact and trace checks, Python 3."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial

counts = Counter()


def check(what, truth):
    assert truth, what
    counts[what] += 1


def conjugate(v):
    return (v[0], -v[1], -v[2], -v[3])


def mul(a, b):
    r, x, y, z = a
    s, u, v, w = b
    return (r*s-x*u-y*v-z*w, r*u+x*s+y*w-z*v,
            r*v+y*s+z*u-x*w, r*w+z*s+x*v-y*u)


unit = (1, 0, 0, 0)
generators = [tuple(F(int(j == k), 2) for j in range(4)) for k in (1, 2, 3)]


def link():
    # Check both endpoints, both orientations, including the identity subtraction.
    q = (F(1, 3), F(-2, 3), F(2, 3), 0)
    v = (F(1, 2), F(-1, 2), F(1, 2), F(1, 2))
    for x, y in product([q, v, conjugate(q), conjugate(v)], repeat=2):
        for h in (mul(x, conjugate(y)), mul(conjugate(x), y)):
            diff = tuple(a-b for a, b in zip(h, unit))
            check("deficit", sum(t*t for t in diff) == 2*(1-h[0]))
            if x == y:
                check("diagonal", diff == (0,)*4)
        for i, j in product(generators, repeat=2):
            # D_i^(U) D_j^(V) on U V^(-1) at V=U
            hit = mul(mul(i, x), conjugate(mul(j, x)))
            check("two ordered hits", hit == mul(i, conjugate(j)))
            check("shared scalar", hit[0] == F(int(i == j), 4))
            check("transported adjoint",
                  mul(mul(x, i), conjugate(x))[0] == 0)


def poly_mul(p, q):
    out = Counter()
    for k, c in p.items():
        for j, d in q.items():
            out[k+j] += c*d
    return {k: c for k, c in out.items() if c}


def leaves():
    # Diagonal U(1) subgroup of SU(2). Each leaf = exp(i*s*(u-v)/2)-1.
    # Check independent left and right hits with spectator frequencies p,q.
    for count in range(1, 7):
        for signs in product((-1, 1), repeat=count):
            poly = {0: 1}
            for s in signs:
                poly = poly_mul(poly, {s: 1, 0: -1})
            for a in range(count+2):
                for b in range(count+2-a):
                    # Powers of i omitted from both sides.
                    value = sum(c*(k+3)**a*(5-k)**b for k, c in poly.items())
                    if a+b < count:
                        check("unhit cancellation", value == 0)
                    if a+b == count:
                        sign = (-1)**(signs.count(-1)+b)
                        check("one hit per copy", value == sign*factorial(count))
                    if a+b == count+1:
                        sign = (-1)**signs.count(-1)
                        derivative = factorial(count+1)*sum(signs)//2
                        expect = sign*(-1)**b*(derivative+(3*a-5*b)*factorial(count))
                        check("contact plus spectator", value == expect)


def trace():
    # G = diag(2,3). Entries of X, Y need not be adjoint or positive.
    g = [F(2), F(3)]
    x = [[1, -2], [3, 4]]
    y = [[-1, 3], [5, -7]]
    for n in (8, 16, 24):
        w = [j**(2*n)/sum(k**(2*n) for k in g) for j in g]
        for a in range(n-1):
            b = n-2-a
            z = F(a+1, n)
            raw, value, lhs, rhs = [F(0)]*4
            for i, j in product(range(2), repeat=2):
                factor = g[i]**(2*b)*g[i]*g[j]*g[j]**(2*a)*g[j]*g[i]
                raw += factor*x[i][j]*y[j][i]
                mixed = (1-z)*w[i]+z*w[j]
                value += w[i]*(g[j]/g[i])**(2*a+2)*x[i][j]*y[j][i]
                lhs += mixed*x[i][j]**2
                rhs += mixed*y[j][i]**2
            check("powers of the two cuts", raw == value*sum(k**(2*n) for k in g))
            check("adjoint directions", value**2 <= lhs*rhs)
        for s1, s2 in product(range(1, n//2), repeat=2):
            if 2*(s1+s2) > n:
                continue
            for short in range((n-s1-s2)//2+1):
                long = n-s1-s2-short
                check("thermal fraction", 4*long >= n)
                check("power conservation", long+s1-1+s2-1+short+2 == n)


def joint():
    # One coherent mode. Compare the signed reversed row to the
    # ordered product of separately mapped creation and annihilation.
    def mm(a, b):
        return [[sum(v*w for v, w in zip(row, col)) for col in zip(*b)] for row in a]

    c = [[0, 1], [0, 0]]
    dag = [[0, 0], [1, 0]]
    for b, k in product(range(1, 8), repeat=2):
        density = [[b, 0], [0, k]]
        inv = [[F(1, b), 0], [0, F(1, k)]]
        direct = mm(mm(c, density), dag)
        left = mm(inv, direct)
        check("joint row", direct == [[k, 0], [0, 0]])
        check("conjugation", left == mm(mm(mm(inv, c), density), dag))
        # Divide out the coherent normalization k. The reversed joint
        # relative coefficient minus the naive product equals -I/b.
        naive = mm(dag, mm(mm(inv, c), density))
        diff = [[(-left[i][j]-naive[i][j])/k for j in range(2)] for i in range(2)]
        check("coincident CAR", diff == [[-F(1, b), 0], [0, -F(1, b)]])


if __name__ == "__main__":
    link()
    leaves()
    trace()
    joint()
    print(dict(counts))
    print("Exact finite checks passed:", sum(counts.values()))

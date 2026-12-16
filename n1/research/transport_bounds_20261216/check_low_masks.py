"""Full paired scalar-block fixtures and exact joint-law tests for low_masks.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod


counts = Counter()
dim = 8


def determinant(matrix):
    a = [row[:] for row in matrix]
    v = F(1)
    for i in range(len(a)):
        p = next((p for p in range(i, len(a)) if a[p][i]), None)
        if p is None:
            return F(0)
        if p != i:
            a[i], a[p] = a[p], a[i]
            v *= -1
        v *= a[i][i]
        for r in range(i+1, len(a)):
            if a[r][i]:
                z = F(a[r][i], a[i][i])
                a[r] = [x-z*y for x, y in zip(a[r], a[i])]
    return v


def matrix(f):
    return [[F(f(i, j)) for j in range(dim)] for i in range(dim)]


def gamma(i):
    return 1 if i < dim//2 else -1


def scalar_data(hp, hm, lam):
    # A quaternion here is a real scalar times the complex 2 by 2 identity.
    # The two chiral frames are exact isometries. Columns embed in 8 lines.
    U = [[F((-1)**((i & a).bit_count()), 2) if i < 4 else 0
          for i in range(dim)] for a in range(4)]
    V = [[F((-1)**((i & a).bit_count()+i), 2) if i >= 4 else 0
          for i in range(dim)] for a in range(4)]
    kernel = U[:hp]+V[:hm]
    p = matrix(lambda i, j: sum(z[i]*z[j] for z in kernel))
    d = matrix(lambda i, j: (i == j)-p[i][j])
    k = matrix(lambda i, j: 0)
    for s, a, b in zip(lam, U[hp:], V[hm:], strict=False):
        for i, j in product(range(dim), repeat=2):
            off = a[i]*b[j]-b[i]*a[j]
            diag = a[i]*a[j]+b[i]*b[j]
            d[i][j] -= (s*s*diag+s*off)/(1+s*s)
            k[i][j] += s*off
    for i, j in product(range(dim), repeat=2):
        assert gamma(i)*d[i][j] == gamma(j)*d[j][i]
        assert sum(d[i][l]*((l == j)-p[l][j]+k[l][j]) for l in range(dim)) == (
            (i == j)-p[i][j])
    red = prod(F(1, 1+s*s) for s in lam)
    assert determinant(matrix(lambda i, j: d[i][j]+p[i][j])) == red
    counts["circle fixtures"] += 1
    return d, k, U[:hp], V[:hm]


def doubled(d, mass):
    # Full 32 by 32 skew matrix is A tensor [[0,1],[-1,0]] in paired
    # coordinates. Pfaffian = det A for symmetric A. Pf(-C) = 1 here.
    a = []
    for u in range(2*dim):
        i = u % dim
        row = []
        for v in range(2*dim):
            j = v % dim
            t = mass[i]*(i == j)
            if u < dim and v < dim:
                t += d[i][j]
            if u >= dim and v >= dim:
                t -= i == j
            row.append(gamma(i)*t)
        a.append(row)
    assert a == list(map(list, zip(*a)))
    return determinant(a)


def root(x):
    s = F(isqrt(x.numerator), isqrt(x.denominator))
    assert s*s == x
    return s


def fixture(hp, hm, strength):
    lam = (F(12, 5), F(4, 3), F(3, 4), F(5, 12))[:4-max(hp, hm)]
    red = prod(F(1, 1+s*s) for s in lam)
    # An ordered draw at x_b=1/2. The leaf sizes make x_b*n_i squares.
    lines = (0, 1, 2, 4, 5, 6)
    mass = [strength*F(n, 2) for n in (18, 72, 18, 0, 72, 18, 162, 0)]
    laws = []
    for phi in ((1,)*len(lam), (1, F(1, 2), 0, 0)[:len(lam)]):
        d, k, e, g = scalar_data(hp, hm, [t*s for t, s in zip(phi, lam)])
        factor = prod((1+t*t*s*s)/(1+s*s) for t, s in zip(phi, lam))
        law = []
        for j in range(len(lines)+1):
            for S in combinations(lines, j):
                I, J = [i for i in S if i < 4], [i for i in S if i >= 4]
                c = F(0)
                if len(I)-hp == len(J)-hm >= 0:
                    t = [[k[i][l] for l in J]+[a[i] for a in e] for i in I]
                    t += [[-b[l] for l in J]+[0]*hp for b in g]
                    c = red*prod(mass[i] for i in S)*determinant(t)**2
                assert c >= 0
                law.append(c)
                counts["subset coefficients"] += 1
        assert sum(law) == factor*doubled(d, mass)
        counts["doubled identities"] += 1
        if not (hp or hm):
            compressed = [[(i == j)+root(mass[i])*k[i][j]*root(mass[j])
                           for j in lines] for i in lines]
            assert law[0]*determinant(compressed) == sum(law)
            counts["empty determinants"] += 1
        else:
            assert law[0] == 0
        laws.append(law)
    assert laws[0][0] == laws[1][0]
    return laws


def variations(a, b):
    x, y = sum(a), sum(b)
    delta2 = sum((root(u)-root(v))**2 for u, v in zip(a, b))/min(x, y)
    tv = sum(abs(u/x-v/y) for u, v in zip(a, b))/2
    assert tv**2 <= 4*delta2
    # max(x/y, y/x) <= (1+sqrt(delta2))**2 without rounding.
    assert max(F(0), max(x/y, y/x)-1-delta2)**2 <= 4*delta2
    counts["variation and ratio bounds"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    for u in (F(0), F(1, 4), F(1), F(4)):
        a, b = [], []
        for hp, hm in product(range(5), repeat=2):
            if (hp+hm) % 2 == 0:
                left, right = fixture(hp, hm, u)
                a.extend(left)
                b.extend(right)
                variations(a, b)
    assert 5*F(103, 250) == 1+F(53, 50) == 2+6*F(1, 100)
    assert 5*F(441, 1100) == 1+F(221, 220) == 2+6*F(1, 1320)
    print(dict(counts))

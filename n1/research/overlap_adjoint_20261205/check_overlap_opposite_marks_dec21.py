"""Finite rational identities used in overlap_opposite_marks_dec21.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

counts = Counter()


def check(label, condition):
    if not condition:
        raise AssertionError(label)
    counts[label] += 1


def mat(rows):
    return tuple(tuple(map(F, row)) for row in rows)


def star(a):
    return tuple(zip(*a))


def mul(a, b):
    return tuple(tuple(sum(i*j for i, j in zip(x, y)) for y in star(b)) for x in a)


def add(a, b, scale=1):
    return tuple(tuple(i+scale*j for i, j in zip(x, y)) for x, y in zip(a, b))


def scale(t, a):
    return tuple(tuple(t*x for x in row) for row in a)


def diag(*x):
    return mat([[v if i == j else 0 for j in range(len(x))] for i, v in enumerate(x)])


def trace(a):
    return sum(x[i] for i, x in enumerate(a))


def det(a):
    a = list(map(list, a))
    value = F(1)
    for i in range(len(a)):
        k = next((k for k in range(i, len(a)) if a[k][i]), None)
        if k is None:
            return F(0)
        if k != i:
            a[i], a[k] = a[k], a[i]
            value *= -1
        value *= a[i][i]
        for r in a[i+1:]:
            if r[i]:
                factor = r[i]/a[i][i]
                for j in range(i+1, len(r)):
                    r[j] -= factor*a[i][j]
    return value


def column_norm2(a):
    return sum(x*x for (x,) in a)


def circle(x):
    return (1-x*x)/(1+x*x), 2*x/(1+x*x)


def single():
    # Two paired low real entries, one hard entry. Four identical copies
    # restore an index change of four. The test runs both chiralities.
    for n, s, num, tap in product((32, 96, 288, 864), (-1, 1), range(12), range(1, 7)):
        v = n**4
        c, u = circle(F(num, 20*n))
        f, g = circle(F(tap, 8*n*n))
        ident, gamma = diag(1, 1, 1), diag(s, -s, s)
        initial = scale(s, mat([[-c, u, 0], [u, c, 0], [0, 0, 1]]))
        flipped = scale(s, mat([[-c, u, 0], [u, c, 0], [0, 0, -1]]))
        rot = mat([[1, 0, 0], [0, f, g], [0, -g, f]])
        final = mul(mul(rot, flipped), star(rot))
        for sign in initial, final:
            check("Hermitian involution", star(sign) == sign and mul(sign, sign) == ident)
        check("one mark index", 4*(trace(initial)-trace(final))/2 == 4*s)
        check("compressed signs", final[0][0]*final[1][1] < final[0][1]**2
              and s*final[2][2] < 0)
        h = diag(0, 0, 1)
        p = diag(1, 1, 0)
        d, out = (scale(F(1, 2), add(ident, mul(gamma, sign))) for sign in (initial, final))
        for a in d, out:
            check("circle", add(a, star(a)) == scale(2, mul(star(a), a)))
            check("chirality", mul(mul(gamma, a), gamma) == star(a))
        e = add(out, d, -1)
        b, bi = diag(F(1, n*n), F(1, n*n), 1), diag(n*n, n*n, 1)
        middle = mul(mul(bi, e), bi)
        check("weighted change", mul(mul(b, middle), b) == e)
        z = mat([[0], [0], [1]])
        k = add(ident, mul(mul(mul(b, h), b), middle))
        x, y = mul(b, z), mul(star(middle), mul(b, z))
        check("diagonal identity", 2*out[2][2] == (1+c)*g*g and 4*v*g*g <= 9)
        check("frame lower", min(column_norm2(x), column_norm2(y)) >= F(1, 2))
        check("right defect", column_norm2(mul(k, x)) <= F(16, v*v))
        check("left defect identity", mul(star(k), y) == scale(out[2][2], y))
        check("left defect", column_norm2(y) <= F(13, 4)
              and column_norm2(mul(star(k), y)) <= F(13*81, 64*v*v))
        for a in out, star(out):
            check("full defect", column_norm2(mul(a, z)) <= F(4, v))
            check("complementary defect", column_norm2(mul(mul(h, a), z)) <= F(81, 16*v*v))
        r = scale(n*n, mul(mul(p, e), z))
        left = scale(n*n, mul(mul(star(z), e), p))
        check("same chirality", abs(r[0][0]) <= F(2, n))
        check("negative adjoint", left[0][1] == -r[1][0] and left[0][0] == r[0][0])
        check("opposite coupling", abs(r[1][0]) >= F(1, 10))


def both():
    # Two singular copies of opposite chirality. At zero rotation the
    # combined change has no index yet still has both marked kernels.
    for n, i, j in product((32, 96, 288), range(7), range(7)):
        v = n**4
        c, u = circle(F(i, 8*n*n))
        f, g = circle(F(j, 8*n*n))
        gamma = diag(-1, 1, 1, -1)
        ident = diag(1, 1, 1, 1)
        base = diag(1, -1, 1, -1)
        sign = mat([[c, 0, u, 0], [0, -f, 0, -g], [u, 0, -c, 0], [0, -g, 0, f]])
        check("two signs", trace(base) == trace(sign) == 0 and mul(sign, sign) == ident)
        out = scale(F(1, 2), add(ident, mul(gamma, sign)))
        h = diag(0, 0, 1, 1)
        e = add(out, h, -1)
        k = add(ident, mul(h, e))
        rows = [tuple([F(0), F(0)]) + tuple(-n*n*a for a in e[i]) for i in range(2)]
        rows += [tuple(n*n*a for a in ident[i][:2]) + k[i] for i in range(4)]
        check("bordered determinant", det(rows) == v**2 * det(out))
        check("two marks product", det(out) == (1-c)*(1-f)/4)
        check("kernel without index", (det(out) == 0) == (i*j == 0))
        # Complex determinant of four identical copies at each sign.
        check("Majorana square root", det(rows)**2 == v**4 * det(out)**2)
        for a in (2, 3):
            check("each charge detected", sum(r[a]**2 for r in out) <= F(1, v))


def placement():
    for n, m, bad in product((32, 96, 288, 864), range(2, 10), range(1, 11)):
        v = n**4
        # sum ||B_z D_h^-1 B_y||_HS^2 <= bad V
        bound = 20*m*bad
        excluded = F(m*(m-1)*bad*v, 1) * v/bound**2 * v**(m-2)
        check("transition count", excluded*100 < v**m)
        check("crossing rotates into low band", F(n*n, v) == F(1, n*n))
        for plus in range(m+1):
            minus = m-plus
            check("separate versus net", 4*m-abs(4*(plus-minus)) == 8*min(plus, minus))


if __name__ == "__main__":
    single()
    both()
    placement()
    for name, value in counts.items():
        print(name, value)
    print("PASS", sum(counts.values()), "exact assertions")

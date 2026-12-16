"""Exact finite diagnostics for the thermal chiral quadratic sum rule."""
from fractions import Fraction as F
from itertools import product
from math import comb


def transpose(a):
    return list(map(list, zip(*a)))


def mat(a, b):
    cols = transpose(b)
    return [[sum(x*y for x, y in zip(row, col) if x and y)
             for col in cols] for row in a]


def total(terms):
    terms = list(terms)
    n = len(terms[0][1])
    return [[sum(w*m[i][j] for w, m in terms) for j in range(n)]
            for i in range(n)]


def diff(a, b):
    return total([(1, a), (-1, b)])


def real(a):
    return total([(F(1, 2), a), (F(1, 2), transpose(a))])


def tr(a):
    return sum(row[i] for i, row in enumerate(a))


def zero(n):
    return [[F(0)] * n for _ in range(n)]


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def inverse(a):
    n = len(a)
    work = [r + e for r, e in zip(a, eye(n))]
    for i in range(n):
        k = next(k for k in range(i, n) if work[k][i])
        work[i], work[k] = work[k], work[i]
        work[i] = [x / work[i][i] for x in work[i]]
        for j in range(n):
            if j != i:
                work[j] = [x - work[j][i]*y for x, y in zip(work[j], work[i])]
    return [r[n:] for r in work]


def add_poly(terms):
    out = {}
    for w, poly in terms:
        for key, val in poly.items():
            out[key] = out.get(key, 0) + w*val
    return {k: v for k, v in out.items() if v}


def wedge(p, q):
    terms = []
    for a, x in p.items():
        for b, y in q.items():
            if set(a).isdisjoint(b):
                sgn = (-1)**sum(i > j for i in a for j in b)
                terms.append((sgn*x*y, {tuple(sorted(a+b)): 1}))
    return add_poly(terms)


def d(poly, i):
    return {tuple(j for j in key if j != i): (-1)**key.index(i)*x
            for key, x in poly.items() if i in key}


def quad(a):
    # psi^T a psi / 2 in increasing Grassmann order
    assert real(a) == zero(len(a))
    return {(i, j): x for i, row in enumerate(a)
            for j, x in enumerate(row) if j > i and x}


def chirality(n):
    g, c = eye(n), zero(n)
    for i in range(0, n, 2):
        h = 1 if i < n//2 else -1
        g[i][i] = g[i+1][i+1] = h
        c[i][i+1], c[i+1][i] = -h, h
    return g, c


def fixture(nu, t):
    # Three color pairs per chirality in an algebraic overlap-circle model.
    a, o = zero(12), eye(12)
    for k in range(3):
        r = t + F(k, 5)
        x, y, z = r*r/(1+r*r), r/(1+r*r), r*r/(1+r*r)
        if nu and k < 2:
            x, y, z = int(nu < 0), 0, int(nu > 0)
        for s in range(2):
            i = 2*k+s
            a[i][i], a[i][i+6] = x, y
            a[i+6][i], a[i+6][i+6] = -y, z
    for i in (0, 1, 8, 9):
        o[i][i], o[i][i+2] = F(3, 5), F(4, 5)
        o[i+2][i], o[i+2][i+2] = -F(4, 5), F(3, 5)
    return mat(transpose(o), mat(a, o))


def defect(mean):
    return diff(real(mean), mat(transpose(mean), mean))


def check_law(law):
    n = len(law[0][2])
    gamma, c = chirality(n)
    for _, nu, a in law:
        assert mat(gamma, mat(a, gamma)) == transpose(a)
        assert defect(a) == zero(n)
        assert -tr(mat(gamma, a)) == nu
    mean = total((w, a) for w, _, a in law)
    v = defect(mean)
    assert v == total((w, mat(transpose(diff(a, mean)), diff(a, mean)))
                      for w, _, a in law)
    # Compute quartic independently from the uncentered logarithm.
    q = quad(mat(c, mean))
    log4 = add_poly([(w/2, wedge(quad(mat(c, a)), quad(mat(c, a))))
                     for w, _, a in law] + [(F(-1, 2), wedge(q, q))])
    t = mat(gamma, transpose(c))
    lhs = add_poly((t[i][j], d(d(log4, j), i))
                   for i, j in product(range(n), repeat=2) if t[i][j])
    index_cov = total((w*nu, diff(a, mean)) for w, nu, a in law)
    base = quad(mat(c, mat(gamma, v)))
    rhs = add_poly([(-2, base), (-1, quad(mat(c, index_cov)))])
    assert lhs == rhs and lhs
    if len(set(nu for _, nu, _ in law)) > 1:
        assert lhs != add_poly([(-2, base)])
    j, k = real(mean), diff(mean, real(mean))
    ve = real(total([(F(1, 2), v), (F(1, 2), mat(gamma, mat(v, gamma)))]))
    assert diff(j, mat(j, j)) == diff(ve, mat(k, k))
    assert diff(mat(j, k), mat(k, j)) == diff(ve, v)
    return mean, v


def main():
    law = [(F(i, 10), nu, fixture(nu, F(i, 7)))
           for i, nu in enumerate((0, 0, -4, 4), 1)]
    for b in (1, 3, 9, 27, 81):
        if b == 1:
            terminal = law
        else:
            alpha = F(2, b-1)
            q = [eye(12)[i] for i in (0, 1, 2, 3, 6, 7, 8, 9)]
            qt = transpose(q)
            terminal = []
            for w, nu, a in law:
                g = inverse(total([(1, a), (alpha, mat(qt, q))]))
                x = mat(q, mat(g, qt))
                r = diff(eye(8), total([(alpha, x)]))
                terminal.append((w, nu, total([(1+alpha, r)])))
        m, v = check_law(terminal)
        pieces = []
        for group in (terminal[:2], terminal[2:]):
            p = sum(w for w, _, _ in group)
            mi, vi = check_law([(w/p, nu, a) for w, nu, a in group])
            delta = diff(mi, m)
            pieces += [(p, vi), (p, mat(transpose(delta), delta))]
        assert total(pieces) == v
    rows = [[sum(r[mu+1:]) + (3*sum(r[:mu]) if r[mu] == 2 else 0)
             for r in product(range(3), repeat=4)] for mu in range(4)]
    assert [max(r) for r in rows] == [6, 10, 14, 18]
    assert F(sum(map(max, rows)), 60) == F(4, 5)
    assert sum(n > 0 for row in rows for n in row) == 240
    assert 156 * 32 * F(1, 2**22) < F(1, 2)
    assert 4*32 + F(16*32**2, 3) < 8192
    assert 2*312**2*(8192+312*128**2) < 2**40
    assert 2*312**2*128 < 2**25
    for j in (F(1, 4), F(1, 9), F(1, 307)):
        w, value = j-j*j, F(0)
        for n in range(1, 40):
            value += F(comb(2*n-2, n-1), n)*w**n
            assert 0 < j-value <= w*(4*w)**n/(1-4*w)
    print("PASS: 5 widths, 15 exact quartic laws including mixed indices, "
          "5 conditional decompositions, 324 edges, constants, 117 series tails")


if __name__ == "__main__":
    main()

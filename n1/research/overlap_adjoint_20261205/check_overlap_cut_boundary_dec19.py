"""Exact finite controls for the overlap thermal cuts. Issue #305.

Li Botao, operator. OpenAI Codex GPT-6 /root. Requires SymPy.
No integration, probability tail or continuum claim follows from these tests.
"""
from collections import Counter
from itertools import combinations, product

from sympy import I, Matrix, Rational, diag, eye, simplify, zeros


hits = Counter()


def check(name, actual, expected):
    difference = actual - expected
    if hasattr(difference, 'applyfunc'):
        entries = [simplify(x) for x in difference]
    else:
        entries = [simplify(difference)]
    if any(x != 0 for x in entries):
        raise AssertionError((name, entries))
    hits[name] += len(entries)


def block(a, b, c, d):
    return a.row_join(b).col_join(c.row_join(d))


def fixture(n, seed):
    return Matrix(n, n, lambda i, j:
                  (2*seed + (i+j+2)*(i+j+3)) % 7 - 3
                  + I*((i-j)*(seed+1)))


def twice(a, b, l, r, t):
    h = block(a, l*r.H, r*l.H, -b)
    return (h-I*t*eye(h.rows)).inv()


def comp(m, a, b):
    return (a*m*b).applyfunc(simplify)


def boundary():
    for n in (1, 2, 3):
        for k in range(1, n+1):
            l = eye(n)[:, :k]
            r = eye(n)[:, n-k:][:, ::-1]
            r[:, 0] = -r[:, 0]
            for seed in range(4):
                a, b = fixture(n, seed), fixture(n, seed+2)
                for t in (Rational(1), Rational(2, 3)):
                    # Test both the same cut and a nontrivial boundary permutation.
                    rows(n, k, a, b, l, r, t)
                    rows(n, k, a, a, l, l, t)
    for y in (0, 1):
        difference = rows(1, 1, zeros(1), Matrix([[y]]), eye(1), eye(1), 1)
        check("doubled vs Dirichlet", difference[0, 0], y*(2+I)/10)


def rows(n, k, a, b, l, r, t):
    u = twice(a, b, l, r, t)
    v = twice(a, a, l, l, t)
    w = twice(b, b, r, r, t)
    s = comp(u, diag(l, r).H, diag(l, r))
    o = block(eye(k)-s[k:, :k], -s[k:, k:], s[:k, :k], s[:k, k:])
    j = block(zeros(k), -eye(k), eye(k), zeros(k))
    ta = v[:n, :]*diag(l, l)
    tb = w[:n, :]*diag(r, r)
    tam = v.H[:n, :]*diag(l, l)
    check("positive boundary square", ta*ta.H, v[:n, n:])
    check("off-diagonal", ta*o*tb.H, u[:n, n:])
    difference = u[:n, :n]-v[:n, :n]
    check("diagonal self subtraction", -ta*o*j*tam.H, difference)
    other = twice(b, a, r, l, -t)
    check("signed exchange", u[n:, n:], -other[:n, :n])
    check("reversed off-diagonal", u[n:, :n], other[:n, n:])
    x = l.H*(a-I*t*eye(n)).inv()*l
    y = r.H*(b+I*t*eye(n)).inv()*r
    check("oblique boundary projection", o*o, o)
    check("noncommuting Schur order", o,
          eye(k).col_join(x)*(eye(k)+y*x).inv()*eye(k).row_join(y))
    if a == b and l == r:
        check("self normalization", ta*o, ta)
        check("self complement", o*j*tam.H, zeros(2*k, n))
    return difference


def graphs():
    for n in (1, 2, 3):
        for seed in range(4):
            matrices = []
            for offset in (0, 1):
                a = fixture(n, seed+offset)
                t = eye(n) + Matrix(n, n, lambda i, j:
                                    (I+i-2*j+offset)/7 if i < j else 0)
                b = a+I*t*t.H
                w = comp(b.inv(), t.H, t)
                u = eye(n)-2*I*w
                check("unitary", u.H*u, eye(n))
                matrices.append((a, t, b, w, u))
            (a, t, b, w, u), (c, r, d, z, v) = matrices
            h = block(a, t*r.H, r*t.H, -c)
            norm = b.det()*(-d).det()
            check("graph determinant", h.det(), norm*((u+v)/2).det())
            j = block(-I*eye(n), eye(n), eye(n), I*eye(n))
            check("two signs", h.det(), norm*(eye(2*n)+diag(w, -z)*j).det())
            check("graph magnitude squared", h.det()*h.det().conjugate(),
                  norm*norm.conjugate()*((eye(n)+u.H*v)/2).det()
                  *((eye(n)+v.H*u)/2).det())
            # General error and a rank-one update in the same determinant.
            error = fixture(2*n, seed+3)/31
            y = Matrix([i-2*I for i in range(2*n)])
            p = Matrix([I-i for i in range(2*n)])
            s = diag(t, r)
            bi = diag(b.inv(), -d.inv())
            m = h+s*error*s.H+y*p.H
            factors = block(diag(w, -z)*(j+error), s.H*bi*y,
                            p.H*bi*s*(j+error), p.H*bi*y)
            check("rank-one update", m.det(), norm*(eye(2*n+1)+factors).det())


def wedge():
    for n in (1, 2, 3):
        for seed, offset in product(range(3), repeat=2):
            def isometry(x):
                a = I*fixture(n, x)
                u = ((eye(n)+a)*(eye(n)-a).inv()).applyfunc(simplify)
                return eye(n).col_join(u)
            a, b = isometry(seed), isometry(offset)
            h = (a.H*b/2).applyfunc(simplify)
            basis = list(combinations(range(2*n), n-1))

            def contractions(matrix):
                def entry(i, j):
                    labels = basis[j]
                    if i in labels:
                        return 0
                    return matrix.extract((i,)+labels, range(n)).det()
                return Matrix(2*n, len(basis), entry)

            c = contractions(a).conjugate()*contractions(b).T/2**n
            expected = 0
            for x, y in product(range(n), repeat=2):
                minor = h.minor_submatrix(x, y).det()
                expected += minor*minor.conjugate()
            check("exterior contraction", (c.H*c).trace(), expected)


if __name__ == "__main__":
    boundary()
    graphs()
    wedge()
    for label, total in sorted(hits.items()):
        print(label, total)
    print(sum(hits.values()), "exact entries passed")

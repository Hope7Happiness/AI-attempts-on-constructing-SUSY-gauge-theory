"""Exact identities used in the localized gauge variation, checked on finite arrays."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from sympy import Matrix, eye, ones, zeros

counts = Counter()


def check(tag, ok):
    if not ok:
        raise AssertionError(tag)
    counts[tag] += 1


def sites(n, dim):
    return list(product(range(n), repeat=dim))


def shift(x, i, n, step=1):
    return tuple((v+step*(k == i)) % n for k, v in enumerate(x))


def differential(n, dim):
    verts = sites(n, dim)
    loc = {x: i for i, x in enumerate(verts)}
    nv = len(verts)
    shifts = [zeros(nv) for _ in range(dim)]
    for x in verts:
        for i in range(dim):
            shifts[i][loc[x], loc[shift(x, i, n)]] = 1
    d = [s-eye(nv) for s in shifts]
    b = []
    for i, j in combinations(range(dim), 2):
        b.append(Matrix.hstack(*[d[i] if k == j else -d[j] if k == i else zeros(nv)
                                 for k in range(dim)]))
    b = Matrix.vstack(*b)
    grad = Matrix.vstack(*d)
    lap = grad.T*grad
    kernel = ones(nv)/nv
    green = (lap+kernel).inv()-kernel
    link_lap = Matrix.diag(*([lap]*dim))
    link_inv = Matrix.diag(*([green]*dim))
    check("curl", b*grad == zeros(b.rows, nv))
    check("Laplacian", b.T*b+grad*grad.T == link_lap)
    check("mean", lap*green == eye(nv)-kernel)
    check("link mean", link_inv*link_lap == eye(nv*dim)-Matrix.diag(*([kernel]*dim)))
    # A localized, inhomogeneous gauge invariant quadratic. No translation
    # symmetry is assumed of this weight.
    weight = Matrix.diag(*[(3*i+1) % 11 for i in range(b.rows)])
    t = b.T*weight*b
    z = link_inv*t
    check("longitudinal", t*grad == zeros(t.rows, nv))
    check("transverse", grad.T*z == zeros(nv, z.cols))
    check("recovered", b.T*b*z == t)
    chi = Matrix.diag(*([i % 3 for i in range(nv)]*dim))
    check("commutator", b.T*b*chi*z-chi*t == (b.T*b*chi-chi*b.T*b)*z)
    check("translation", z.trace() == (link_inv*b.T*b).trace()*weight.trace()/b.rows)
    for j in range(5):
        x = Matrix([(j+i*i+5*i) % 13 for i in range(t.cols)])
        y = Matrix([(i*i-j) % 7 for i in range(nv)])
        check("invariance", t*(x+grad*y) == t*x)
        check("pairing", ((b*x).T*(b*z*x))[0] == (x.T*t*x)[0])
        check("localized", (x.T*b.T*b*chi*z*x)[0] ==
              (x.T*(chi*t+(b.T*b*chi-chi*b.T*b)*z)*x)[0])
    # Reflection inverts each link and shifts its initial vertex by minus its axis.
    full = b.T*b
    for i, j, x in product(range(dim), range(dim), verts):
        y = shift(shift(tuple(-v % n for v in x), i, n, -1), j, n)
        check("inversion", full[i*nv+loc[x], j*nv] == full[i*nv+loc[y], j*nv])
    if n >= 5:
        def lift(x):
            return x if 2*x < n else x-n
        for i, j, k in product(range(dim), repeat=3):
            check("first moment", sum(lift(x[k])*full[i*nv+loc[x], j*nv]
                                      for x in verts) == 0)


def differences():
    # Forward Taylor polynomial for both signs of a displacement.
    for v, z in product(range(-20, 21), repeat=2):
        g = lambda w: F(1, 1+w*w)
        rem = g(v+z)-g(v)-z*(g(v+1)-g(v))
        g2 = lambda w: g(w+2)-2*g(w+1)+g(w)
        total = (sum((z-1-j)*g2(v+j) for j in range(z-1)) if z >= 0
                 else sum((1-z-j)*g2(v-j) for j in range(1, 1-z)))
        check("difference", rem == total)


def powers():
    for k in range(1, 51):
        eta = 2**k
        h = eta**4
        beta = h**4*eta**40
        t, q = F(eta**2, h), F(eta**4, h*h*eta**20)
        check("inner", t*h == eta**2)
        check("local", q*h <= 1)
        check("height", t*t*eta*q*q == F(eta**33, beta*h*h*eta**20))
        check("layers", t*t*eta*q*q >= q*q*eta**2/(h*h))
        check("cube", q**3 <= t*t*eta*q*q)
        check("tail", q**4*eta <= t*t*eta*q*q)
        check("row", sum(F(1, 2**j) for j in range(k, k+70)) <= F(2, eta))


if __name__ == "__main__":
    for n, dim in ((2, 4), (3, 3), (5, 2)):
        differential(n, dim)
    differences()
    powers()
    print(dict(counts))
    print(sum(counts.values()), "exact assertions passed")

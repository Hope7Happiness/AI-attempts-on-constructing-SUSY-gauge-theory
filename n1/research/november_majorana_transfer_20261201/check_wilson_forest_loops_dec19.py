"""Exact path, order, and transfer tests for signed Wilson rectangles."""
from collections import Counter
from itertools import product
from math import comb
from sympy import Matrix, Rational as F, diag, eye, kronecker_product as tensor, zeros

counts = Counter()


def check(key, value):
    assert value, key
    counts[key] += 1


def packing():
    for n in range(3, 75):
        for l in range(1, n):
            h = n//2
            starts = [(l+1)*i for i in range(n//(l+1))]
            check("density", 12*(l+1)*h*len(starts)*n**2 >= n**4)
            used = set()
            for x in starts:
                for j in range(l+1):
                    check("vertices", x+j not in used and x+j < n)
                    used.add(x+j)
            if n < 22:
                edges = set()
                for t, x in product(range(0, 2*h, 2), starts):
                    for side in (0, 1):
                        for j in range(l):
                            edges.add((0, t+side, x+j))
                        edges.add((1, t, x+side*l))
                check("rectangles", len(edges) == h*len(starts)*(2*l+2))
    for l in range(1, 12):
        for flags in product((False, True), repeat=l):
            cuts = {j for j in range(l) if flags[j]}
            intervals = sum(i not in cuts and (i == 0 or i-1 in cuts)
                            for i in range(l))
            check("pieces", intervals + len(cuts) <= 1+2*len(cuts))
        for a in (1, 2, 3):
            check("sum", sum(comb(l, j)*a**j for j in range(1, l+1)) == (1+a)**l-1)


def marks():
    # Two independent coordinates in each factor. A real orthogonal matrix
    # on the colour space depends on the coordinate, so the multiplication
    # fails to commute with K. The final density B couples both coordinates.
    roots = [Matrix([[3, 1], [1, 2]]), Matrix([[4, -1], [-1, 2]])]
    colors = [(eye(2), Matrix([[3, -4], [4, 3]])/5),
              (Matrix([[0, 1], [-1, 0]]), Matrix([[5, 12], [-12, 5]])/13)]
    entries = [[diag(u[i, j], v[i, j]) for i, j in product(range(2), repeat=2)]
               for u, v in colors]
    cols = []
    for g, xs in zip(roots, entries):
        col = [g*x*g.inv() for x in xs]
        rev = [g.inv()*x*g for x in xs]
        check("isometry", sum((a.T*b for a, b in zip(rev, col)), zeros(2)) == 2*eye(2))
        check("order", any(a.T*a != a*a.T for a in col))
        cols.append(col)
    p = [sum((a.T*a for a in col), zeros(2))/2 for col in cols]
    k = [g*g for g in roots]
    tilted = [sum((x.T*s*x for x in xs), zeros(2))/2 for xs, s in zip(entries, k)]
    for pos, (u, v) in enumerate(colors):
        for i, j in product(range(2), repeat=2):
            char = ((u, v)[i].T*(u, v)[j]).trace()/2
            check("kernel", tilted[pos][i, j] == k[pos][i, j]*char)
    # Compare a joined path with both reverse order and its commutator sum.
    joint = [sum((tensor(cols[0][2*i+h], cols[1][2*h+j]) for h in (0, 1)),
                 zeros(4)) for i, j in product(range(2), repeat=2)]
    fwd = sum((x.T*x for x in joint), zeros(4))/2
    rev = sum((x*x.T for x in joint), zeros(4))/2
    check("distinct", fwd != rev)
    terms = [zeros(4) for _ in range(3)]
    for i, j, h, r in product(range(2), repeat=4):
        x, y = cols[0][2*i+h], cols[0][2*i+r]
        a, b = cols[1][2*h+j], cols[1][2*r+j]
        lh, rh = y.T*x, b.T*a
        ld, rd = x*y.T-lh, a*b.T-rh
        for u, v in product(range(2), repeat=2):
            terms[u+v] += tensor((lh, ld)[u], (rh, rd)[v])/2
    check("direct square", terms[0] == fwd)
    check("reverse square", sum(terms, zeros(4)) == rev)
    g = tensor(*roots)
    b = diag(1, 3, 4, 2)
    t = g*b**2*g
    spatial = b*g**2*b
    a = [g.inv()*x*g for x in joint]
    marked = sum((x.T*spatial*x for x in a), zeros(4))/2
    for n in range(3, 14):
        check("centering", (t**n*fwd).trace() == (spatial**(n-1)*marked).trace())
        check("Cauchy", (t**n*rev).trace()*(t**n*fwd).trace() >= (t**n).trace()**2)
        moments = [(spatial**(n-j)*sum((x.T*spatial**j*x for x in a), zeros(4))).trace()/2
                   for j in range(n+1)]
        for j in range(1, n):
            check("moment", moments[j-1]*moments[j+1] >= moments[j]**2)
        for z in (F(1, 5), F(1, 2), 1, 4):
            y = tensor(*(eye(2)+z*x for x in p))
            kt = tensor(*(j+z*x for j, x in zip(k, tilted)))
            check("tilt", g*y*g == kt)
            h, r = divmod(n, 2)
            direct = eye(4)
            for j in range(n):
                direct *= (b*kt*b if j in range(0, 2*h, 2) else spatial)
            check("parity", direct.trace() == (t**r*(t*y*t)**h).trace())


def jensen():
    # Exact spectral Jensen with nullspace, noncommuting marks and odd period.
    v = Matrix([1, -1, 2])
    o = eye(3)-v*v.T/3
    t = o*diag(5, 3, 0)*o.T
    for n, m in product(range(3, 18), range(1, 10)):
        h, r = divmod(n, 2)
        y = diag(1, 1+F(m, 3), 1+m*m)
        check("noncommuting", y*t != t*y)
        lower = sum(k**n*(o[:, i].T*y*o[:, i])[0]**h for i, k in enumerate((5, 3)))
        check("Jensen", (t**r*(t*y*t)**h).trace() >= lower > 0)


if __name__ == "__main__":
    packing()
    marks()
    jensen()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")

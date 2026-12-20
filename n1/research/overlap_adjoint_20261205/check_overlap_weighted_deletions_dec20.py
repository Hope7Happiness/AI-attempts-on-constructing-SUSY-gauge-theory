"""Issue #305. Exact complex borders, paired contractions and sign averages.
Li Botao, operator. OpenAI Codex GPT-6. Finite algebra only.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import prod
from sympy import I, QQ_I, Matrix, Rational as R, diag, eye, expand, zeros

hits = Counter()


def test(label, ok):
    if not ok:
        raise AssertionError(label)
    hits[label] += 1


def eq(label, a, b):
    t = a-b
    for x in list(t) if hasattr(t, 'rows') else [t]:
        test(label, not expand(x))


def det(t):
    return QQ_I.to_sympy(t.applyfunc(expand).to_DM().convert_to(QQ_I).det())


def sq(z):
    return expand(z*z.conjugate())


def block(a, b, c, d):
    return a.row_join(b).col_join(c.row_join(d))


@lru_cache(None)
def subsets(n, k):
    return tuple(combinations(range(n), k))


def volume(x):
    return Matrix([det(x.extract(rows, range(x.cols)))
                   for rows in subsets(x.rows, x.cols)])


def annihilate(g, n, k, v):
    a = subsets(n, k)
    h = zeros(len(subsets(n, k-1)), 1)
    for s, left in enumerate(subsets(n, k-1)):
        for i in range(n):
            if i in left:
                continue
            rows = tuple(sorted(left+(i,)))
            h[s] += (-1)**rows.index(i)*v[i].conjugate()*g[a.index(rows)]
    return h.applyfunc(expand)


def lift(x, b, f):
    n, k = x.shape
    g = {k: volume(x)}
    while k:
        h = zeros(len(subsets(n, k-2)), 1)
        for i in range(0, n, 2):
            w = annihilate(g[k], n, k, b*f[:, i])
            h += annihilate(w, n, k-1, b*f[:, i+1])
        g[k-2] = h/((x.cols-k)//2+1)
        k -= 2
    return g


def cross(g, h):
    return expand(sum((g[k].H*h[k])[0] for k in set(g) & set(h)))


def border(x, y, b, u, v):
    return det(block(x.H*y, x.H*b*u, v.H*b*y, zeros(v.cols, u.cols)))


def pairs(f, k):
    for s in subsets(f.cols//2, k):
        yield f.extract(range(f.rows), [i for p in s for i in (2*p, 2*p+1)])


def examples():
    j = Matrix([[0, -1], [1, 0]])
    J = diag(j, j)
    p = block(3*eye(2), 4*j, 4*j, 3*eye(2))/5
    q = block(5*eye(2), -12*eye(2), 12*eye(2), 5*eye(2))/13
    z = diag(I, -I, j)
    f, g = p*z*q, z*q
    b = (p*diag(1, 1, R(1, 2), R(1, 2))*p.H).applyfunc(expand)
    for x in (p, q, z, f, g, b):
        eq('paired frames', J*x.conjugate(), x*J)
    for x in (p, q, z, f, g):
        eq('isometries', x.H*x, eye(4))
    # Complex unpaired lists, including a non-real mixture of two pairs.
    t = eye(4)
    t[0, 0] = t[3, 3] = R(3, 5)
    t[0, 3] = t[3, 0] = 4*I/5
    eq('complex frame', t.H*t, eye(4))
    test('break pairing', J*t.conjugate() != t*J)
    planes = [(a[:, :k], a[:, k:]) for a, k in
              [(eye(4), 0), (eye(4), 2), (eye(4)[:, [2, 3, 0, 1]], 2),
               (f, 2), (g, 2), (g, 4)]]
    data = []
    for x, xc in planes:
        h = lift(x, b, eye(4))
        for a in (f, g):
            for k, val in lift(x, b, a).items():
                eq('weighted basis independence', val, h[k])
        data.append((h, lift(xc, b, eye(4))))
    for i, (x, xc) in enumerate(planes):
        for k, (y, yc) in enumerate(planes):
            top = cross(data[i][0], data[k][0])
            low = cross(data[i][1], data[k][1])
            v = 0
            for r in range(x.cols+1):
                s = y.cols-x.cols+r
                if not 0 <= s <= y.cols:
                    continue
                if r % 2 == 0:
                    for u, w in product(pairs(f, r//2), pairs(g, s//2)):
                        c = border(x, y, b, u, w)
                        test('nonnegative whole pairs', c.is_nonnegative)
                        v += c
                for ic, jc in product(subsets(4, r), subsets(4, s)):
                    u, w = t.extract(range(4), ic), (t*p).extract(range(4), jc)
                    c = border(x, y, b, u, w)
                    test('complex odd' if r % 2 else 'complex even', sq(c) <= top**2)
                    if x.cols != y.cols:
                        test('unequal', sq(c) <= top**2)
                    if x.cols == y.cols and not det(x.H*y):
                        test('simultaneous kernels', sq(c) <= top**2)
            eq('two independent exponential bases', v, top)
            px, py = x*x.H, y*y.H
            sign = px+py-eye(4)
            eq('rectangular diagonalization', x.row_join(xc).H*sign*y.row_join(yc),
               diag(x.H*y, -xc.H*yc))
            eq('complement overlap', (volume(x).H*volume(y))[0] if x.cols == y.cols
               else 0, (volume(xc).H*volume(yc))[0] if xc.cols == yc.cols else 0)
            for a in (0, 1, 2):
                col = px*b*t[:, :a]+(eye(4)-px)*b*q[:, :a]
                row = (py*b*f[:, :a]+(eye(4)-py)*b*t[:, :a]).H
                corner = I*eye(a)/2
                for err in (0, R(1, 97)):
                    w = det(block(sign+err*p, col, row, corner))
                    bound = 9**a*(1+9*4*err)**4*top*low
                    test('perturbed sign', sq(w) <= bound**2)
                    if err and a == 1:
                        total = 0
                        for r in range(5):
                            for indices in subsets(4, r):
                                plus = -err*p.extract(range(4), indices)
                                minus = eye(4).extract(indices, range(4))
                                total += det(block(sign, col.row_join(plus),
                                                   row.col_join(minus),
                                                   diag(corner, zeros(r))))
                        eq('identity expansion', total, w)


def interlace():
    # Known paired singular frames. Both cross defects can occur together.
    for p, q, k in product((0, 2, 4), (0, 2, 4), (2, 4, 6)):
        n = p+q+k
        w = [R(1, i//2+1) for i in range(n)]
        b = diag(*w)
        x = eye(n)[:, :k+p]
        y = eye(n)[:, :k].row_join(eye(n)[:, k+p:])
        a, c = x[:, k:].H*b, y[:, k:].H*b
        pref2 = det(a*a.H)*det(c*c.H)
        values = []
        for h in range(k+1):
            u = x[:, k:].row_join(eye(n)[:, :h])
            v = y[:, k:].row_join(eye(n)[:, :h])
            actual = border(x, y, b, u, v)
            test('attained singular product',
                 sq(actual) == pref2*prod(t**4 for t in w[:h]))
            values.append(actual)
        for h in range(1, k, 2):
            eq('geometric intermediate', values[h]**2, values[h-1]*values[h+1])


if __name__ == '__main__':
    examples()
    interlace()
    print(dict(hits))
    print('PASS', sum(hits.values()))

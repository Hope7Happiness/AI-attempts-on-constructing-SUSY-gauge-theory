"""Issue #305. Exact tests for the boundary symbol and crossing comparison.
Li Botao, operator. OpenAI Codex GPT-6. No sampling of gauge integrals.
"""
from collections import Counter
from itertools import product
from math import comb
from sympy import I, Matrix, Rational as R, diag, eye, zeros, expand, QQ_I

hits = Counter()


def test(label, truth):
    if not truth:
        raise AssertionError(label)
    hits[label] += 1


def clean(m):
    return m.applyfunc(expand)


def eq(label, a, b):
    for v in a-b:
        test(label, not expand(v))


def det(m):
    return QQ_I.to_sympy(clean(m).to_DM().convert_to(QQ_I).det())


def projection():
    h = Matrix([[2, I, 1, 0], [-I, 1, 0, 0],
                [1, 0, -2, -I], [0, 0, I, -1]])
    b = eye(4)[:, [0, 2]]
    j = Matrix([[0, -1], [1, 0]])
    for v in range(-12, 13):
        t = R(v, 7)
        x = (h-I*t*eye(4)).inv()
        p = clean(diag(1, 0)+j*b.H*x*b)
        eq('self projection', p*p, p)
        for c in (R(4, 9), R(-3, 7)):
            s = t*c
            eq('scaled symbol', diag(1, 0)+j*b.H*c*(c*h-I*s*eye(4)).inv()*b,
               p)
    for n in range(3, 13):
        counts = Counter()
        for u in product(range(n), repeat=3):
            d = sum(min(k, n-k) for k in u)
            for l in range(-n, n+1):
                counts[d+abs(l)] += 1
        for i, count in counts.items():
            test('periodic shell count', count <= 16*comb(i+3, 3))
            test('shell weight', R(count, 16**i) <= 16*R((i+1)**3, 16**i))
    for j in range(1, 14):
        # Half frequencies (k+1/2) reverse by k -> -1-k.
        modes = set(range(-j, j))
        test('time reflection', {-1-k for k in modes} == modes)
        for l in range(-2*j, 2*j+1):
            test('reused integer difference',
                 sum(k+l in modes for k in modes) == 2*j-abs(l))


def compression():
    for d in range(2, 7):
        a = diag(*[I**i for i in range(d)])
        for r in range(1, d+1):
            p = eye(d)[:, :r]
            u = Matrix(d, 1, lambda i, j: i+I*r)
            v = Matrix(d, 1, lambda i, j: I*i-r)
            x = u*v.H/97
            y = v*u.H/101
            m = clean((a+x/5+y/7).inv())
            e = clean((x+y)*m)
            first = eye(d)+p*p.H*e
            small = eye(r)+p.H*e*p
            test('output compression', det(first) == det(small))
            test('finite cycling', det(first) == det(eye(d)+m*p*p.H*(x+y)))
            test('whole rows', det(eye(d)+e) == det(eye(d)+m*(x+y)))
            if r < d:
                test('input projection not required',
                     clean(first-(eye(d)+p*p.H*e*p*p.H)) != zeros(d))
    for d in (1, 2, 3, 4):
        for t in (R(1, 100), R(1, 13), R(1, 2)):
            a = diag(*[I**j for j in range(d)])
            b = eye(d)[:, list(range(d))[::-1]]
            for c in (I, -I, 1, -1):
                err = expand(det(eye(d)+a+t*c*b)-det(eye(d)+a))
                price = 2**d*((1+t)**d-1)
                test('determinant continuity', expand(err*err.conjugate()) <= price**2)


def crossing():
    one = eye(2)
    for s, t in product(range(-3, 4), repeat=2):
        def group(x):
            z = (1+I*x)/(1-I*x)
            return clean(diag(z, z.conjugate()))
        u, v = group(R(s, 11)), group(R(t, 13))
        eq('chord identity', (u-v).H*(u-v), (2-(u*v.H).trace())*one)
    for n in (3, 5, 7):
        for r in (1, 2, 3):
            # A finite positive matrix respecting a uniform two-sided row test.
            labels = list(product(range(n), repeat=2))
            w = Matrix(n, n, lambda i, j: R(1, 2**(r*min(abs(i-j), n-abs(i-j))**2)))
            k = Matrix(len(labels), len(labels),
                       lambda i,j: w[labels[i][0], labels[j][0]]*
                       w[labels[i][1], labels[j][1]])
            m = Matrix([R(1+(2*i+3*j) % 7, 11) for i,j in labels])
            row = sum(w[0,:])
            test('product row', k*Matrix.ones(len(labels), 1) ==
                 row**2*Matrix.ones(len(labels), 1))
            whole = (m.T*k*m)[0]
            same = (m.T*m)[0]
            test('all crossings vs diagonal', same <= whole <= row**2*same)
            for h in (2, 4):
                parts = [m/h for _ in range(h)]
                test('refinement price',
                     whole <= h*row**2*sum((v.T*v)[0] for v in parts))
    for k in range(2, 24):
        # One geometric step in the elementary Gaussian packing sum.
        test('tail ratio', 2*(k+3)**4 <= (k+2)**4*2**(2*k+1))


if __name__ == '__main__':
    projection()
    compression()
    crossing()
    print(dict(hits))
    print('PASS', sum(hits.values()))

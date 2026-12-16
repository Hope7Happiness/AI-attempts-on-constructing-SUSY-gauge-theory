"""Exact local checks for gauge variations and pointwise overlap sampling."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial

import sympy as s

hits = Counter()


def test(label, claim):
    if not claim:
        raise AssertionError(label)
    hits[label] += 1


p1 = s.Matrix([[0, 1], [1, 0]])
p2 = s.Matrix([[0, -s.I], [s.I, 0]])
p3 = s.diag(1, -1)
I = s.eye(2)
q = [-s.I*p for p in (p1, p2, p3)]+[I]
gamma = [s.zeros(2).row_join(m).col_join(m.H.row_join(s.zeros(2))) for m in q]
J = s.I*p2


def spin_colors():
    for w in [q, [x.H for x in q]]:
        test('Weyl span', s.Matrix.hstack(*[x.reshape(4, 1) for x in w]).rank() == 4)
        for i, j in product(range(4), repeat=2):
            test('Clifford', w[i].H*w[j]+w[j].H*w[i] == 2*int(i == j)*I)
            test('spinJ', J*w[i].conjugate() == w[i]*J)
        for coeff in product([-1, 0, 1], repeat=4):
            mat = sum((a*x for a, x in zip(coeff, w)), s.zeros(2))
            test('real covector', (mat.H*mat).expand() == sum(a*a for a in coeff)*I)
    # Ordered color basis with the three cross products.
    adj = [s.Matrix([[s.LeviCivita(i, k, j) for j in range(3)]
                     for i in range(3)]) for k in range(3)]
    for i in range(3):
        for j in range(i+1, 3):
            test('centralizer', adj[i].col_join(adj[j]).rank() == 3)
    data = [
        s.Matrix([[1, 0], [0, 0], [0, 0]]),
        s.Matrix([[1, s.I], [2, 2*s.I], [3, 3*s.I]]),
        s.Matrix([[1, 0], [s.I, 0], [0, 0]]),
        s.Matrix([[1, 0], [0, 1], [0, 0]]),
        s.Matrix([[0, s.I], [1, 1], [1, 2*s.I]]),
        s.Matrix([[0, 1], [0, 1], [0, 0]])]
    for u, v in product(data, repeat=2):
        vs = [v, v.conjugate()*J.T]
        tests = [s.expand((u.H*A*z*m.T).trace()) for m in q
                 for A in adj for z in vs]
        cross = [s.expand(p) for z in vs for i, j in product(range(2), repeat=2)
                 for p in u[:, i].conjugate().cross(z[:, j])]
        test('polarization', all(x == 0 for x in tests) == all(x == 0 for x in cross))
        joined = s.Matrix.hstack(u, v, u.conjugate(), v.conjugate())
        test('rank-one alternative', all(x == 0 for x in tests) == (joined.rank() == 1))


def angular():
    # On monomials use Laplace-Beltrami = r^2 Delta - n(n+2).
    x = s.symbols('x0:4')
    def ang(h):
        return sum((gamma[i]*gamma[j]*(x[i]*h.diff(x[j])-x[j]*h.diff(x[i]))
                    for i in range(4) for j in range(i+1, 4)), s.zeros(4, 1))
    radial = sum((u*m for u, m in zip(x, gamma)), s.zeros(4))
    square = sum(u*u for u in x)
    for i in range(4):
        for powers in [(0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 2, 0), (2, 0, 1, 1),
                       (0, 2, 0, 2), (1, 1, 1, 1), (0, 0, 3, 0)]:
            h = s.eye(4)[:, i]*s.prod(u**e for u, e in zip(x, powers))
            deg = sum(powers)
            sph = square*sum((h.diff(u, 2) for u in x), s.zeros(4, 1))-deg*(deg+2)*h
            test('angular square', (2*ang(h)-ang(ang(h))-sph).expand().is_zero_matrix)
            test('angular radial', (ang(radial*h)+radial*ang(h)-
                                    3*radial*h).expand().is_zero_matrix)
    for j in range(91):
        for ev in (-j, j+2):
            for half in range(61):
                test('Carleman', (ev+F(2*half+1, 2))**2 >= F(1, 4))


def stencil():
    # Symbols D,W,T stand for the continuum derivative, W_2,W_3. Keep word order.
    weight = {'D': 1, 'W': 2, 'T': 3}
    def mul(a, b):
        out = Counter()
        for w, x in a.items():
            for v, y in b.items():
                if sum(weight[c] for c in w+v) <= 3:
                    out[w+v] += x*y
        return out
    one = Counter({'': F(1)})
    A = Counter({'': -1, 'D': 1, 'W': 1, 'T': 1})
    star = Counter({'': -1, 'D': -1, 'W': 1, 'T': -1})
    y = mul(star, A)
    y.subtract(one)
    test('ordered square', y == Counter({'DD': -1, 'W': -2, 'WD': 1, 'DW': -1}))
    test('quadratic remainder', mul(y, y) == Counter())
    # Ensure every coefficient stays rational even for integer inputs.
    root = one.copy()
    root.subtract({w: F(v, 2) for w, v in y.items()})
    full = mul(A, root)
    full.update(one)
    test('cubic terms', full == Counter({'D': 1, 'DD': -F(1, 2), 'T': 1,
                                        'DW': F(1, 2), 'WD': F(1, 2), 'DDD': F(1, 2)}))
    ker = Counter({w: x for w, x in full.items() if not w.endswith('D')})
    ker.subtract({'T': 1, 'DW': F(1, 2)})
    test('corrected sample', ker == Counter())
    for i in range(2, 30):
        a = F(1, i)
        for d in range(2, 22, 2):
            test('site loss', a**4/a == a*a*a < a*a)
            test('complex determinant', (a**2)**(2*d) == a**(4*d))
    for k in range(5):
        test('Taylor even', F(1+(-1)**k, 2*factorial(k)) ==
             (0 if k % 2 else F(1, factorial(k))))


spin_colors()
angular()
stencil()
print(dict(hits))
print(sum(hits.values()), "exact checks passed")

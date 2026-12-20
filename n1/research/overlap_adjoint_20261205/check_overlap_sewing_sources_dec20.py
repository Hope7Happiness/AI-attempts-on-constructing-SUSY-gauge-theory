"""Issue #305. Exact augmented source tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod

from sympy import I, Matrix, Rational as R, cancel, diag, eye, zeros

hits = Counter()


def test(name, condition):
    if not condition:
        raise AssertionError(name)
    hits[name] += 1


def augment(b, t, l1, l2, y1, y2):
    c = b.inv()
    top = (eye(l2.rows)+l2*t.H*c*t*l1).row_join(l2*t.H*c*y1)
    bottom = (y2.H*c*t*l1).row_join(eye(y2.cols)+y2.H*c*y1)
    return top.col_join(bottom)


def augmented():
    for j in range(1, 10):
        x = R(j, j+1)
        a = Matrix([[1+I*x, x], [x, 2+I]])
        c = Matrix([[-1+I, 2*x], [2*x, -2+I*x]])
        b = diag(a, -c)
        t = diag(1, x, x, 1)
        v = Matrix([[1-x*x, 2*x], [-2*x, 1-x*x]])/(1+x*x)
        l1 = eye(2).col_join(I*v)
        l2 = ((eye(2)+v)/2).inv()*(-I*eye(2)).row_join(eye(2))
        original = b+t*l1*l2*t.H
        y1 = Matrix([[1, 0], [x, I], [0, -1], [1, x]])
        y2 = Matrix([[I, 0], [-x, x], [1, I], [0, -1]])
        correct = original+y1*y2.H
        z = augment(b, t, l1, l2, y1, y2)
        test('two distinct factors', cancel(correct.det()-b.det()*z.det()) == 0)
        test('vacuum block', cancel(original.det()-b.det()*z[:2, :2].det()) == 0)
        test('rank budget', (z-diag(z[:2, :2], eye(2))).rank() <= 2*y1.cols)
        test('wrong transpose detected',
             cancel((original+y1*y2.T).det()-b.det()*z.det()) != 0)
        test('exterior normalization', cancel((correct/2).det()*16-b.det()*z.det()) == 0)
        # A full determinant zero with a surviving rank-one update.
        b = diag(j+1, 1, 2)
        l1 = Matrix([1, 0, 0])
        l2 = Matrix([[-j-1, 0, 0]])
        vacuum = b+l1*l2
        z = augment(b, eye(3), l1, l2, l1*x, l1)
        test('zero mixed determinant', vacuum.det() == z[0, 0] == 0)
        test('saturation', z.det()*b.det() == (vacuum+l1*x*l1.H).det() == 2*x)


def slots():
    values = (Q(1, 5), Q(1, 2), Q(1), Q(4, 3))
    for s in product(values, repeat=4):
        det = prod(s)
        b = prod(max(x, 1/x) for x in s)
        pos = prod(max(1, x) for x in s)
        test('half exponent squared', det*b == pos**2)
        for y in range(3):
            x = sorted(s, reverse=True)
            t = sorted(s[:y]+(Q(2),)*y+s[2*y:], reverse=True)
            test('positive part with replacements',
                 prod(max(1, a) for a in t) <= 2**y*pos)
            test('rank interlacing', all(a <= b for a, b in zip(t[y:], x)))
    for j in range(2, 16):
        m = Q(1, j)
        vals = sorted((Q(0), m*m, m, Q(2, 3), Q(1)))
        for rank in range(6):
            # Fourth powers of the two Majorana weights.
            shifted = prod(m*m+(1-m*m)*v*v for v in vals)
            removed = prod(v*v for v in vals[rank:])
            test('deleted and raised', removed*m**(2*rank) <= shifted)
            test('surviving coefficient', (removed > 0) == (rank >= 1))


def common_measure():
    # Rational square-root Holder with the exceptional atoms included.
    for n in range(2, 19):
        u = [Q((i+1)**2, n) for i in range(n)]
        v = [Q((n-i)**2, n) for i in range(n)]
        z = [Q((i+1)*(n-i), n) for i in range(n)]
        test('same gauge product', sum(z)**2 <= sum(u)*sum(v))
        for j in range(n):
            test('geometric mean', z[j]**2 == u[j]*v[j])
            test('conditional Jensen', Q(2)**(j+n) <= Q(2**j+2**n, 2)**2)
        t = Q(1, 2**n)
        for k in range(1, 5):
            # 2 lambda = k/5. Verify the exact split after fifth powers.
            p, h, w = Q(1, n), Q(n+1), Q(2**n)
            test('two powers before Holder', (p*h)**k*p**(5-k) == p**5*h**k)
            test('damping cancellation',
                 (p*h/w)**k*p**(5-k)*w**k == p**5*h**k)
        test('small entropy coefficient', t**3*(1+3*n) < 1)


augmented()
slots()
common_measure()
print(dict(hits))
print('PASS', sum(hits.values()))

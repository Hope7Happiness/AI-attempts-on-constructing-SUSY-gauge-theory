"""Exact interval budget checks, issue #305. Li Botao, operator. OpenAI Codex.
No test replaces the uniform operator estimates or the gauge integral.
"""
from collections import Counter
from fractions import Fraction as F
from math import prod
from sympy import I, QQ_I, Matrix, diag, eye, zeros, Rational as R

hits = Counter()


def test(tag, cond):
    if not cond:
        raise AssertionError(tag)
    hits[tag] += 1


def q(a):
    return a.expand().to_DM().convert_to(QQ_I).to_sparse()


def adj(x):
    return q(x.to_Matrix().H)


def eq(tag, x, y):
    if not (x-y).is_zero_matrix:
        raise AssertionError(tag)
    hits[tag] += x.shape[0]*x.shape[1]


def matrices():
    for n in range(1, 5):
        un = q(eye(n))
        for seed in range(5):
            raw = q(Matrix(n, n, lambda i, j:
                           ((i+j+seed)**2 % 7-2)+I*(i-j)))
            t = q(Matrix(n, n, lambda i, j:
                         1 if i == j else (R(seed+1, 17)+I/7 if j > i else 0)))
            co = q(diag(*[R(3+(i+seed)%2, 4) for i in range(n)]))
            u = co*co
            s = q(I*eye(n))
            b = raw+s*t*adj(t)
            w = adj(t)*b.inv()*t
            eq('imaginary identity', w-adj(w), -2*s*adj(w)*w)
            g = co*w*co
            a = co*adj(w)*w*co
            norm = un-s*g
            eq('trace defect', adj(norm)*norm, un-2*a+adj(g)*g)
            eq('positive remainder', a-adj(g)*g, co*adj(w)*(un-u)*w*co)
            test('contraction loss', (2*a.to_Matrix().trace()-
                    (adj(w)*w).to_Matrix().trace()).expand() >= 0)
            for d in (1, 2, 3):
                x = q(Matrix(n, d, lambda i, j: i+1+I*(seed+j)))
                y = q(Matrix(d, n, lambda i, j: i-j+2*I))
                z = q(diag(*[2+i+I for i in range(d)]))
                large = (b-s*t*u*adj(t)).hstack(t*x).vstack(
                    (y*adj(t)).hstack(z))
                reduced = (un-s*w*u).hstack(w*x).vstack(y.hstack(z))
                scaled = norm.hstack(co*w*x).vstack((y*co.inv()).hstack(z))
                test('augmented ratio', large.det() == b.det()*reduced.det())
                test('similarity', reduced.det() == scaled.det())


def intervals():
    for n, l in [(192, 96), (216, 108), (324, 81), (512, 128), (1296, 216)]:
        for d in (1, 2, 3, 5):
            p = 7
            slots = []
            for residue in range(2*d):
                widths = [k for k in range((l+4)//5, 4*l//5+1)
                          if k % (2*d) == residue]
                test("nonempty list", bool(widths))
                slots.extend(widths)
                for k, h in zip(widths, widths[1:]+[l]):
                    a, b = p-k//2, p-h//2
                    test("both ends", a-b >= d and b+h-a-k >= d)
                    small = {(a+i) % n for i in range(k)}
                    large = {(b+i) % n for i in range(h)}
                    test("cyclic nesting", small < large)
                test("dimension telescope", sum(h-k for k, h in
                     zip(widths, widths[1:]+[l])) == l-widths[0])
            test("coverage", sorted(slots) == list(range((l+4)//5, 4*l//5+1)))
        for off in range(l):
            counts = Counter((p-l//2+j) % n for p in range(off, n, l)
                             for j in range(l))
            test('end partition', counts == Counter(range(n)))
    for n in (32, 96, 288, 864, 2592):
        for l in range(2, n//2+1):
            if n % l:
                continue
            test('inverse rank sum', (n//l)*l*l == n*l)
            test('large-price bound', n*n*l <= n**3)
            for b in range(1, 7):
                for a in range(b+1):
                    w = F(a, b)
                    for m in (F(1, 2), F(3, 4), F(1)):
                        test('squared compression', 1-2*m*w*w+m*m*w*w <=
                             1-w*w/2)


if __name__ == '__main__':
    matrices()
    intervals()
    for v in (1, 2, 3, 7, 12):
        for t in (0, 1, 2, 4):
            slots = [F(max(0, i-t+1), 12*v) for i in range(12*v)]
            for r in range(12*v+1):
                modified = [2 if i < r else 2*x for i, x in enumerate(slots)]
                test('retained half-overlap slots', prod(modified) ==
                     2**(12*v)*prod(slots[r:]))
    print(*sorted(hits.items()), sep='\n')
    print(sum(hits.values()), 'exact checks')

"""Issue #305. Finite exact trace tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations

from sympy import I, Matrix, Rational as R, Symbol, cancel, diag, eye, zeros

hits = Counter()


def test(key, ok):
    if not ok:
        raise AssertionError(key)
    hits[key] += 1


def same(a, b):
    return (a-b).applyfunc(cancel) == zeros(*a.shape)


def rot(t):
    return Matrix([[1-t*t, -2*t], [2*t, 1-t*t]])/(1+t*t)


def rows():
    for j in range(1, 10):
        x = Matrix([[j, 2], [1, 3]])/17
        y = Matrix([[-2, 1], [j, 2]])/11
        # x and y include a shared, non-Hermitian value of M.
        m = Matrix([[1, j], [2, -1]])/(j+1)
        x, y = x*m, y*m
        lam = diag(3, 5)
        a = (eye(2)+x).row_join(x)
        b = y.row_join(eye(2)+y)
        a1 = lam*a*diag(lam.inv(), 2*eye(2))
        b1 = lam*b*diag(2*eye(2), lam.inv())
        total = 0
        for cols in combinations(range(4), 2):
            others = [i for i in range(4) if i not in cols]
            missing = [i for i in others if i < 2]
            added = [i-2 for i in cols if i >= 2]
            scale_a = scale_b = 2**len(missing)
            for i in missing:
                scale_a *= lam[i, i]
            for i in added:
                scale_b *= lam[i, i]
            va, vb = a1[:, cols].det(), b1[:, others].det()
            test('first scaling', va == scale_a*a[:, cols].det())
            test('second scaling', vb == scale_b*b[:, others].det())
            total += (-1)**(sum(cols)-1)*va*vb/(scale_a*scale_b)
        test('Laplace', total == (eye(2)+x+y).det())
        for c, initial, addition in (
                (a1, eye(2).row_join(zeros(2)), x),
                (b1, zeros(2).row_join(eye(2)), y)):
            error = c-initial
            test('row without linear trace',
                 (c*c.T).trace()-2-2*addition.trace() == (error*error.T).trace())
        test('two exponents', x.trace()+y.trace() == (x+y).trace())


def derivatives():
    z0, r0 = diag(I, 1), rot(R(1, 3))
    s = Symbol('s')
    for j in range(2, 12):
        zx, zy = z0*rot(R(1, j+4)), rot(-R(1, j+5))*z0
        rx = diag(I, -1)*rot(R(1, j))
        ry = -rx if j == 2 else rx*diag(-1, 1) if j == 3 else rot(R(-2, j))
        test('unitary', all(same(k*k.H, eye(2)) for k in (zx, zy, rx, ry)))
        z, r = (zx+zy)/2, (rx+ry)/2
        d = z-z0
        u = (rx-zx-r0+z0)/2
        v = (ry-zy-r0+z0)/2
        q = (r0+s*d).det()/(z0+s*d).det()
        dq = cancel(q.diff(s)/q)
        for t in (0, R(1, 3), 1):
            l, m = (r0+t*d).inv(), (z0+t*d).inv()
            test('inverse difference', same(l-m, -l*(r0-z0)*m))
            test('derivative', cancel(dq.subs(s, t)-((l-m)*d).trace()) == 0)
            test('second derivative', cancel(dq.diff(s).subs(s, t)
                 +((l-m)*d*(l+m)*d).trace()) == 0)
            test('left', same(d*l, (eye(2)+t*d*r0.H).inv()*d*r0.H))
            test('right', same(m*d, z0.H*d*(eye(2)+t*z0.H*d).inv()))
        trace = ((u+v)*r0.H+(r0.H-z0.H)*d).trace()
        first = (2*u*r0.H+(r0.H-z0.H)*(zx-z0)).trace()
        second = (2*v*r0.H+(r0.H-z0.H)*(zy-z0)).trace()
        test('diagonal mean', cancel(trace-(first+second)/2) == 0)
        m = (r0+d).inv()
        test('factor order', same((eye(2)+(u+v)*m)*(r0+d)*z.inv(), r*z.inv()))
        test('mixed rank', (eye(2)+(u+v)*m).rank() == min(j-2, 2))
        for w, zz, rr in ((u, zx, rx), (v, zy, ry)):
            c = 2*w*(r0+zz-z0).inv()
            test('diagonal inverse', same((eye(2)+c).inv(), (r0+zz-z0)*rr.H))
            gram = (eye(2)+c).H*(eye(2)+c)
            test('diagonal trace', cancel((gram-eye(2)-c.H*c).trace()
                 -(c+c.H).trace()) == 0)
            test('diagonal determinant', cancel(gram.det()
                 * ((r0+zz-z0).H*(r0+zz-z0)).det()-1) == 0)


def powers():
    for j in range(64):
        ratio = 2**(3*j)
        p = 8+12*j
        test('rank weight', Q(ratio*2**(4*j), 2**p) <= 1)
        for h in range(1, 21):
            test('shell', Q(h**3, (2*h)**p) <= Q(1, 2**p*h**5))
            test('coordinate power', (2*h*h**6)**2 == 4*h**14)


rows()
derivatives()
powers()
print(dict(hits))
print('PASS', sum(hits.values()))

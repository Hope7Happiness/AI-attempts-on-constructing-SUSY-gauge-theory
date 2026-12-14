"""Check the joint contact identity without using a massless inverse."""
from collections import Counter
from functools import cache
from itertools import combinations, product

from sympy import (I, Matrix, Rational as F, cancel, conjugate, diag, eye,
                   expand, kronecker_product, simplify, sqrt, zeros)

hits = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError((label, hits[label]))
    hits[label] += 1


def ell(s, x, t):
    return cancel((s+x*t+I*s*(1-x)*t)/(1-s*(1-x)*t+I*(s+t)))


def mod2(v):
    return expand(v*conjugate(v))


def exchange(B):
    return B.row_join(eye(B.rows)-B).col_join((eye(B.rows)-B).row_join(B))


def coefficients(D, plus, x):
    # Two complex coordinates per line. Select one pair of each chirality.
    n = D.rows
    E = eye(n)
    C = kronecker_product(2*plus-E, Matrix([[0, 1], [-1, 0]]))
    L = kronecker_product(E.col_join(E[[0, n//2], :]), eye(2))
    T = L[-4:, :]
    block = diag(zeros(2*n), (1/x-1)*T*C.inv()*T.T)
    M = (C*kronecker_product(D, eye(2))).row_join(-L.T).col_join(L.row_join(block))
    check('skew', M == -M.T)

    @cache
    def pf(keys):
        if not keys:
            return 1
        return sum((-1)**(k+1)*M[keys[0], keys[k]]*pf(keys[1:k]+keys[k+1:])
                   for k in range(1, len(keys)) if M[keys[0], keys[k]])

    ret = Counter()
    for j in range(0, L.rows+1, 2):
        for slots in combinations(range(2*n, M.rows), j):
            p = pf(tuple(range(2*n))+slots)
            if p:
                f = sum(i < 4*n for i in slots)
                a = sum(4*n <= i < 4*n+2 for i in slots)
                ret[f, a, j-f-a] += p**2
    pf.cache_clear()
    return ret


def norm2(c, s, x, t, u):
    return sum(v*s**f*(x*t)**a*(x*u)**b for (f, a, b), v in c.items())


for x, s, t in product((F(1), F(1, 2), F(1, 5), F(1, 41)),
                       (F(0), F(1, 99), F(2, 3), F(3)),
                       (F(0), F(1, 10), F(1), F(10), F(10**5))):
    w = ell(s, x, t)
    check('difference', mod2(w-ell(0, x, t)) <= s*s)
    check('quadratic', mod2(w) <= x**2+2*s**2)
    check('undilated', mod2(w) <= (s+x)**2)
    d = 1+t*t+2*s*x*t+s*s*(1+(1-x)**2*t*t)
    check('contact denominator', d == mod2(1-s*(1-x)*t+I*(s+t)))

E = eye(4)
plus = diag(1, 1, 0, 0)
P = diag(1, 0, 1, 0)
# A rational change of all four lines, including nonzero index examples.
v = Matrix([1, -3, 2, 5])
U = E-2*v*v.T/v.dot(v)
V = U*diag(1, -1, -1, 1)*U
projections = [plus, E-plus, E, zeros(4), U*plus*U.T, V*plus*V.T,
               U*diag(1, 0, 1, 0)*U.T, U*diag(0, 0, 0, 1)*U.T,
               V*diag(1, 1, 1, 0)*V.T, diag(0, 1, 1, 0)]
for x in (F(1), F(1, 2), F(1, 5)):
    vacuum = coefficients(E, plus, x)
    for Pi in projections:
        D = plus*Pi+(E-plus)*(E-Pi)
        check('projection', Pi*Pi == Pi == Pi.T)
        check('circle', D+D.T == 2*D.T*D)
        c = coefficients(D, plus, x)
        for s in (F(0), F(1, 17), F(1)):
            a = ell(s, x, 0)
            for t, u in [(0, 0), (1, 1), (0, 3), (F(1, 9), 0), (5, F(1, 2))]:
                b, d = ell(s, x, t), ell(s, x, u)
                L = diag(b, a, d, a)
                M = plus*L+(E-plus)*L.conjugate()
                W = D+M*(E-D)
                X = D.row_join(L*(E-D)).col_join((L.conjugate()*(E-D)).row_join(D))
                check('projection exchange', exchange(plus)*X*exchange(Pi)
                      == diag(W, W.conjugate()))
                ratio = norm2(c, s, x, t, u)/norm2(vacuum, s, x, t, u)
                check('bordered Pfaffians', ratio == mod2(W.det()))
                if not D.det():
                    check('zero modes', ratio == mod2((D+(E-D)*M).det()))
                check('positive bound', ratio <= (D+(s*E+x*P)*(E-D)).det()**2)
            b = cancel((x+I*s*(1-x))/(I-s*(1-x)))
            y = sqrt(mod2(b))
            z = (a*conjugate(b)).expand().as_real_imag()[0]/y
            check('rotated real mass', simplify(z-s**2*(1-x+x*x+s*s*(1-x)**2)
                  /((1+s*s)*(1+s*s*(1-x)**2)*y)) == 0)
            L = a*(E-P)+b*P
            M = plus*L+(E-plus)*L.conjugate()
            upper = mod2((D+M*(E-D)).det())
            middle = (D+(y*P+z*(E-P))*(E-D)).det()**2
            lower = (D+(x*P+z*(E-P))*(E-D)).det()**2
            check('complementary lower', simplify(upper-middle) >= 0)
            check('terminal monotonicity', simplify(middle-lower) >= 0)
print(dict(hits))
print('Overlap joint complex contact:', sum(hits.values()), 'exact checks passed')

"""Exact complementary row volume checks for issue #305.
Li Botao, operator. OpenAI Codex GPT-6. Finite algebra only.
"""
from collections import Counter
from itertools import combinations, product
from math import comb
from sympy import I, Matrix, Rational as R, diag, eye, zeros, expand, QQ_I, symbols

hits = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError(label)
    hits[label] += 1


def det(x):
    return QQ_I.to_sympy(x.applyfunc(expand).to_DM().convert_to(QQ_I).det())


def sq(z):
    return expand(z*z.conjugate())


def complementary(x, y):
    d = x.rows
    first = (eye(d)+x).row_join(x)
    second = y.row_join(eye(d)+y)
    buckets = [0]*(d+1)
    top = [0]*(d+1)
    bottom = [0]*(d+1)
    counts = [0]*(d+1)
    for a in combinations(range(2*d), d):
        b = [i for i in range(2*d) if i not in a]
        k = sum(i >= d for i in a)
        check('complement count', k == sum(i < d for i in b))
        s = (-1)**(sum(a)-d*(d-1)//2)
        u = det(first.extract(range(d), a))
        v = det(second.extract(range(d), b))
        buckets[k] += s*u*v
        counts[k] += 1
        top[k] += sq(u)
        bottom[k] += sq(v)
    for k in range(d+1):
        check('two lists', counts[k] == comb(d, k)**2)
    w = (eye(d)+x).row_join(2*x)
    z = (2*y).row_join(eye(d)+y)
    check('column doubling X', sum(4**k*v for k, v in enumerate(top)) == det(w*w.H))
    check('column doubling Y', sum(4**k*v for k, v in enumerate(bottom)) == det(z*z.H))
    scalar = det(eye(d)+x+y)
    check('bilinear Laplace', expand(sum(buckets)-scalar) == 0)
    check('cycling', det(first.col_join(second)) == scalar)
    return scalar


def finite():
    for d in range(1, 5):
        u = eye(d)
        q = diag(*[I**i for i in range(d)])
        for i, j in product(range(3), repeat=2):
            a = Matrix(d, d, lambda m, n: ((m+i+n*n) % 5-2)+I*(n-m+i))
            b = Matrix(d, d, lambda m, n: int(m == (n+j) % d)+I*(n%2))
            left = q+a/73
            right = q+b/41
            mv = (left+right).inv()
            ra = diag(*[(-1)**((i+l)%3) for l in range(d)])
            rb = diag(*[(-1)**((j+l)%3) for l in range(d)])
            val = complementary((ra-left)*mv, (rb-right)*mv)
            check('relative phases', expand(val*det(left+right)-det(ra+rb)) == 0)
            if ra != rb:
                check('mixed zero', val == 0)
            complementary(a*mv, b*mv)
        for h in (q, -q):
            z = complementary((u-h)*h.H/2, (u-h)*h.H/2)
            check('diagonal phase', sq(z) == 1)


def taylor():
    # Distinct coefficient lists of two arguments cross to opposite samples.
    a, b = symbols('a b', real=True)
    x = Matrix([[1+a+I*b, a*b], [b**2, 1-a*b]])
    y = Matrix([[2-I*b, a*b], [a**2, b]])
    for d in (1, 2):
        f = (eye(d)+x[:d, :d]).row_join(x[:d, :d])
        g = y[:d, :d].row_join(eye(d)+y[:d, :d])
        for i, j in product(range(1, 4), repeat=2):
            s, t = R(i, 11), -R(j, 13)
            total = 0
            for u in combinations(range(2*d), d):
                v = [n for n in range(2*d) if n not in u]
                sign = (-1)**(sum(u)-d*(d-1)//2)
                m = expand(f.extract(range(d), u).det())
                n = expand(g.extract(range(d), v).det())
                for k, l in product(range(2*d+1), repeat=2):
                    left = m.coeff(b, k).subs(a, s)*s**l
                    right = n.coeff(a, l).subs(b, t)*t**k
                    total += sign*left*right
            actual = (eye(d)+x[:d, :d]+y[:d, :d]).subs({a:s, b:t})
            check('crossed parameters', expand(total-det(actual)) == 0)


def trace():
    for n in range(1, 11):
        for rank in range(1, n+1):
            a = Matrix(n, rank, lambda i, j: I**i*int(i%rank == j))
            b = Matrix(n, rank, lambda i, j: (-1)**i*int(i%rank == j))
            m = a*b.T/n
            phases = diag(*[I**i for i in range(n)])
            check('phase removal', (phases*m).trace() == 1)
            check('sample rank', m.rank() == rank)
            check('squared average', rank*sum(sq(z) for z in m) >= 1)
            check('Hilbert Schmidt factors',
                  sum(sq(z) for z in a)*sum(sq(z) for z in b) == n*n)
    for k in range(1, 6):
        r = [R(1, 4**j) for j in range(1, k+1)]
        roots = [R(1, 2**j) for j in range(1, k+1)]
        for i in range(k):
            for e in range(7):
                check('radius majorant', r[i]**e == roots[i]**(2*e))
                check('product expansion',
                      sum(roots[i]**v for v in range(e+1)) <= 1/(1-roots[i]))
        for a, b, j in product(range(7), repeat=3):
            w = r[-1]**(a+b)/4**j
            if w < R(1, 256):
                check('discarded weight', 16*w <= roots[-1]**(a+b)/2**j)
            else:
                check('retained count', j <= 4 and 16*roots[-1]**(a+b) >= 2**j)


if __name__ == '__main__':
    finite()
    taylor()
    trace()
    print(dict(hits))
    print('PASS', sum(hits.values()))

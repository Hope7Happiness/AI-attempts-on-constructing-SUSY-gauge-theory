"""Issue #305. Exact finite tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from sympy import Matrix, Rational as R, I, eye, diag, zeros, Symbol, Poly, expand

hits = Counter()


def tick(name, value):
    if not value:
        raise AssertionError(name)
    hits[name] += 1


def abs2(z):
    return expand(z*z.conjugate())


def row_pair():
    weights = [2, 5]
    w = diag(*weights)
    x, y = R(1, 5)+I/13, -I/9
    m0 = Matrix([[1, I], [2, 1]])/4
    a = Matrix([[I, 1], [-1, 2]])/8
    b = Matrix([[2, 1], [1, I]])/6
    u = Matrix([[I, 1], [0, 1]])/5
    v = Matrix([[1, -I], [2, 2]])/7
    s = Symbol('s')
    left = u*(m0+x*a+s*b)
    right = v*(m0+s*a+y*b)
    xx, yy = left.subs(s, y), right.subs(s, x)
    top = w*(eye(2)+left).row_join(left)*diag(w.inv(), 2*eye(2))
    bottom = w*right.row_join(eye(2)+right)*diag(2*eye(2), w.inv())
    for row, add, arg, first in [(top, xx, y, 1), (bottom, yy, x, 0)]:
        unperturbed = diag(first*eye(2), (1-first)*eye(2))
        base = unperturbed[:2, :] if first else unperturbed[2:, :]
        evaluated = row.subs(s, arg)
        delta = evaluated-base
        g = evaluated*evaluated.adjoint()
        tick('real trace', expand(g.trace()-2-add.trace()-add.trace().conjugate()
                                  -(delta*delta.adjoint()).trace()) == 0)
        tick('Gram', expand(g.det()-sum(abs2(evaluated[:, list(c)].det())
             for c in combinations(range(4), 2))) == 0)
        coeff = [Poly(expand(row[:, list(c)].det()), s)
                 for c in combinations(range(4), 2)]
        roots = [1, -1, I, -I]
        tick('Parseval', expand(sum(sum(abs2(z) for z in f.all_coeffs()) for f in coeff)
             -sum(abs2(f.eval(r)) for f in coeff for r in roots)/4) == 0)
    ans, unweighted = 0, 0
    for c in combinations(range(4), 2):
        other = sorted(set(range(4))-set(c))
        missing = [j for j in range(2) if j not in c]
        incoming = [j-2 for j in c if j >= 2]
        k = len(missing)
        sign = (-1)**(sum(c)-1)
        l = Poly(expand(top[:, list(c)].det()), s)
        r = Poly(expand(sign*bottom[:, other].det()), s)
        nl = 2**k*prod(weights[j] for j in missing)
        nr = 2**k*prod(weights[j] for j in incoming)
        tick('top scaling', expand(l.eval(y)-
             nl*((eye(2)+xx).row_join(xx))[:, list(c)].det()) == 0)
        tick('bottom scaling', expand(r.eval(x)-
             nr*sign*yy.row_join(eye(2)+yy)[:, other].det()) == 0)
        unweighted += l.eval(y)*r.eval(x)/(nl*nr)
        for i, j in product(range(3), repeat=2):
            ans += l.nth(i)*(2*x)**j*r.nth(j)*(2*y)**i/(nl*nr*2**(i+j))
    tick('complement', expand(unweighted-(eye(2)+xx+yy).det()) == 0)
    tick('Taylor bilinear', expand(ans-unweighted) == 0)
    for a in range(1, 13):
        left = Matrix([[a, I], [1, 2]])/7
        right = -eye(2)-left
        tick('mixed zero', (eye(4)+left.col_join(right)*eye(2).row_join(eye(2))).det() == 0)


def weight_count():
    for n in range(1, 7):
        weights = list(range(2, n+2))
        lists = [[prod(q) for q in combinations(weights, k)] for k in range(n+1)]
        for p in [1, 2, 4, 8]:
            sums = [sum(Q(1, j**p) for j in values) for values in lists]
            count = sum(total**2*Q(1, 4**(k*p)) for k, total in enumerate(sums))
            bound = prod((1+Q(1, j**p))**2 for j in weights)
            tick('subset expansion', sum(sums)**2 == bound)
            tick('equal sizes', count <= bound)
            tick('powers', sum(Q(1, 2**(p*r)) for r in range(30)) < 1/(1-Q(1, 2**p)))
            for cutoff in range(2, 25):
                retained = sum(4**k*i*j <= cutoff for k, v in enumerate(lists)
                               for i in v for j in v)
                tick('rank via powers', retained <= count*cutoff**p)
    for i in range(2, 13):
        # Pair of rank-one vectors with a discarded diagonal weight.
        left = Matrix([[1, I], [1, -I]])
        right = Matrix([[1, -1], [I, I]])
        error = left*diag(0, R(1, i))*right.T
        tick('discarded rank', error.rank() == 1)
        tick('discarded trace norm', expand((error*error.adjoint()).trace()) == R(4, i*i))


row_pair()
weight_count()
print(dict(hits))
print("PASS", sum(hits.values()))

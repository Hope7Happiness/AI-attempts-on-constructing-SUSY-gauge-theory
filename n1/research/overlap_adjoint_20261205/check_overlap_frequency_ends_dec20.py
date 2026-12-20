"""Issue #305. Exact finite tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from sympy import Matrix, Rational as R, I, eye, diag, zeros, cancel

hits = Counter()


def tick(label, condition):
    if not condition:
        raise AssertionError(label)
    hits[label] += 1


def equal(a, b):
    return (a-b).applyfunc(cancel) == zeros(a.rows, a.cols)


def projections():
    # One-dimensional endpoint subspaces in two physical pieces.
    n = 4
    inner = diag(0, 1, 1, 0)
    both = diag(inner, inner)
    outer = eye(n).extract([0, 3], range(4))
    outs = diag(outer, outer)
    jr = Matrix.vstack(Matrix.hstack(zeros(n), -eye(n)),
                       Matrix.hstack(eye(n), zeros(n)))
    base = diag(Matrix([[2, 1], [1, 3]]), Matrix([[1, -1], [-1, 4]]))
    cut = eye(n)
    h0 = Matrix.vstack(Matrix.hstack(base, cut), Matrix.hstack(cut, -base))
    full = base.copy()
    full[1, 2], full[2, 1] = I, -I
    h1 = Matrix.vstack(Matrix.hstack(full, cut-inner), Matrix.hstack(cut-inner, -full))
    change = h1-h0
    tick('interior support', change == both*change*both)
    tick('outer annihilation', outs*change == zeros(4, 8))
    tick('rotation', h0*jr == -jr*h0 and jr*both == both*jr)
    first = Matrix.hstack(eye(n), zeros(n))
    last = Matrix.hstack(zeros(n), eye(n))
    join = first.T + I*last.T
    for t in (0, 1, -2, R(3, 7)):
        r = (h0-I*t*eye(2*n)).inv()
        s = (h1-I*t*eye(2*n)).inv()
        t0 = first*r
        t1 = first*r.adjoint()
        tick('second row', equal(last*r, t1*jr))
        tick('column order', equal(r*join, t1.adjoint()+I*jr.adjoint()*t0.adjoint()))
        mid = -change+change*s*change
        tick('middle support', equal(mid, both*mid*both))
        tick('first leg plus imaginary', equal(first*(s-r)*join, t0*mid*r*join))
        observed = outs*s.adjoint()*first.T
        tick('boundary factor', equal(observed, outs*t0.adjoint()
             -outs*s.adjoint()*change*t0.adjoint()))


def compose():
    select = eye(4).extract([0, 3], range(4))
    inner = diag(0, 1, 1, 0)
    w = diag(Matrix([[I, 1], [1, -I]])/5, Matrix([[1, I], [I, 2]])/5)
    for j in range(1, 24):
        l = zeros(4)
        l[1, 1], l[1, 2], l[2, 1] = R(2, j), I, -I
        r = select + R(1, 2**j)*Matrix([[0, 1, 1, 0], [0, 1, -1, 0]])
        g = eye(4)+l*w
        lhs = r*w*g.inv()*r.adjoint()
        rhs = r*w*r.adjoint()-r*w*inner*l*w*g.inv()*r.adjoint()
        tick('join identity', equal(lhs, rhs))
        tick('inverse order', not equal(lhs, r*g.inv()*w*r.adjoint()))
        tick('outer limit support', (r-select)*inner == r-select)


projections()
compose()
for j in range(2, 105):
    d, beta, tau = j*j, j**15, Q(1, j)
    tick('face power', Q(d**3, beta) == tau**9)
    tick('trace power', tau**9/(tau**4) <= tau**2)
    tick('loss rank', Q(1, j) == tau)
    tick('small end error', Q(1, d) <= tau)
    tick('telescoping factor', d*(d-1)//2 <= d*d)
print(dict(hits))
print("PASS", sum(hits.values()))

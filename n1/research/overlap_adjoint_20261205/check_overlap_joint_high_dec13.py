"""Exact algebra tests of the two-copy norm at complex high parameter."""
from collections import Counter
from itertools import product
from sympy import I, Matrix, Rational as F, diag, eye, zeros, simplify, limit, symbols

checks = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError((label, checks[label]))
    checks[label] += 1


def block(a, b, c, d):
    return a.row_join(b).col_join(c.row_join(d))


def square(z):
    return simplify((z.H*z).trace())


for seed, r, t, delta in product(range(3), (0, F(1, 3), F(1, 2)),
                                (0, F(2, 5), 1, 10**7), (0, 1)):
    # One terminal slot and two fine slots, before charge.
    x = r**2
    w = diag(F(seed+1, 4), F(1, seed+2))
    q = Matrix([[F(3, 5), F(-4, 5)]])
    L = diag(1, 1, t)
    a = w.col_join(r*q)
    u = L*(a*a.T+diag(0, 0, 1-x))*L
    k = Matrix([[0, 1], [-1, 0]])
    e = a*k*a.T
    e[:2, :2] = delta*e[:2, :2]
    t0 = u+L*(a*(k*(seed+1))*a.T-e)*L
    check("contact", t0+t0.H == 2*u)
    check("row cost", square(e) <= delta*sum(v**4 for v in w.diagonal())
          + 2*x*max(w.diagonal())**2+x**2)
    check("rank", delta or e.rank() <= 2)
    one = eye(3)
    zero = zeros(3)
    B = block(one, t0, -t0.H, one)
    J = block(zero, one, -one, zero)
    L2 = diag(L, L)
    A = (eye(6)+J).H*B
    check("coercivity identity", A+A.H == 2*diag(one+u, one+u))
    check("contact remainder",
          one+u-(1-x)*(L*L) == diag(x, x, 1)+L*a*a.T*L)
    compressed = L2*B.inv()*L2
    # Sylvester's criterion for the strict bound on these fixtures.
    margin = 2*eye(6)-(1-x)**2*(compressed.H*compressed)
    for j in range(1, 7):
        check("weighted inverse", margin[:j, :j].det() > 0)
    d = square(e)/(2*(1-x)**2)
    for z in (1, I):
        step = z*L*e*L
        y = compressed*block(zero, z*e, -(z*e).H, zero)
        check("ratio", (eye(6)+y).det() * B.det() ==
              (one+(t0+step).H*(t0+step)).det())
        check("quadratic cost", square(y) <= 8*d)
        m = (one+t0.H*t0).inv()
        first = m*(t0.H*step+step.H*t0)
        check("parallel", simplify(first.trace()-y.trace()) == 0)
        second = 2*m*step.H*step-first**2
        check("second", simplify(second.trace()+(y*y).trace()) == 0)
        check("real curvature", abs(second.trace()) <= 8*d)
        check("rank trace", delta or abs(y.trace())**2 <= 32*d)

# One vanishing quartet on the charge circle. The scaled high perturbation
# acts on a separate surviving pair of the tag expansion.
z = symbols('z', real=True)
phase = (1+I*z)/(1-I*z)
v = (1-phase)/2
k = 1/v-1
check("anti-Hermitian", simplify(k+k.conjugate()) == 0)
for s, c in product((0, 1, F(4, 5)), (0, 1, F(2, 7))):
    for used in (0, 1, 2):
        for inserted in (0, 1):
            term = v**2*(s**2/v)**used*c**inserted
            check("saturated pair limit", limit(term, z, 0) ==
                  (s**4*c**inserted if used == 2 else 0))
print(dict(checks))
print('Overlap joint high:', sum(checks.values()), 'exact checks passed')

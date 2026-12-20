"""Exact small-matrix checks of overlap_real_fillings_dec20.md, Issue #305.
Li Botao, OpenAI Codex GPT-6 /root. Requires SymPy.
"""
from collections import Counter
from itertools import product
from sympy import I, Matrix, Poly, Rational as Q, diag, eye, symbols, zeros

tests = Counter()


def check(key, condition):
    if not condition:
        raise AssertionError(key)
    tests[key] += 1


def chart():
    sig = (Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), diag(1, -1))
    y = symbols("y0:3")
    s = sum(x*x for x in y)
    v = sum((x*p for x, p in zip(y, sig)), zeros(2))
    plus = (1-s)*eye(2)+2*I*v
    minus = (1-s)*eye(2)-2*I*v
    check("inverse", (plus*minus-(1+s)**2*eye(2)).expand().is_zero_matrix)
    for a, b in ((plus, minus), (minus, plus)):
        adj = Matrix(3, 3, lambda i, j: (sig[i]*a*sig[j]*b).trace().expand()/2)
        check("bilinear orthogonal", (adj.T*adj-(1+s)**4*eye(3)).expand().is_zero_matrix)
        for v in adj:
            check("degree", Poly(v, *y).total_degree() <= 4)
    # The round metric density is (2/(1+s))^3. S^3 has area 2*pi^2.
    pos = Matrix([1-s, *(2*x for x in y)])/(1+s)
    deriv = pos.jacobian(y)
    check("Haar", ((deriv.T*deriv)*(1+s)**2-4*eye(3)).applyfunc(
        lambda x: x.cancel()).is_zero_matrix)
    for L in range(2, 64, 2):
        for i in range(24*L+1):
            check("clearing", 4*i+2*(48*L-2*i) == 96*L and 48*L >= 2*i)
    for k in (1, 3, 17, 71):
        for L in (2, 12, 42):
            check("degree total", sum(96*L for _ in range(3*k)) == 288*k*L)
    check("contour", (Q(6, 13)+Q(1, 8))**2 < Q(1, 2))
    for x, yval in product((Q(1, 8), 1, 7, 8), (-1, 0, 1)):
        check("ratio", (8-x)**2+yval**2 < (8+x)**2+yval**2)


def rational(h):
    p, q = (8*eye(2)+h)**2, (8*eye(2)-h)**2
    return ((p-q)*(p+q).inv()).applyfunc(lambda x: x.cancel())


def compression():
    # Analytic involution with square one and a varying off-diagonal.
    # Its continued sign is itself. At y=0 and m=0 the physical D is zero.
    def H(y):
        return Matrix([[y*y-1, 2*y], [2*y, 1-y*y]])/(1+y*y)

    gamma = diag(1, -1)
    unit = eye(2)
    frozen = Q(1, 100)+I*Q(1, 300)
    for m, target in product((0, Q(1, 7), 1), (0, frozen)):
        a, b = (1+m)*Q(1, 2), (1-m)*Q(1, 2)
        h0 = H(target)
        err = (b*gamma*(h0-rational(h0))).applyfunc(lambda x: x.cancel())
        exact = a*unit+b*gamma*h0
        if m == target == 0:
            check("massless kernel", exact.is_zero_matrix and err.det() != 0)
        for y in (0, Q(-1, 67), Q(3, 250), frozen):
            h = H(y)
            check("sign", (h*h-unit).applyfunc(lambda x: x.cancel()).is_zero_matrix)
            R = diag(h+8*I*unit, h-8*I*unit)
            W = Matrix.hstack(unit, unit)
            # With L=2 the two residues are both 8.
            check("pole", (8*W*R.inv()*W.T-rational(h)).applyfunc(
                lambda x: x.cancel()).is_zero_matrix)
            approx = a*unit+b*gamma*rational(h)+err
            if y == target:
                check("frozen error", (approx-exact).applyfunc(
                    lambda x: x.cancel()).is_zero_matrix)
            if not m and y:
                check("order matters", gamma*h != h*gamma)
            if y == 0 and target == 0:
                check("zeros included", approx.det() == m*m)
            basis = Matrix([[3, -4*I], [-4*I, 3]])/5
            for r in range(3):
                P = basis[:, r:]
                Q0 = unit[:, :2-r]
                up = Matrix.hstack(R, W.T*Q0)
                lo = Matrix.hstack(-8*b*P.H*gamma*W, P.H*(a*unit+err)*Q0)
                M = Matrix.vstack(up, lo)
                lhs = M.det(method="berkowitz").expand()
                rhs = R.det()*(P.H*approx*Q0).det()
                check("Schur", (lhs-rhs).cancel() == 0)
                check("compression", P.H*P == Q0.H*Q0 == eye(2-r))


def real_floor():
    for u, v, m in product((Q(0), Q(3, 5), Q(5, 13), Q(1)),
                            (Q(1, 90), Q(1, 5), Q(1)),
                            (Q(0), Q(1, 100), Q(1, 2), Q(1))):
        v = max(v, m)
        s = v*v+(1-v*v)*u*u
        check("comparison", m*m+(1-m*m)*u*u <= s and s >= v*v)
        for r in range(5):
            check("slots", (m*m+(1-m*m)*u*u)**(4-r)*v**(2*r) <= s**4)
    for a, c, z in product((Q(1, 10), Q(1, 100)), (Q(0), Q(1, 20)),
                           (Q(3), Q(-13, 5))):
        for x in (c-a, c, c+a):
            check("external root", abs(z)+Q(1, 10) <= 2*abs(x-z))


if __name__ == "__main__":
    chart()
    compression()
    real_floor()
    print("PASS", sum(tests.values()), dict(tests))

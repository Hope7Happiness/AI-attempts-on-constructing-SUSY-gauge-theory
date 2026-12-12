"""Finite Clifford, angular and Laurent tests of the two contact prescriptions."""
from collections import Counter
from itertools import combinations, product
from math import prod
import sympy as s

P = [s.Matrix([[0, 1], [1, 0]]), s.Matrix([[0, -s.I], [s.I, 0]]), s.diag(1, -1)]
I = s.eye(4)
Z = s.zeros(4)
A = range(4)
planes = list(combinations(A, 2))
counts = Counter()


def check(tag, a, b):
    d = a - b
    if isinstance(d, s.MatrixBase):
        ok = d.applyfunc(s.expand) == s.zeros(*d.shape)
    else:
        ok = s.expand(d) == 0
    if not ok:
        raise AssertionError((tag, a, b))
    counts[tag] += 1


def bases():
    eps = s.I*P[1]
    yield ([s.kronecker_product(P[2], s.eye(2))] +
           [-s.kronecker_product(P[1], p) for p in P],
           s.kronecker_product(P[0], eps), 0, 1)
    yield ([s.kronecker_product(P[1], p) for p in P] +
           [s.kronecker_product(P[0], s.eye(2))], s.diag(-eps, eps), 3, -2)


def tests(G, C, time, sig):
    R = (-1 if sig == 1 else 1)*C*G[time]
    B = {(i, j): (G[i]*G[j]-G[j]*G[i])/2 for i, j in product(A, repeat=2)}
    for k in A:
        check("reflection", (-1 if k != time else 1)*R*(G[k]*C).T*R.T,
              (G[k]*C).conjugate())
        check("spin", (C*G[k]).T, C*G[k])
        check("spin", C*G[k]*C.inv(), -G[k].T)
    check("spin", C*C, -I)
    # Test every symmetric Hessian. The first expression contracts the
    # curvature curl in the varied gluino, the second the varied curl.
    for i in A:
        for j in range(i, 4):
            H = I[:, i]*I[:, j].T + I[:, j]*I[:, i].T
            for r, q in planes:
                a = sum((B[k, q]*H[k, r] - B[k, r]*H[k, q] for k in A), Z)
                b = sum((G[k]*C*(C*G[q]*H[k, r] - C*G[r]*H[k, q])
                         for k in A), Z)
                check("rigid", -sig*(a+b), Z)
    for i in A:
        for j in range(i, 4):
            X = (I[:, i]*I[:, j].T + I[:, j]*I[:, i].T)*C
            v = [(C*g)[i, j] for g in G]
            V = sum((v[r]*G[r] for r in A), Z)
            check("Fierz", sum((g*X*g for g in G), Z), -V)
            for r in A:
                chain = sum((G[k]*X*B[r, k] for k in A), Z)
                check("stress before EOM", chain, 2*v[r]*I+G[r]*(X-V))
                check("gluino bracket", -sum((B[r, k]*X*G[k] for k in A), Z),
                      2*v[r]*I+(X-V)*G[r])
    # Independent angular average E[omega^a] on S^3 with integer moments.
    def moment(a):
        if any(x % 2 for x in a):
            return 0
        return s.Rational(prod(prod(range(1, x, 2)) for x in a),
                          prod(range(4, 4+sum(a), 2)))
    # Compute moments of all homogeneous fourth-order test monomials.
    x = s.symbols("x0:4")
    d = s.symbols("d0:4")
    D = sum((G[k]*d[k] for k in A), Z)
    lap = sum(j*j for j in d)
    ops = [lap*(4*d[k]*D-lap*G[k])*C for k in A]
    for powers in product(range(5), repeat=4):
        if sum(powers) != 4:
            continue
        dyad = s.Matrix(4, 4, lambda i, j: moment(tuple(
            powers[k]+int(i == k)+int(j == k) for k in A)))
        q = {p: moment(powers)*B[p]-4*sum((
            B[k, p[1]]*dyad[k, p[0]]-B[k, p[0]]*dyad[k, p[1]]
            for k in A), Z) for p in planes}
        for nu in A:
            avg = sum((q[p]*C*(B[p]*G[nu]).T for p in planes), Z)
            expected = ops[nu].applyfunc(
                lambda y: s.Poly(y, *d).coeff_monomial(powers)
                * prod(s.factorial(i) for i in powers))
            # Multiply both sides by 64*pi**2, retaining the spinor sign.
            check("SS contact", -96*sig*avg, sig*expected)
    for nu in A:
        improvement = [6*d[i]*d[nu]*D -
                       lap*(int(i == nu)*D+d[i]*G[nu]+d[nu]*G[i]) for i in A]
        check("improvement trace", sum((G[i]*improvement[i] for i in A), Z), Z)
        check("improvement divergence", sum((d[i]*improvement[i]*C for i in A), Z),
              ops[nu])
    # Direct derivative at unit-vector directions, using tangential
    # derivatives d omega_i / d z_k = delta_ik - omega_i omega_k there.
    t, u = s.symbols("t u")
    for r, q in planes:
        Wx = sum(((B[k, q]*x[r]-B[k, r]*x[q])*x[k] for k in A), Z)
        Mx = 2*B[r, q]-(4-2*t)*Wx
        for direction in [tuple(I[:, i]) for i in A]+[(s.Rational(1, 2),)*4]:
            sub = dict(zip(x, direction))
            W = Wx.subs(sub)
            U = sum((direction[i]*G[i] for i in A), Z)
            raw = (2*t+2*u-4)*Mx.subs(sub)
            for i in A:
                raw += Mx.diff(x[i]).subs(sub)*(G[i]-direction[i]*U)*U
            check("radial", raw, 4*u*B[r, q]-2*(t+u)*(4-2*t)*W)


if __name__ == "__main__":
    for args in bases():
        tests(*args)
    t, u = s.symbols("t u")
    z = u/(t+u)
    check("Laurent", s.limit(s.limit(z, t, 0), u, 0), 1)
    check("Laurent", s.limit(s.limit(z, u, 0), t, 0), 0)
    for a, b in product((0, 1), repeat=2):
        check("donor phases", s.I**(a+b)*(-1)**(a*b), s.I**(a ^ b))
    print(sum(counts.values()), "checks passed", dict(counts))


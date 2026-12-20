"""Exact finite checks for the quadratic and two-grid vacuum estimate."""
from itertools import product
from sympy import (I, Matrix, Rational, diag, expand, eye, kronecker_product,
                   sqrt, trace, zeros)

checks = 0


def check(predicate):
    global checks
    if not predicate:
        raise AssertionError(checks)
    checks += 1


def quadratic():
    c = Matrix([[0, 1], [0, 0]])
    modes = [kronecker_product(c, eye(2)), kronecker_product(diag(1, -1), c)]
    psi = modes + [x.H for x in modes]
    exchange = zeros(4)
    exchange[2:, :2] = exchange[:2, 2:] = eye(2)
    for a, b in product((0, 1, -1, 2*I, 1-I), repeat=2):
        h = Matrix([[2, a], [a.conjugate(), -3]])
        p = Matrix([[0, b], [-b, 0]])
        ell = h.row_join(p).col_join(p.H.row_join(-h.T))
        check(ell.H == ell and exchange*ell.conjugate()*exchange == -ell)
        quad = -sum((psi[i].H*ell[i, j]*psi[j]
                     for i, j in product(range(4), repeat=2)), zeros(4))/2
        check(quad == quad.H and trace(quad) == 0)
        for i in range(4):
            check(quad*psi[i]-psi[i]*quad ==
                  sum((ell[i, j]*psi[j] for j in range(4)), zeros(4)))
        for state in (eye(4)[:, 0], Matrix([3, 0, 0, 4*I])/5,
                      Matrix([0, 3*I, 4, 0])/5):
            n = Matrix(4, 4, lambda i, j: (state.H*psi[j].H*psi[i]*state)[0])
            check(n*n == n and trace(n) == 2)
            check(expand((state.H*quad*state)[0]-trace((eye(4)-2*n)*ell)/4) == 0)
    for b, d in product((Rational(1, 2), 1, 2, 5), repeat=2):
        density = diag(b*d, b, d, 1)
        triangular = eye(4)+(1+I)*modes[0]*modes[1]
        f = triangular*density*triangular.H
        check(triangular.det() == 1 and f.is_positive_definite)
        check(f.det() == (b*d)**2)
        check((diag(1, 2, 3, 6).inv()*f).det() == (Rational(b*d, 6))**2)


def scalar():
    # g(t) - g(s) = the integral of f except at one point.
    # On [1/4,4] the same-side second derivative costs <=16.
    # Across 1 each Lipschitz cost is <=4.
    grid = [Rational(j, 12) for j in range(3, 49)]
    for s, t in product(grid, repeat=2):
        if s == 1:
            continue
        bound = 8*abs(t-s)
        if (s-1)*(t-1) >= 0:
            check(1/(s*t) <= 16)
            bound = min(bound, 8*(t-s)**2)
        else:
            check(abs(s-t) >= abs(s-1))
        check(bound <= 32*min(1, (s-t)**2/abs(s-1)))
    # Traces of closed signed walks through degree N-1.
    for n in range(3, 15):
        shifts = []
        for seam in (1, -1):
            t = zeros(n)
            for i in range(n):
                t[i, (i+1) % n] = 1 if i+1 < n else seam
            shifts.append(t+t.T)
        a = b = eye(n)
        for _ in range(n):
            check(trace(a) == trace(b))
            a, b = a*shifts[0], b*shifts[1]
        check(trace(a-b) == 4*n)


def shifted_grid():
    # Four sites, L=2. Antiperiodic input, periodic output.
    z = (1+I)/sqrt(2)
    ap = [expand(z*I**j) for j in range(4)]
    periodic = [I**j for j in range(4)]
    delta = [expand(q/z) for q in periodic]
    identity = eye(2)

    def symbol(k):
        x = (k+k.conjugate())/2
        y = (k-k.conjugate())/(2*I)
        q = Matrix([[x, y], [y, -x]])
        check((q*q).expand() == identity)
        return q, (5*identity+3*q)/4

    for sign in (-1, 1):
        phase = [-1, sign*I, 1, 1]

        def coefficient(nu):
            return expand(sum(phase[x]*nu.conjugate()**x for x in range(4))/4)

        h = [coefficient(nu) for nu in delta]
        check(expand(sum(r*r.conjugate() for r in h)) == 1)
        energy = sum((2-nu-nu.conjugate())*r*r.conjugate()
                     for nu, r in zip(delta, h))
        gradient = [phase[x+1]-phase[x] for x in range(3)]+[-phase[0]-phase[-1]]
        check(expand(energy-sum(d*d.conjugate() for d in gradient)/4) == 0)
        for k, q in product(ap, periodic):
            x, source = symbol(k)
            y, target = symbol(q)
            p = (identity+sign*x)/2
            s = Rational(5+3*sign, 4)
            check((source*p-s*p).expand() == zeros(2))
            nu = expand(q*k.conjugate())
            weight = expand(coefficient(nu)*coefficient(nu).conjugate())
            lhs = 0
            for branch in (-1, 1):
                t = Rational(5+3*branch, 4)
                projection = (identity+branch*y)/2
                lhs += (s-t)**2*weight*trace(projection*p)
            diff = target-source
            check(expand(lhs-weight*trace(p*diff.H*diff)) == 0)
            check(expand(trace(p*diff.H*diff)-Rational(9, 16)*
                         (2-nu-nu.conjugate())) == 0)


if __name__ == "__main__":
    quadratic()
    scalar()
    shifted_grid()
    print(checks, "exact checks")

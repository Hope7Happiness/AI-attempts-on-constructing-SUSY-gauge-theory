"""Finite algebra in the two-cut electric correlation argument."""
from collections import Counter
from fractions import Fraction as F

from sympy import Matrix, Rational, I, Symbol, diag, diff, eye, kronecker_product, zeros
from itertools import product

counts = Counter()


def check(label, predicate):
    if not predicate:
        raise AssertionError(label)
    counts[label] += 1


def centers():
    for a, b in product(range(1, 7), repeat=2):
        root_k = diag(a, b)
        root_b = Matrix([[b+2, 1], [1, a+2]])
        root_k_out = diag(b+1, a+1)
        root_b_out = Matrix([[a+1, -1], [-1, b+1]])
        g = root_b*root_k
        h = root_b_out*root_k_out
        x = Matrix([[0, -1], [1, 0]])
        mixed = root_b_out.inv()*(x*root_b**2-root_b_out**2*x)*root_b.inv()
        w = root_k_out*x*root_k.inv()
        v = root_k_out.inv()*x*root_k
        check("subtracted transfer", w*(g.T*g)-(h.T*h)*v == h.T*mixed*g)
        check("commutator ordering", mixed == root_b_out.inv()*x*root_b -
              root_b_out*x*root_b.inv())


def force():
    z = Symbol("z")
    for m in range(1, 17):
        # The Wilson plaquette around the identity has deficit
        # 1-cos(z/2), with quadratic coefficient 1/8.
        curl = Matrix([[1, -1, 1, -1]])
        magnetic = ((curl*Matrix([z, m*z, 2*z, 0]))[0])**2/8
        hessian = curl.T*curl
        row = Matrix([1, m, 2, 0])
        check("Hessian scale", 4*diff(magnetic, z, 2) == (row.T*hessian*row)[0])
        gradient = -(hessian*row)/4
        check("force sign", -4*gradient == hessian*row)
    # Skew real derivatives and a non-real positive spectator matrix.
    c = Matrix([[2, I], [-I, 2]])
    state = Matrix([1, I, 2-I, 2, 3*I, 1-2*I])
    d = Matrix([[0, 1, 0], [-1, 0, 1], [0, -1, 0]])
    e = Matrix([[0, 0, 1], [0, 0, 0], [-1, 0, 0]])
    for k in range(1, 18):
        a, b = diag(k, 2, 3), diag(3, 2*k, 1)
        skew = (a*d).H*(b*e)-(b*e).H*(a*d)
        r = -(d*a*b-a*b*d)*e + (e*a*b-a*b*e)*d - a*b*(d*e-e*d)
        term = (state.H*kronecker_product(c, skew)*state)[0].expand()
        check("static skew product", skew == r and term.as_real_imag()[0] == 0)


def spectral():
    for j in range(1, 113):
        for i in range(1, j+1):
            r = F(i, j)
            h = (1-r)**2/r
            check("root", (2+h-abs(1/r-r))/2 == r)
            x, y = 1, (1-r)
            # y denotes sqrt(r) times the spatial column.
            check("recurrence", (1-r)*x == y and (1-r)*y == r*h*x)
            check("unit endpoint", (1-r == 0) == (h == 0))
    r = diag(0, 1, Rational(2, 3))
    h = diag(0, 0, Rational(1, 6))
    x = Matrix([0, 1, 2])
    for _ in range(8):
        check("kernel removed", (eye(3)-r)**2*x == r*h*x and x[0] == 0)
        x = h*x
    check("no spurious kernel", (eye(3)-r)**2*Matrix([1, 0, 0]) != zeros(3, 1))


if __name__ == "__main__":
    centers()
    force()
    spectral()
    print(dict(counts))
    print("PASS", sum(counts.values()))

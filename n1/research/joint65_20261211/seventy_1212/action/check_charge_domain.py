"""Exact finite tests for the two actions in domain.md.

The hard boson ceiling is omitted from input columns when testing CCR.
Requires SymPy. No extrapolation from a finite Fock space is used.
"""
from collections import Counter
from itertools import product

import sympy as s


counts = Counter()


def equal(label, left, right):
    if isinstance(left, s.MatrixBase):
        diff = (left-right).applyfunc(s.expand)
        if diff != s.zeros(*diff.shape):
            raise AssertionError((label, diff))
    elif s.expand(left-right) != 0:
        raise AssertionError((label, left, right))
    counts[label] += 1


def contractions():
    # Basis |b1,b2,f1,f2>, each boson occupation ranging from 0 to 2.
    b = s.SparseMatrix([[0, 1, 0], [0, 0, s.sqrt(2)], [0, 0, 0]])
    f = s.SparseMatrix([[0, 1], [0, 0]])
    two, three = s.eye(2), s.eye(3)
    z = s.diag(1, -1)

    def tensor(*factors):
        return s.SparseMatrix(s.kronecker_product(*factors))

    a = (tensor(b, three, two, two), tensor(three, b, two, two))
    c = (tensor(three, three, f, two), tensor(three, three, z, f))
    interior = s.diag(1, 1, 0)
    low = tensor(interior, interior, two, two)
    I = tensor(three, three, two, two)
    empty = s.SparseMatrix.zeros(36, 36)
    pairs = list(product(range(2), repeat=2))

    def contract(name, left, right, expected):
        equal(name, (left*right+right*left)*low, expected*low)

    for (i, j), (k, l) in product(pairs, repeat=2):
        x, y = a[i].H*c[j], a[k].H*c[l].H
        contract("X with Y", x, y, int(j == l)*a[i].H*a[k].H)
        contract("X with Yadj", x, y.H, -int(i == k)*c[j]*c[l])
        contract("Y with Y", a[i].H*c[j].H, y, empty)
        contract("X with X", x, a[k].H*c[l], empty)

    A = s.Matrix([[2, s.I], [1-s.I, 1]])
    K = s.Matrix([[1-s.I, 2], [-s.I, 1]])
    L = s.Matrix([[3+s.I, -1], [1, 2*s.I]])

    def term(M, left, right):
        return sum((M[i, j]*left[i].H*right[j] for i, j in pairs), empty)

    creators = [row.H for row in c]
    X = term(A, a, c)
    Y = term(K, a, creators)
    Z = term(L, a, creators)
    contract("conversion", X, X.H, term(A*A.H, a, a)+term(A.H*A, c, c))
    for other, matrix in ((Y, K), (Z, L)):
        scalar = s.trace(K*matrix.H)
        expected = scalar*I+term(K*matrix.H, a, a)-term(K.T*matrix.conjugate(), c, c)
        contract("polarized pairs", Y, other.H, expected)
        equal("pair scalar", (other.H*Y)[0, 0], scalar)
    # The fermionic trace bound does not grow with the boson occupations.
    occ = term(A.H*A, c, c)
    equal("CAR trace", s.trace(A.H*A)*I-occ,
          term((A.H*A).T, creators, creators))


def waves():
    x = s.Matrix([[0, 1], [1, 0]])
    y = s.Matrix([[0, -s.I], [s.I, 0]])
    z = s.diag(1, -1)
    unit = s.eye(4)
    axes = s.eye(3).columnspace()
    directions = [*axes, -axes[0], -axes[1], -axes[2],
                  s.Matrix([1, 2, 2])/3, s.Matrix([-3, 0, 4])/5]
    for name, t, spatial, C, sign in (
        ("Wilson", z, -y, s.kronecker_product(x, s.I*y), -1),
        ("overlap", x, y, s.diag(-s.I*y, s.I*y), 1),
    ):
        time = s.kronecker_product(t, s.eye(2))
        gamma = [s.kronecker_product(spatial, p) for p in (x, y, z)]
        R = sign*C*time
        residue = s.Rational(1, 2) if name == "Wilson" else 1

        def g(v):
            return sum((v[j]*gamma[j] for j in range(3)), s.zeros(4))

        def P(n):
            return unit-s.I*time*g(n)

        for n in directions:
            W = -sign*residue*R*(time+s.I*g(n))*C
            equal(name+" reflected transpose", W.T, residue*P(n))
            equal(name+" odd cancellation", P(n)+P(-n), 2*unit)
            for m in directions:
                equal(name+" angular", P(n)*P(m)*P(n), 2*(1+n.dot(m))*P(n))
            for unit_vector in axes:
                # Sum over the projected Cartesian frame, avoiding chart choices.
                e = unit_vector-n.dot(unit_vector)*n
                r = 7
                B = -(r*time+s.I*r*g(n))*g(e)*time/s.sqrt(2*r)
                equal(name+" curl", B, s.sqrt(s.Rational(r, 2))*g(e)*P(n))
                for m in directions:
                    equal(name+" pair", B*P(m)*B.H,
                          r*e.dot(e)*(1+n.dot(m))*P(n))
        # Exact spherical moment, in units of pi, for the z axis.
        u = s.Symbol("u", real=True)
        moment = s.integrate(1-u**2, (u, -1, 1))
        equal(name+" radial coefficient", 3*2*residue*moment,
              4 if name == "Wilson" else 8)
        equal(name+" scalar symmetry", R.T, R)
        equal(name+" adjoint pairing", R*R, unit)


if __name__ == "__main__":
    contractions()
    waves()
    for label, count in sorted(counts.items()):
        print(label, count)
    print("passed", sum(counts.values()))


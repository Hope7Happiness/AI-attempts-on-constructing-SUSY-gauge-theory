"""Exact finite tests for the two-ended overlap current expansion."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations
from pathlib import Path
from runpy import run_path

import sympy as s


counts = Counter()
donor = run_path(str(Path(__file__).resolve().parents[1]/"overlap_adjoint_20261205"
                    /"check_ward_mass_response.py"))
gamma, chir, C = donor["donor_spin"]()
ci = C.inv()
I = s.eye(4)


def check(what, cond):
    assert cond, what
    counts[what] += 1


def spin():
    planes = [gamma[i]*gamma[j] for i, j in combinations(range(4), 2)]
    for mu, nu in product(range(4), repeat=2):
        contact = -3*sum((b*gamma[mu]*ci*(b*gamma[nu]).T for b in planes), s.zeros(4))
        expect = 24*(int(mu == nu)*I-gamma[mu]*gamma[nu]/4)*ci
        check("full ordered spin contact", contact == expect)
        for b in planes:
            check("transposed row", ci*(b*gamma[nu]).T == gamma[nu]*b*ci)
            check("opposite gluino chirality", chir*b*gamma[mu] == -b*gamma[mu]*chir)
    for mu in range(4):
        for sign in [-1, 1]:
            # Temporal or spatial one-axis half-overlap symbol at a nonzero angle.
            D = (I+(-3*I+sign*4*s.I*gamma[mu])/5)/2
            for m in [s.S.Zero, s.Rational(1, 31), s.Rational(1, 2), s.S.One]:
                B = m*I+(1-m)*D
                A = chir*B
                check("Hermitian", A.H == A and A**2 == B.H*B)
                check("mass law", A**2 == m*m*I+(1-m*m)*D.H*D)
                check("column sign", -A.inv()*chir*ci == -B.inv()*ci)
                check("thermal transpose", B.T*C == C*B.H)


def residual():
    # Coupled Hermitian blocks, K not self-adjoint, exact low projections.
    for d in range(1, 6):
        unitary = s.diag(s.Matrix([[3, 4], [-4, 3]])/5, 1, s.I)
        vals = s.diag(s.Rational(-1, 2*d), s.Rational(1, 2*d+1), -1, 1)
        A = unitary*vals*unitary.H
        inv = A.inv()
        for j in range(3):
            K = s.Matrix(4, 4, lambda u, v: s.Rational(u-2*v, 7)+s.I*(j+1)*int(u == v+1))
            R = (A*K-I).expand()
            check("ordered residual", (K-K.H*R+R.H*inv*R).expand() == inv)
            for k in range(5):
                P = unitary*s.diag(*(int(i < k) for i in range(4)))*unitary.H
                check("spectral projection", P*P == P == P.H and A*P == P*A)
                diff = R.H*inv*P*R-P*inv*P+K.H*P+P*K-K.H*A*P*K
                check("soft subtraction", diff.expand() == s.zeros(4))


def curvature():
    # Correlated base/swap values. Split before taking expectation.
    for h, b, x, y, z in product([2, 7], [16, 81], range(10), range(10), range(10)):
        v = x*min(1, Q(2*(y+z), b))
        upper = x if x >= h else sum(Q(2, b)*(h*q if q >= h else Q(x*x+q*q, 2))
                                         for q in (y, z))
        check("rough bound", v <= upper)
    for a, b in product(range(0, 33, 2), repeat=2):
        if (a-b) % 4 == 0:
            check("nullity parity", (a+b) % 4 == 0)


if __name__ == "__main__":
    spin()
    residual()
    curvature()
    print(dict(counts))
    print("Exact finite checks passed:", sum(counts.values()))

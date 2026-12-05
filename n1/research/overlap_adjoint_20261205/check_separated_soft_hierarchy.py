"""Exact tests of paired minor bounds with degeneracies, interference and a kernel."""
from itertools import combinations
from math import prod

import sympy as sp


def quaternion(real=0, i=0, j=0, k=0):
    a = real + sp.I*i
    b = j + sp.I*k
    return sp.Matrix([[a, b], [-sp.conjugate(b), sp.conjugate(a)]])


def gram_coefficients(matrix):
    gram = (matrix * matrix.H).applyfunc(sp.expand_complex)
    return (sp.trace(gram)/2, sp.sqrt(gram.det()))


def paired_gram_inequality():
    one, ii = quaternion(1), quaternion(i=1)
    jj, kk = quaternion(j=1), quaternion(k=1)
    def block_row(*blocks):
        return sp.Matrix.hstack(*blocks)

    left = sp.Matrix.vstack(block_row(one, ii, jj), block_row(kk, one, ii))
    right = sp.Matrix.vstack(block_row(jj, one, ii), block_row(ii, kk, one))
    whole = left * right.H
    left_coeff = gram_coefficients(left)
    right_coeff = gram_coefficients(right)
    actual = gram_coefficients(whole)
    envelope = [a*b for a, b in zip(left_coeff, right_coeff)]
    assert all(0 < a < b for a, b in zip(actual, envelope))
    legs = [left[:, 2*i:2*i+2]*right[:, 2*i:2*i+2].H for i in range(3)]
    assert actual[0] != sum(gram_coefficients(leg)[0] for leg in legs)
    # Two paired lines with opposite signs have complete destructive interference.
    assert block_row(one, one)*block_row(one, -one).H == sp.zeros(2)
    print("interfering quaternionic degrees one and two", actual, "bounds", envelope)


def reflection(vector):
    column = sp.Matrix(vector)
    return sp.eye(column.rows) - 2*column*column.T/(column.T*column)[0]


def projector_pair(frame, x, y):
    a, b = frame.T*x*frame, frame.T*y*frame
    return sp.trace(a)*sp.trace(b) - sp.trace(a*b)


def canonical_probe_generator():
    # Real entries here act on complete quaternionic lines. There is one exact
    # line in each chirality and three positive matched quartets.
    e = sp.diag(reflection([1, 1, 2, 2]), reflection([2, -1, 1, 3]))
    plus, minus = (1, 2, 3), (5, 6, 7)
    kernel = [0, 4]
    strength = [sp.Rational(3, 4), sp.Rational(3, 4), sp.Rational(4, 3)]
    singular_squared = [1/(1+v*v) for v in strength]
    site = sp.diag(1, 0, 0, 0, 1, 0, 0, 0)
    other = sp.diag(0, 0, 1, 0, 0, 0, 1, 0)
    # A positive noncommuting kinetic probe is also legitimate.
    kinetic = sp.eye(8) - sp.diag(reflection([1, 0, 1, 1]), reflection([0, 1, 1, 2]))/2
    rot2 = sp.Matrix([[3, -4], [4, 3]])/5
    rotated = e * sp.diag(1, rot2, 1, 1, rot2, 1)
    assert e.T*e == rotated.T*rotated == sp.eye(8)
    terminal = sp.diag(reflection([2, 1, 0, 1])[:3, :], reflection([1, 0, 1, 1])[:3, :])
    block_zero = terminal*e[:, kernel]
    zero_gram = block_zero.T*block_zero
    remove = sp.eye(terminal.rows) - block_zero*zero_gram.inv()*block_zero.T

    for test in (site, other, kinetic):
        # Values on a 4-by-4 integer grid determine the two-variable polynomial
        # of bidegree at most (3,3), including every equal-occupancy coefficient.
        coefficient = sp.zeros(4)
        for k in range(4):
            for l in range(4):
                for i in combinations(range(3), k):
                    for j in combinations(range(3), l):
                        ids_plus = [plus[h] for h in i]
                        ids_minus = [minus[h] for h in j]
                        ids = kernel + ids_plus + ids_minus
                        spectral = prod(strength[h] for h in i+j)
                        coefficient[k, l] += spectral * projector_pair(e[:, ids], site, test)
                        raw = prod(singular_squared)*spectral
                        powers = [int(h in i)+int(h in j) for h in range(3)]
                        no_poles = prod(u**(1-sp.Rational(a, 2))*(1-u)**sp.Rational(a, 2)
                                        for a, u in zip(powers, singular_squared))
                        assert raw == no_poles
                        if k == l and test == site:
                            enlarged = terminal * e[:, ids]
                            lp = remove*terminal*e[:, ids_plus]
                            rm = remove*terminal*e[:, ids_minus]
                            assert (enlarged.T*enlarged).det() == (
                                zero_gram.det() * (lp.T*lp).det() * (rm.T*rm).det()
                            )

        for z in range(4):
            for w in range(4):
                gains = [z*v for v in strength] + [w*v for v in strength]
                d = [g/(1+g) for g in gains]
                compressed = sp.diag(1, *d[:3], 1, *d[3:])
                expected = sum(coefficient[i, j]*z**i*w**j for i in range(4) for j in range(4))
                for basis in (e, rotated):
                    occupation = basis*compressed*basis.T
                    # Mixed second derivative of the positive determinant at
                    # identity, with complementary spectral weights restored.
                    reading = prod(1+g for g in gains) * (
                        sp.trace(occupation*site)*sp.trace(occupation*test)
                        - sp.trace(occupation*site*occupation*test)
                    )
                    assert reading == expected
        assert coefficient[2, 2] > 0 and coefficient[1, 1] > 0
    print("three probes, all 16 strength nodes, rotated degenerate lines, pole powers and kernel Schur minors passed")


if __name__ == "__main__":
    paired_gram_inequality()
    canonical_probe_generator()

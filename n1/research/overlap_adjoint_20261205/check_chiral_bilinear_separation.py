"""Exact site-pair, physical Fourier, and undivided centered-Pfaffian checks."""

from itertools import combinations, product
from pathlib import Path
from runpy import run_path

import sympy as sp


cached_pfaffian = run_path(str(Path(__file__).with_name("check_compensated_mass_sharp.py")))["cached_pfaffian"]
# Four positive quaternionic lines at three fine sites and two negative spectator lines.
SITES = (0, 8, 16)
LINE_SITE = (0, 0, 1, 2)
PAIR = sp.Matrix([[0, 1], [-1, 0]])
REALITY = sp.diag(*([PAIR]*6))
CHIRALITY = sp.diag(*([1]*8+[-1]*4))
CHARGE = -REALITY*CHIRALITY
INDICES = tuple(range(12))
COORD = sp.symbols("s0 s1 s2")


def rotation(i, j, c, s, unit):
    matrix = sp.eye(8)
    first, second = slice(2*i, 2*i+2), slice(2*j, 2*j+2)
    matrix[first, first] = matrix[second, second] = c*sp.eye(2)
    matrix[first, second], matrix[second, first] = s*unit, -s*unit.H
    return matrix


def paired_frame():
    phase = sp.diag(sp.I, -sp.I)
    left = (sp.Rational(3, 5), sp.Rational(4, 5))
    right = (sp.Rational(5, 13), sp.Rational(12, 13))
    matrix = (rotation(0, 3, *left, sp.eye(2))*rotation(2, 3, *right, phase)
              *rotation(1, 3, *left, PAIR)*rotation(0, 2, *left, phase*PAIR))
    frame = sp.diag(matrix, sp.eye(4))
    assert frame.H*frame == sp.eye(12) and frame*REALITY == REALITY*frame.conjugate()
    return frame


def fine_operator(frame, zero_lines):
    """A normal half-overlap-circle fixture with a nontrivial hard pair."""
    matrix = sp.eye(12)
    for line in zero_lines:
        matrix[2*line:2*line+2, 2*line:2*line+2] = sp.zeros(2)
    # Mix positive line 3 with negative line 5 when both survive.
    if not {3, 5}.intersection(zero_lines):
        first, second = slice(6, 8), slice(10, 12)
        matrix[first, first] = matrix[second, second] = sp.Rational(16, 25)*sp.eye(2)
        matrix[first, second] = -sp.Rational(12, 25)*sp.eye(2)
        matrix[second, first] = sp.Rational(12, 25)*sp.eye(2)
    matrix = (frame*matrix*frame.H).applyfunc(sp.expand)
    assert matrix.H == CHIRALITY*matrix*CHIRALITY
    assert matrix+matrix.H == 2*matrix.H*matrix
    assert (CHARGE*matrix).T == -CHARGE*matrix
    return matrix


def pair_law(frame):
    kernel = frame[:, :4]
    compressed = []
    for site in range(len(SITES)):
        rows = [i for i in range(8) if LINE_SITE[i//2] == site]
        restricted = kernel[rows, :]
        compressed.append(restricted.H*restricted)
    assert sum(compressed, sp.zeros(4)) == sp.eye(4)
    assert compressed[1]*compressed[2] != compressed[2]*compressed[1]
    half_trace = lambda matrix: sp.trace(matrix)/2
    probabilities = sp.Matrix(3, 3, lambda x, y: (half_trace(compressed[x])*half_trace(compressed[y])
                                                  - half_trace(compressed[x]*compressed[y]))/2)
    assert probabilities == probabilities.T and all(p >= 0 for p in probabilities)
    assert sum(probabilities) == 1 and probabilities[0, 0] > 0
    assert probabilities[1, 1] == probabilities[2, 2] == 0
    for x in range(3):
        assert sum(probabilities.row(x)) == half_trace(compressed[x])/2
    # Physical momenta 2*pi*n on a unit spatial circle with N=32.
    characteristics = []
    for n in range(4):
        phases = [sp.I**(n*(x//8)) for x in SITES]
        H = sum((phase*matrix for phase, matrix in zip(phases, compressed)), sp.zeros(4))
        direct = sum(phases[x]*sp.conjugate(phases[y])*probabilities[x, y]
                     for x, y in product(range(3), repeat=2))
        fourier = sp.expand((abs(half_trace(H))**2-half_trace(H*H.H))/2)
        assert direct == fourier and direct.is_real and -1 <= direct <= 1
        if n == 1:
            assert sp.im(half_trace(H)) != 0 and H*H.H != H.H*H
        characteristics.append(direct)
    assert characteristics[0] == 1 and characteristics[1] == characteristics[3]
    return probabilities, characteristics


def exact_polynomials(matrix):
    """Full Berezin integral by complementary Pfaffians, including zero vacuum."""
    skew = CHARGE*matrix
    pf = cached_pfaffian(skew)
    orientation = cached_pfaffian(CHARGE)(INDICES)
    centered, raw = 0, 0
    strengths = [COORD[site] for site in LINE_SITE]
    for n in range(5):
        for selected in combinations(range(4), n):
            keep = tuple(i for i in INDICES if i//2 not in selected)
            # Deleting complete adjacent pairs preserves the exterior ordering.
            coefficient = pf(keep)*sp.prod(CHARGE[2*i, 2*i+1] for i in selected)/orientation
            term = coefficient*sp.prod(strengths[i] for i in selected)
            raw += term
            centered += term*sp.prod(1-strengths[i] for i in range(4) if i not in selected)
    return sp.Poly(centered, *COORD), sp.Poly(raw, *COORD)


def check_berezin(frame, law):
    # Positive singular values on the mixed hard block are 4/5 with multiplicity four.
    reduced_weight = sp.Rational(16, 25)
    quadratic = sum(law[x, y]*COORD[x]*COORD[y] for x, y in product(range(3), repeat=2))
    quadratics = [sp.prod(pair) for pair in combinations(COORD, 2)] + [s**2 for s in COORD]
    for zero_lines in ((0, 1), (), (0, 4), (4, 5), (0, 1, 2, 3)):
        matrix = fine_operator(frame, zero_lines)
        centered, raw = exact_polynomials(matrix)
        if zero_lines == (0, 1):
            assert centered == sp.Poly(reduced_weight*quadratic, *COORD)
            assert raw.coeff_monomial(1) == 0
            for term in quadratics:
                assert raw.coeff_monomial(term) == centered.coeff_monomial(term)
        elif not zero_lines:
            assert centered.as_expr() == reduced_weight
            assert all(raw.coeff_monomial(term) != 0 for term in quadratics if term != COORD[1]**2 and term != COORD[2]**2)
        elif len(zero_lines) == 4:
            assert centered.as_expr() == COORD[0]**2*COORD[1]*COORD[2]
        else:
            assert centered.is_zero and raw.is_zero
        # Independent direct Pf(C D_S), with rational (1-S)^(1/2) at all sites.
        roots = (sp.Rational(2, 3), sp.Rational(3, 5), sp.Rational(4, 5))
        square_root = sp.diag(*[roots[site] for site in LINE_SITE for _ in range(2)], *([1]*4))
        source = sp.eye(12)-square_root*square_root
        direct = cached_pfaffian(CHARGE*(source+square_root*matrix*square_root))(INDICES)
        assert direct/cached_pfaffian(CHARGE)(INDICES) == centered.as_expr().subs(
            dict(zip(COORD, [1-v*v for v in roots])))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    frame = paired_frame()
    law, values = pair_law(frame)
    check_berezin(frame, law)
    print(f"PASS: positive contact {law[0, 0]}, normalized marginals, Fourier modes {values}.")
    print("PASS: undivided local-pair coefficients and direct centered Pfaffians on five kernel strata.")

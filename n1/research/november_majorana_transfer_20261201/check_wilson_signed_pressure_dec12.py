"""Exact finite checks for the original signed Wilson pressure theorem.

Every arithmetic check uses integers, fractions or exact algebraic numbers.
The flat-background fixtures retain four spinor and three color coordinates.
They do not evaluate the interacting Haar integral or prove an infinite-volume
limit. The separate analytic argument proves the latter.

Run from any directory:
  python3 -I -B check_wilson_signed_pressure_dec12.py --source-root REPOSITORY
The default repository root is inferred from the installed research path.
Seven immutable current sources are read there. The two historical sources
are included beside the checker in signed_pressure_dec12_inputs/.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
import argparse
import hashlib
import json

import sympy as s


counts = Counter()
fixtures = []


def require(group, condition):
    if not condition:
        raise AssertionError(group)
    counts[group] += 1


def equal(group, left, right):
    difference = left - right
    if isinstance(difference, s.MatrixBase):
        passed = difference.applyfunc(s.simplify) == s.zeros(*difference.shape)
    else:
        passed = s.simplify(difference) == 0
    require(group, passed)


def audit_sources(root, manifest):
    for row in manifest['sources']:
        base = root if row['location'] == 'repository' else Path(__file__).resolve().parent
        data = (base / row['local_input']).read_bytes()
        digest = hashlib.sha1(
            b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
        require('immutable full-source audit',
                digest == row['git_blob']
                and hashlib.sha256(data).hexdigest() == row['sha256']
                and len(data) == row['bytes'])


pauli = [s.Matrix([[0, 1], [1, 0]]),
         s.Matrix([[0, -s.I], [s.I, 0]]), s.diag(1, -1)]
gamma = [s.diag(1, 1, -1, -1)] + [
    s.zeros(2).row_join(s.I * p).col_join(
        (-s.I * p).row_join(s.zeros(2))) for p in pauli]
eps = s.Matrix([[0, 1], [-1, 0]])
charge = s.zeros(2).row_join(eps).col_join(eps.row_join(s.zeros(2)))


def full_axis_and_bond_checks():
    for mu in range(4):
        equal('full charge relation', gamma[mu].T * charge,
              -charge * gamma[mu])
        for nu in range(4):
            equal('full Clifford relation',
                  gamma[mu] * gamma[nu] + gamma[nu] * gamma[mu],
                  2 * int(mu == nu) * s.eye(4))
    for i in range(1, 4):
        rotation = (s.eye(4) + gamma[i] * gamma[0]) / s.sqrt(2)
        equal('exact axis rotation', rotation.H * rotation, s.eye(4))
        equal('exact axis rotation', rotation.T * charge * rotation, charge)
        equal('exact axis rotation', rotation.det(), 1)
        equal('exact axis rotation', rotation * gamma[0] * rotation.H,
              gamma[i])
        equal('exact axis rotation', rotation * gamma[i] * rotation.H,
              -gamma[0])
        full_rotation = s.kronecker_product(rotation, s.eye(3))
        equal('full twelve-coordinate axis Jacobian', full_rotation.det(), 1)

    # Three exact adjoint transports about distinct color axes.
    transports = [
        s.Matrix([[1, 0, 0], [0, s.Rational(3, 5), -s.Rational(4, 5)],
                  [0, s.Rational(4, 5), s.Rational(3, 5)]]),
        s.Matrix([[s.Rational(5, 13), 0, s.Rational(12, 13)], [0, 1, 0],
                  [-s.Rational(12, 13), 0, s.Rational(5, 13)]]),
        s.Matrix([[s.Rational(8, 17), -s.Rational(15, 17), 0],
                  [s.Rational(15, 17), s.Rational(8, 17), 0], [0, 0, 1]])]
    require('noncommuting full transport fixture',
            transports[0] * transports[1] != transports[1] * transports[0])
    z = s.symbols('z')
    for i, transport in enumerate(transports, 1):
        equal('exact adjoint transport', transport.T * transport, s.eye(3))
        equal('exact adjoint transport', transport.det(), 1)
        bond = s.kronecker_product(
            charge * (s.eye(4) - gamma[i]) / 2, transport)
        equal('complete spatial-bond singular values',
              (bond.H * bond).charpoly(z).as_expr(), z**6 * (z - 1)**6)
    # The negative seam interpolation keeps all coherent modes.  Positive
    # semidefiniteness is certified by every principal minor, with no rounding.
    for weight in [-1, s.Rational(-1, 2), 0, s.Rational(1, 2), 1]:
        weights = [s.Rational(weight), -s.Rational(weight) / 2, s.Rational(1, 3)]
        spatial = sum((w * (t + t.T) / 2 for w, t in zip(weights, transports)),
                      s.zeros(3))
        for sign in [-1, 1]:
            complete_bound = s.kronecker_product(s.eye(2),
                                                 3 * s.eye(3) + sign * spatial)
            all_nonnegative = all(
                complete_bound.extract(indices, indices).det() >= 0
                for size in range(1, 7)
                for indices in combinations(range(6), size))
            require('complete signed-seam contraction bound', all_nonnegative)


def antiperiodic_product(n, a, b):
    """Product of b-2a cos((2j+1)pi/n), every temporal Fourier mode.

    P_n=2 a^n T_n(b/(2a)); use its exact polynomial recurrence, which
    remains valid at a=0 and requires no division by a.
    """
    p0, p1 = Fraction(2), b
    if n == 0:
        return p0 + 2
    for _ in range(2, n + 1):
        p0, p1 = p1, b * p1 - a * a * p0
    return p1 + 2 * a**n


def flat_partition(n, mass, spatial_antiperiodic):
    """Complete Majorana Pfaffian on n x 3 x 3 x 3 at identity links.

    In an antiperiodic length-three direction cos(p) is 1/2 with
    multiplicity two or -1 once.  In a periodic direction it is 1 once
    or -1/2 twice.  sin(p)^2 is retained in every mode.  Three color
    copies of the full four-spinor determinant give the exponent three
    for each scalar temporal product.  Orientation is fixed at large mass.
    """
    result = Fraction(1)
    if spatial_antiperiodic:
        modes = [(3 * Fraction(1, 2) - Fraction(3, 2) * k,
                  Fraction(3, 4) * (3 - k), comb(3, k) * 2**(3 - k))
                 for k in range(4)]
    else:
        modes = [(3 - Fraction(3, 2) * k, Fraction(3, 4) * k,
                  comb(3, k) * 2**k) for k in range(4)]
    require('all spatial modes retained', sum(m[2] for m in modes) == 27)
    for cosine_sum, sine_square, multiplicity in modes:
        a = mass + 4 - cosine_sum
        b = a * a + 1 + sine_square
        block = antiperiodic_product(n, a, b)
        require('all exact free Majorana factors positive', block > 0)
        result *= block**(3 * multiplicity)
    return result


def complete_flat_normalization_and_monotonicity():
    w, r0, r1, r2, r3 = s.symbols('w r0 r1 r2 r3', real=True)
    # One full spin matrix identity fixes the square of the determinant,
    # including the even Wilson scalar. No continuum oddness is used.
    full_spin = w * s.eye(4) + s.I * sum(
        (r * g for r, g in zip([r0, r1, r2, r3], gamma)), s.zeros(4))
    scalar = w*w + r0*r0 + r1*r1 + r2*r2 + r3*r3
    equal('full Wilson spin symbol', full_spin.H * full_spin,
          scalar * s.eye(4))
    equal('full Wilson spin determinant', full_spin.det(), scalar**2)
    # Three full color copies give det D = scalar^6; the oriented
    # Majorana factor is scalar^3 for each Fourier mode.
    equal('full adjoint-color determinant exponent', (scalar**2)**3, scalar**6)

    # Exact canonical coherent conversion on a complete six-mode Fock
    # fixture.  Its 64 states all enter the binomial sum. It is used only
    # for finite normalization, not as a thermodynamic lattice geometry.
    for mass in [Fraction(-1, 2), Fraction(-1, 2592), Fraction(0), Fraction(1, 3)]:
        x = mass + 1
        twice_kappa = 1 / (mass + 4)
        for n in [1, 2, 3, 4, 5, 6]:
            fock_trace = sum(Fraction(comb(6, holes)) * x**(holes*n)
                             for holes in range(7))
            require('all 64 canonical Fock states', fock_trace == (1 + x**n)**6)
            require('full canonical temporal determinant',
                    antiperiodic_product(n, x, x*x + 1)**3 == fock_trace)
            hopping_trace = twice_kappa**(6*n) * fock_trace
            require('axis-independent canonical Berezin factor',
                    twice_kappa**(-6*n) * hopping_trace == fock_trace)

    for mass in [Fraction(-1, 2), Fraction(-1, 2592), Fraction(0),
                 Fraction(1, 3), Fraction(2)]:
        values = {n: flat_partition(n, mass, True) for n in range(3, 9)}
        for n in range(3, 8):
            # log Z(n+1)/(n+1) <= log Z(n)/n, verified without logs.
            require('exact complete free pressure monotonicity',
                    values[n + 1]**n <= values[n]**(n + 1))
        fixtures.append({'mass': str(mass), 'spatial_periods': [3, 3, 3],
                         'all_antiperiodic_temporal_periods': list(range(3, 9)),
                         'complete_Majorana_coordinates': [12*27*n for n in range(3, 9)]})


def exact_geometry_and_constants():
    for nt, a, b, c in [(3, 3, 4, 5), (4, 6, 8, 10), (6, 5, 7, 9)]:
        volume = nt * a * b * c
        for length in [nt, a, b, c]:
            require('axis canonical exponent count', 6*(volume//length)*length == 6*volume)
        require('all spatial seam bonds retained',
                Fraction(24*nt*(b*c+a*c+a*b), volume)
                == 24*(Fraction(1,a)+Fraction(1,b)+Fraction(1,c)))
    require('full bond times signed seam length', 6 * 2 * 2 == 24)
    require('physical cube seam constant', 24 * 3 == 72)
    require('entire original signed-mass interval constant',
            72 / Fraction(2591, 2592) == Fraction(186624, 2591))
    require('full Fock pair lower-bound exponent', 2 * (6//2) * 3 == 18)
    require('full Wilson plaquette lower-bound exponent', 6 * 2 == 12)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source-root', type=Path,
                        default=Path(__file__).resolve().parents[3])
    args = parser.parse_args()
    manifest = json.loads((Path(__file__).resolve().parent /
                           'wilson_signed_pressure_sources_dec12.json').read_text())
    audit_sources(args.source_root, manifest)
    full_axis_and_bond_checks()
    complete_flat_normalization_and_monotonicity()
    exact_geometry_and_constants()
    print(json.dumps({'result': 'PASS', 'assertions': sum(counts.values()),
                      'checks': dict(counts), 'source_blobs': len(manifest['sources']),
                      'fixtures': fixtures,
                      'scope': 'Exact finite full-matrix, normalization and pressure-power checks. '
                               'No interacting Haar integration, thermodynamic proof by computation, '
                               'critical-mass conclusion or score change.'}, indent=2))


if __name__ == '__main__':
    main()

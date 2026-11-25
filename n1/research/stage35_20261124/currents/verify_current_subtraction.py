"""Exact finite checks for the Wilson contact/subtraction packet.

This checks the matrix identities and exact scale arithmetic executed
below. It does not certify the analytic Fourier/locality estimates or
any continuum construction.
"""

from itertools import combinations
from pathlib import Path
import importlib.util
import json

import sympy as s


ROOT = Path(__file__).resolve().parents[3]
source = ROOT / "research/stage30_20261124/wilson/ward/verify_wilson_ward.py"
spec = importlib.util.spec_from_file_location("stage30_ward", source)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
gamma, charge = module.clifford_data()
volume = gamma[0] * gamma[1] * gamma[2] * gamma[3]
reality = volume * charge

assert reality.det() == 1
assert reality * reality.conjugate() == -s.eye(4)
assert reality.T * charge * reality == charge
assert all(reality * g.conjugate() * reality.inv() == g for g in gamma)

# Arbitrary one-color two-form; the identity is additive over every color.
planes = list(combinations(range(4), 2))
curvature = dict(zip(planes, s.symbols("f01 f02 f03 f12 f13 f23", real=True)))
clifford = sum((gamma[mu] * gamma[nu] * curvature[mu, nu]
                for mu, nu in planes), s.zeros(4))
energy = sum(value**2 for value in curvature.values())
oriented = (curvature[0, 1] * curvature[2, 3]
            - curvature[0, 2] * curvature[1, 3]
            + curvature[0, 3] * curvature[1, 2])
assert (clifford**2 + energy*s.eye(4)
        - 2*oriented*volume).applyfunc(s.expand) == s.zeros(4)
assert clifford.T * charge == -charge * clifford

# Every genuine spatial reflection has the preserved Majorana form and
# reverses the four-form contact, without selecting an external chirality.
for mu in (1, 2, 3):
    lift = s.I * volume * gamma[mu]
    assert lift.det() == 1
    assert lift.T * charge * lift == charge
    assert lift * volume * lift.inv() == -volume

# Exact compact-generator trace and clover normalization.
pauli = [s.Matrix([[0, 1], [1, 0]]),
         s.Matrix([[0, -s.I], [s.I, 0]]), s.diag(1, -1)]
u = s.symbols("u0:4", real=True)
link = u[0]*s.eye(2) - s.I*sum((u[k+1]*pauli[k] for k in range(3)), s.zeros(2))
generators = [-s.I*p/2 for p in pauli]
for k in range(3):
    assert s.expand(s.trace(generators[k]*link)) == -u[k+1]
    assert s.expand(-2*s.trace(generators[k]*(link-link.conjugate().T)/8)) == u[k+1]/2

# Actual full four-spinor Wilson matrix on a three-site thermal cycle.
# Three additional real adjoint rotations supply all four gamma channels.
period = 3
periodic = s.zeros(period)
for x in range(period):
    periodic[x, (x+1) % period] = 1
thermal = periodic.copy()
thermal[period-1, 0] = -1
rotation = [s.Matrix([[1, 0, 0], [0, s.Rational(3, 5), -s.Rational(4, 5)],
                      [0, s.Rational(4, 5), s.Rational(3, 5)]]),
            s.Matrix([[s.Rational(5, 13), 0, s.Rational(12, 13)], [0, 1, 0],
                      [-s.Rational(12, 13), 0, s.Rational(5, 13)]]),
            s.Matrix([[s.Rational(8, 17), -s.Rational(15, 17), 0],
                      [s.Rational(15, 17), s.Rational(8, 17), 0], [0, 0, 1]])]
shifts = [s.kronecker_product(thermal, s.eye(3))]
shifts += [s.kronecker_product(s.eye(period), r) for r in rotation]
assert all(t.T*t == s.eye(9) for t in shifts)
mass = s.Rational(1, 4096)
dirac = (mass+4)*s.eye(36)
for mu, shift in enumerate(shifts):
    dirac -= (s.kronecker_product(shift, s.eye(4)-gamma[mu])
              + s.kronecker_product(shift.T, s.eye(4)+gamma[mu]))/2
full_charge = s.kronecker_product(s.eye(9), charge)
full_volume = s.kronecker_product(s.eye(9), volume)
full_reality = s.kronecker_product(s.eye(9), reality)
skew = full_charge*dirac
assert skew.T == -skew
assert skew.conjugate() == full_reality.T*skew*full_reality
assert dirac.conjugate().T == full_volume*dirac*full_volume
positive_part = mass*s.eye(36)
for shift in shifts:
    delta = shift-s.eye(9)
    positive_part += s.kronecker_product(delta.T*delta, s.eye(4))/2
assert (dirac + dirac.conjugate().T)/2 == positive_part
hermitian = full_volume*dirac
symplectic = full_charge*full_volume
assert hermitian.T*symplectic == symplectic*hermitian
for degree in range(6):
    covariance = hermitian**degree * symplectic.inv()
    assert covariance.T == -covariance

# The thermal half-integer plane wave changes only the auxiliary
# multiplier family, not the physical measure.
phase = (1+s.I*s.sqrt(3))/2
wave = s.diag(1, phase, s.expand(phase**2))
assert (wave.inv()*thermal*wave-phase*periodic).applyfunc(s.simplify) == s.zeros(3)

# The lattice quadrature selects precisely the multiples of N.
for n in (3, 6, 9):
    for k in range(-2*n, 2*n+1):
        # Geometric-series algebra is checked as a polynomial at roots
        # of unity rather than by floating-point trigonometry.
        z = s.Symbol("z")
        poly = sum(z**((k*j) % n) for j in range(n))
        remainder = s.rem(poly, s.cyclotomic_poly(n, z), z)
        expected = n if k % n == 0 else 0
        assert s.expand(remainder-expected) == 0

# Exact exponents: V=N^4, a=ell/N, b=N^(-1/8), degree five.
remainder_exponent = 4-6+s.Rational(7, 8)
top_exponent = 4-5+s.Rational(6, 8)
assert remainder_exponent == -s.Rational(9, 8)
assert top_exponent == -s.Rational(1, 4)
assert 4-6 == -2

# Ordinary local coefficient densities: exact cell moments and an
# elementary absolute-integral bound from the four monomials.
z = s.Symbol("z", real=True)
cell = (s.Rational(1225, 256)-s.Rational(11025, 64)*z**2
        +s.Rational(24255, 16)*z**4-s.Rational(15015, 4)*z**6)
cell_moments = [s.integrate(cell*z**j, (z, -s.Rational(1, 2), s.Rational(1, 2)))
                for j in range(7)]
assert cell_moments == [1, 0, 0, 0, 0, 0, 0]
cell_absolute_bound = (s.Rational(1225, 256)+s.Rational(11025, 64*12)
                       +s.Rational(24255, 16*80)+s.Rational(15015, 4*448))
assert cell_absolute_bound == s.Rational(1487, 32)
assert s.Rational(2**7, s.factorial(7)) == s.Rational(8, 315)
assert 4-7+s.Rational(1, 8) == -s.Rational(23, 8)

result = {
    "scope": "finite matrix and exact arithmetic checks only",
    "reality_gamma_channels": 4,
    "Majorana_reality_determinant": "1",
    "Clifford_contact_matrix_dimension": 4,
    "complete_two_form_variables_per_color": 6,
    "spatial_reflections": 3,
    "Wilson_matrix_dimension": 36,
    "Wilson_mass": str(mass),
    "spectral_polynomial_skew_checks": 6,
    "thermal_plane_wave_period": 3,
    "quadrature_periods": [3, 6, 9],
    "force_high_remainder_N_exponent": str(remainder_exponent),
    "highest_subtraction_coefficient_N_exponent": str(top_exponent),
    "contact_quadrature_N_exponent": "-2",
    "ordinary_cell_moments": [str(x) for x in cell_moments],
    "ordinary_cell_absolute_integral_bound": str(cell_absolute_bound),
    "ordinary_coefficient_remainder_N_exponent": "-23/8",
    "analytic_claims_certified_by_script": False,
}
path = Path(__file__).with_name("current_subtraction_verification.json")
path.write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, sort_keys=True))

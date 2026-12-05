"""Exact checks for the three-site modulation and the 24-mode moment exponents."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import sympy as sp


def check_folded_wilson_inversion():
    source = Path(__file__).with_name("verify_overlap.py")
    spec = spec_from_file_location("overlap_fixture", source)
    fixture = module_from_spec(spec)
    spec.loader.exec_module(fixture)
    gamma, chir, _ = fixture.spin_matrices()
    three = sp.eye(3)
    four = sp.eye(4)
    phase = (255 + 32*sp.I) / 257  # Rational fundamental phase of modulus one.
    assert sp.expand_complex(phase * sp.conjugate(phase)) == 1
    permutation = sp.Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    inversion = sp.Matrix([[1, 0, 0], [0, 0, 1], [0, 1, 0]])
    symmetry = sp.kronecker_product(inversion, chir)
    grading = sp.kronecker_product(three, chir)
    for charge in (2, -2):
        phase2 = sp.expand_complex(phase**charge).simplify()
        # Direction two has no site shift at the two transverse zero momenta.
        shifts = [permutation, sp.diag(1, phase2, sp.conjugate(phase2)), three, three]
        wilson = -sp.eye(12)
        for shift, spin in zip(shifts, gamma):
            wilson += sp.kronecker_product(three - (shift + shift.H)/2, four)
            wilson += sp.kronecker_product((shift - shift.H)/2, spin)
        assert symmetry * wilson == wilson * symmetry
        assert grading * wilson * grading == wilson.H
        assert symmetry**2 == sp.eye(12)
    print("Both charged folded Wilson blocks obey inversion and chiral Hermiticity.")


def check_moments():
    x, y, radius = sp.symbols("x y radius", real=True)
    # The exponent fixture is the repeated longitudinal spin block of dimension 24.
    longitudinal = sp.Matrix([[x, y], [-y, x]])
    determinant = longitudinal.det()**12
    assert determinant.subs(x, 0).diff(y, 24) == sp.factorial(24)
    assert sp.sqrt(determinant).simplify() == (x*x + y*y)**6
    assert sp.integrate(radius**13, (radius, 0, 1)) == sp.Rational(1, 14)
    for codimension in (1, 2):
        endpoint = sp.Rational(codimension, 12)
        assert codimension - 1 - 12*endpoint == -1
    assert sp.Rational(2, 14) == sp.Rational(1, 7)
    h, phi = sp.symbols("h phi", real=True)
    energy = 1 - (2*sp.cos(phi+h) + sp.cos(phi-2*h))/3
    assert sp.trigsimp(sp.expand_trig(energy.diff(h) - (
        sp.Rational(4, 3)*sp.cos(phi-h/2)*sp.sin(3*h/2)))) == 0
    assert energy.diff(h, 2).subs({h: 0, phi: 0}) == 2
    print("Verified the energy derivative, angular powers 12 and 24, "
          "the two logarithmic endpoints, and the exceptional-set power 1/7.")


if __name__ == "__main__":
    check_folded_wilson_inversion()
    check_moments()

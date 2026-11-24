"""Exact edge products, admissibility and one SU(2) conditional Haar integral."""

from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

from sympy import Rational, kronecker_product, zeros


def check_admissibility():
    periods = (6, 6, 3, 3)
    ramp = (0, 1, 2, 3, 2, 1)

    def rectangle(start, mu, nu, size):
        # Commuting diagonal links: store their exponents in units of theta.
        site, exponent = list(start), 0
        for axis, sign in ((mu, 1), (nu, 1), (mu, -1), (nu, -1)):
            for _ in range(size):
                if sign == -1:
                    site[axis] = (site[axis] - 1) % periods[axis]
                if axis == 1:
                    exponent += sign * ramp[site[0]]
                if sign == 1:
                    site[axis] = (site[axis] + 1) % periods[axis]
        assert tuple(site) == start
        return exponent

    axes = tuple(combinations(range(4), 2))
    fine = {rectangle(site, mu, nu, 1)
            for site in product(*(range(n) for n in periods)) for mu, nu in axes}
    coarse = {rectangle(site, mu, nu, 3)
              for site in product(*(range(0, n, 3) for n in periods)) for mu, nu in axes}
    assert fine == {-1, 0, 1} and coarse == {-9, 0, 9}
    # Rational points of the unit circle check strict thresholds without trig floats.
    for denominator in (10, 10**3, 10**12):
        u = Fraction(1, denominator)
        cosine = (1 - u*u) / (1 + u*u)
        cosines = [1, cosine]
        for _ in range(2, 10):
            cosines.append(2 * cosine * cosines[-1] - cosines[-2])
        norm_squared = [2 * (1 - value) for value in cosines]
        assert 0 < norm_squared[1] < norm_squared[3] < norm_squared[9]


def check_haar_fiber():
    # The eight signed coordinate quaternions integrate each quadratic on the
    # Haar unit 3-sphere exactly: both have zero mean and second moment I/4.
    group = run_path(str(Path(__file__).with_name("center_plaquettes.py")))
    multiply, inverse = group["multiply"], group["inverse"]
    points = tuple(sign * unit for unit in range(1, 5) for sign in (1, -1))

    def trace(quaternion):
        return 2 * quaternion if abs(quaternion) == 1 else 0

    for coarse in points:
        # The integrand is (1+x tr A)(1+x tr B)(1+x tr((AB)^-1 U)).
        # It has degree at most two in each of the two integrated quaternions.
        coefficients = [0] * 4
        for first, second in product(points, repeat=2):
            third = multiply(inverse(multiply(first, second)), coarse)
            assert multiply(multiply(first, second), third) == coarse
            a, b, c = map(trace, (first, second, third))
            for degree, term in enumerate((1, a + b + c, a*b + a*c + b*c, a*b*c)):
                coefficients[degree] += term
        assert [Fraction(x, 64) for x in coefficients] == [1, 0, 0, Fraction(trace(coarse), 4)]
    # The result has affine degree in U, so these evaluations determine it on S^3.


def check_vacuum_fiber():
    spin = run_path(str(Path(__file__).with_name("joint_bv.py")))
    gamma, _, adjoint, _ = spin["current_matrices"]()
    sites = tuple(product(range(3), repeat=4))
    compression = zeros(12)
    for axis, generator in enumerate(adjoint):
        off_edges = {site for site in sites
                     if any(site[mu] != 0 for mu in range(4) if mu != axis)}
        assert len(off_edges) == 78
        for step in range(3):
            site_on_edge = tuple(step if mu == axis else 0 for mu in range(4))
            assert site_on_edge not in off_edges
        compression += Rational(len(off_edges), len(sites)) * kronecker_product(generator, gamma[axis])
    assert compression.det() == 16 * Rational(26, 27)**12


if __name__ == "__main__":
    check_admissibility()
    check_haar_fiber()
    check_vacuum_fiber()
    print("Fine plaquette exponents {0,+1,-1}; coarse exponents {0,+9,-9}.")
    print("Conditional SU(2) Haar density for three links: 1+x^3 tr(U)/4.")
    print("All coarse links fixed to identity: 78/81 active links per varied direction, determinant 16(26/27)^12.")

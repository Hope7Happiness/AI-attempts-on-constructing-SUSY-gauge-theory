"""Exact mixed-ghost dyads, translation signs and endpoint-averaged clover tangents."""

from itertools import combinations, product
from pathlib import Path
from runpy import run_path

import sympy as sp


def face_tangent(rho, sigma, phase, link_direction):
    """Differentiate all four oriented clover leaves at flat links."""
    a, b = rho + 1, sigma + 1
    paths = ((a, b, -a, -b), (b, -a, -b, a),
             (-a, -b, a, b), (-b, a, b, -a))
    total = 0
    for path in paths:
        start = sp.Integer(1)
        for step in path:
            axis = abs(step) - 1
            end = sp.cancel(start * phase[axis] ** (1 if step > 0 else -1))
            if axis == link_direction:
                # Reverse traversal reverses its variation, keeping both endpoints.
                total += (1 if step > 0 else -1) * (start + end) / 2
            start = end
        assert start == 1
    # The source clover has factor 1/8 and differentiating P-P^{-1} gives two.
    return sp.simplify(total / 4)


def main():
    donor = run_path(str(Path(__file__).with_name("check_ward_mass_response.py")))
    gamma, _, charge = donor["donor_spin"]()
    eye = sp.eye(4)
    parameters = [sp.Rational(j, j + 3) for j in range(1, 5)]
    phase = [sp.simplify((1 + sp.I*t) / (1 - sp.I*t)) for t in parameters]
    for rho, sigma in combinations(range(4), 2):
        for direction in range(4):
            def forward(mu, nu):
                return ((phase[mu] - 1/phase[mu]) / 2
                        * (2 + phase[nu] + 1/phase[nu]) / 4)

            expected = (int(direction == sigma) * forward(rho, sigma)
                        - int(direction == rho) * forward(sigma, rho))
            assert sp.simplify(face_tangent(rho, sigma, phase, direction) - expected) == 0

    for i, j in product((0, 1), (2, 3)):
        xi, eta = eye[:, i], eye[:, j]
        v = [(xi.T * charge * g * eta)[0] for g in gamma]
        contracted = sum((x*g for x, g in zip(v, gamma)), sp.zeros(4))
        assert contracted == 2*(eta*xi.T*charge + xi*eta.T*charge)
        for rho in range(4):
            direct = sp.zeros(4)
            for sigma in range(4):
                if sigma == rho:
                    continue
                bivector = gamma[rho]*gamma[sigma]
                direct += 2*bivector*(eta*xi.T*charge + xi*eta.T*charge)*gamma[sigma]
            assert direct == contracted*gamma[rho] - 4*v[rho]*eye
        if i == 0 and j == 3:
            assert contracted*gamma[3] - 4*v[3]*eye == sp.diag(2, 4, 4, 2)
        if i == 0 and j == 2:
            equation_only = 2*(eye[:, 0]*eye[:, 1].T - eye[:, 2]*eye[:, 3].T)
            assert v[3] == 0 and contracted*gamma[3] == equation_only
    print("Passed 24 four-leaf tangent tests, all opposite Weyl dyads, "
          "16 spin derivatives and the two thermal momentum projections.")


if __name__ == "__main__":
    main()

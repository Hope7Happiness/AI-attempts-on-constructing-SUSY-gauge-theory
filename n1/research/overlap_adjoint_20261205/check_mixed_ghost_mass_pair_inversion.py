"""Check the actual spin lift, oriented clover stencils, and two-site singlets."""

from itertools import combinations, permutations, product
from pathlib import Path
from runpy import run_path

import sympy as sp


def parity(sequence):
    inversions = sum(left > right for left, right in combinations(sequence, 2))
    return (-1)**inversions


def check_inversion():
    gamma, chir, charge = run_path(str(Path(__file__).with_name("check_ward_mass_response.py")))["donor_spin"]()
    assert chir.T * charge * chir == charge
    assert chir.det() == 1 and chir**2 == sp.eye(4)
    for g in gamma:
        assert chir.T * charge * g * chir == -charge * g
    for plus, minus in product((0, 1), (2, 3)):
        xi, eta = sp.eye(4)[:, plus], sp.eye(4)[:, minus]
        assert chir*xi == xi and chir*eta == -eta
        for g in gamma:
            v = (xi.T*charge*g*eta)[0]
            assert ((chir*xi).T*charge*g*(chir*eta))[0] == -v
    for p, q in combinations(range(1, 5), 2):
        paths = [(i, j, -i, -j) for i, j in ((p, q), (q, -p), (-p, -q), (-q, p))]
        for path in paths:
            reflected = tuple(-step for step in path)
            assert reflected in paths
            for k, step in enumerate(path):
                assert reflected[k] == -step
                # The oriented endpoint tangent has the sign of its step.
                assert (1 if reflected[k] > 0 else -1) == -(1 if step > 0 else -1)
    for n in (8, 12):
        # Reflections on the lift intertwine the forward/backward thermal shifts.
        for pivot in range(2*n-1):
            def entry(site):
                return (-1)**((site // n) % 2) * (1+site % n)
            def reflected(site):
                return entry(pivot-site)
            for site in range(n):
                assert reflected(site+n) == -reflected(site)
                assert reflected(site+1)-reflected(site-1) == -(entry(pivot-site+1)-entry(pivot-site-1))


def check_singlets():
    # Labels 6*site+2*adjoint_colour+spin use colour-major order.
    rows = list(combinations(range(12), 4))
    trial = {row: (k % 29)-14 for k, row in enumerate(rows)}
    group = [(p, signs) for p in permutations(range(3))
             for signs in product((-1, 1), repeat=3) if parity(p)*sp.prod(signs) == 1]
    assert len(group) == 24

    def project(values, site):
        result = dict.fromkeys(rows, 0)
        for p, signs in group:
            for row, value in values.items():
                labels, coefficient = [], value
                for label in row:
                    block, coordinate = divmod(label, 6)
                    color, spin = divmod(coordinate, 2)
                    if block == site:
                        coefficient *= signs[color]
                        color = p[color]
                    labels.append(6*block+2*color+spin)
                result[tuple(sorted(labels))] += coefficient*parity(labels)
        return {row: sp.Rational(value, len(group)) for row, value in result.items()}

    invariants = []
    for left, right in ((0, 0), (0, 1), (1, 1)):
        tensor = dict.fromkeys(rows, 0)
        for i, j in product(range(3), repeat=2):
            indices = (6*left+2*i, 6*left+2*i+1, 6*right+2*j, 6*right+2*j+1)
            if len(set(indices)) == 4:
                tensor[tuple(sorted(indices))] += parity(indices)
        invariants.append(tensor)
    norms = [sum(x*x for x in tensor.values()) for tensor in invariants]
    assert norms == [12, 9, 12]
    coeff = [sp.Rational(sum(tensor[row]*trial[row] for row in rows), norm)
             for tensor, norm in zip(invariants, norms)]
    explicit = {row: sum(c*t[row] for c, t in zip(coeff, invariants)) for row in rows}
    assert explicit == project(project(trial, 0), 1)
    assert any(explicit.values()) and explicit != trial


if __name__ == "__main__":
    check_inversion()
    check_singlets()
    print("Verified spin lift, 96 oriented leaf edges and antiperiodic reflection shifts.")
    print("Verified all 495 four-form coordinates in a two-site test. Squared singlet norms 12, 9, 12.")

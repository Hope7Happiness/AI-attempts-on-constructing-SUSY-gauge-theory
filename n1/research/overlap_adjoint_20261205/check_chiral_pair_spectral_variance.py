"""Exact spectral variance and two-line pair estimates on the existing chiral fixture."""

from itertools import product
from pathlib import Path
from runpy import run_path

import sympy as sp


fixture = run_path(str(Path(__file__).with_name("check_chiral_bilinear_separation.py")))


def norm_squared(matrix):
    return sp.expand(sp.trace(matrix.H * matrix))


def check():
    frame = fixture["paired_frame"]()
    kernel = frame[:, :4]
    identity = sp.eye(12)
    zero = kernel * kernel.H
    operator = fixture["fine_operator"](frame, (0, 1))
    law, _ = fixture["pair_law"](frame)
    site_of_row = [site for site in fixture["LINE_SITE"] for _ in range(2)] + [0, 0, 1, 1]
    quartets = operator.H * operator
    soft_squared = sp.Rational(16, 25)
    soft = (quartets - quartets**2) / (soft_squared * (1 - soft_squared))
    hard = identity - zero - soft
    assert soft**2 == soft and hard**2 == hard
    assert quartets == soft_squared * soft + hard

    sites = range(3)
    values = [1, sp.I, -1]
    mean = sum(law[i, j] * (values[i] + values[j]) for i, j in product(sites, repeat=2))
    variance = sum(law[i, j] * abs(values[i] + values[j] - mean)**2
                   for i, j in product(sites, repeat=2))
    multiplier = sp.diag(*[values[site] for site in site_of_row])
    leakage = (identity - zero) * multiplier * kernel
    current = (operator * multiplier - multiplier * operator) * kernel
    low_term = norm_squared(soft * current) / (2 * soft_squared)
    high_term = norm_squared(hard * current) / 2
    assert sp.simplify(variance - norm_squared(leakage) / 2) == 0
    assert sp.simplify(variance - low_term - high_term) == 0
    assert low_term > 0 and high_term > 0

    # Position projectors in a fixed Kramers frame. The exchange term takes both signs.
    measures = []
    matrices = []
    for i in sites:
        projector = sp.diag(*[int(site == i) for site in site_of_row])
        compressed = kernel.H * projector * kernel
        matrices.append(compressed)
        measures.append((compressed[0, 0], compressed[2, 2]))
    assert all(sum(line) == 1 for line in zip(*measures))
    signs = set()
    for i, j in product(sites, repeat=2):
        product_sum = measures[i][0]*measures[j][1] + measures[i][1]*measures[j][0]
        assert 0 <= law[i, j] <= product_sum
        signs.add(sp.sign(2*law[i, j] - product_sum))
    assert {-1, 1} <= signs

    first, second = matrices[:2]
    commutator = first*second - second*first
    assert commutator != sp.zeros(4)
    projectors = [sp.diag(*[int(site == i) for site in site_of_row]) for i in (0, 1)]
    first_leak, second_leak = [(identity - zero)*p*kernel for p in projectors]
    assert commutator == second_leak.H*first_leak - first_leak.H*second_leak
    print(f"PASS: positive spectral terms {low_term} and {high_term} sum to the exact conditional variance.")
    print("PASS: exact noncommuting compressions, both exchange signs and ordered-pair domination.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check()

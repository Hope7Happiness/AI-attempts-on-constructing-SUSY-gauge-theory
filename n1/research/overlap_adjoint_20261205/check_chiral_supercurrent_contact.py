"""Exact donor-spin and four-leaf Fourier checks of the bare two-current contact."""

from fractions import Fraction
from itertools import combinations, permutations, product
from pathlib import Path
from runpy import run_path

import sympy as sp


PLANES = list(combinations(range(4), 2))


def check_spin():
    donor = run_path(str(Path(__file__).with_name("check_ward_mass_response.py")))
    gamma, chir, charge = donor["donor_spin"]()
    identity = sp.eye(4)
    ci = charge.inv()
    bivectors = [gamma[i] * gamma[j] for i, j in PLANES]
    assert all(g.T * charge == -charge * g for g in gamma)
    assert all(b.T * charge == -charge * b for b in bivectors)

    # D=1. Read the four-variable positive Gaussian directly as an exterior polynomial.
    pf = charge[0, 1]*charge[2, 3] - charge[0, 2]*charge[1, 3] + charge[0, 3]*charge[1, 2]
    physical = sp.zeros(4)
    for i, j in permutations(range(4), 2):
        k, l = sorted(set(range(4)) - {i, j})
        indices = [i, j, k, l]
        inversions = sum(v > w for a, v in enumerate(indices) for w in indices[a + 1:])
        physical[i, j] = (-1)**inversions * charge[k, l] / pf
    assert physical == -ci
    # In two left tags, theta_i lambda_i theta_j lambda_j has one odd interchange.
    tags = -physical
    assert tags == ci
    tensor = {}
    for mu, nu in product(range(4), repeat=2):
        pair = sum((b * gamma[mu] * tags * (b * gamma[nu]).T for b in bivectors),
                   sp.zeros(4))
        assert pair == (2 * gamma[mu] * gamma[nu] - 8 * (mu == nu) * identity) * ci
        for sign in (-1, 1):
            projection = (identity + sign * chir) / 2
            complement = identity - projection
            assert all(projection*b*gamma[mu] == b*gamma[mu]*complement for b in bivectors)
            assert projection * pair * complement.T == sp.zeros(4)
            direct = sum((b*gamma[mu]*complement*physical*complement.T*(b*gamma[nu]).T
                          for b in bivectors), sp.zeros(4))
            assert direct == -projection * pair * projection.T
        tensor[mu, nu] = pair
    for mu in range(4):
        assert sum((gamma[nu] * tensor[nu, mu] for nu in range(4)), sp.zeros(4)) == sp.zeros(4)
        assert sum((tensor[mu, nu] * gamma[nu].T for nu in range(4)), sp.zeros(4)) == sp.zeros(4)


def clover_current(plane):
    p, q = (i + 1 for i in plane)
    leaves = [(p, q, -p, -q), (q, -p, -q, p), (-p, -q, p, q), (-q, p, q, -p)]
    edges = []
    for path in leaves:
        site = [0] * 4
        for step in path:
            axis = abs(step) - 1
            if step < 0:
                site[axis] -= 1
            edges.append((axis, tuple(site), 1 if step > 0 else -1))
            if step > 0:
                site[axis] += 1
        assert site == [0] * 4
    return edges


def check_fourier():
    # Period four makes every edge Fourier phase a Gaussian integer.
    roots = [(1, 0), (0, -1), (-1, 0), (0, 1)]
    d_squared = [0, 2, 4, 2]   # |exp(ik)-1|^2
    cos_squared = [4, 2, 0, 2]  # 4 cos^2(k/2)
    currents = [clover_current(plane) for plane in PLANES]
    gram = [[Fraction(0) for _ in PLANES] for _ in PLANES]
    imaginary = [[Fraction(0) for _ in PLANES] for _ in PLANES]
    for k in product(range(4), repeat=4):
        denominator = sum(d_squared[n] for n in k)
        if not denominator:
            continue
        amplitudes = []
        for (p, q), edges in zip(PLANES, currents):
            real, imag = [0] * 4, [0] * 4
            for axis, site, sign in edges:
                phase = sum(i*j for i, j in zip(k, site)) % 4
                real[axis] += sign * roots[phase][0]
                imag[axis] += sign * roots[phase][1]
            norm = sum(a*a + b*b for a, b in zip(real, imag))
            assert norm == cos_squared[k[p]] * cos_squared[k[q]] * (d_squared[k[p]] + d_squared[k[q]])
            amplitudes.append((real, imag))
        for i, (a, b) in enumerate(amplitudes):
            for j, (c, d) in enumerate(amplitudes):
                inner = list(zip(a, b, c, d))
                gram[i][j] += Fraction(sum(x*u + y*v for x, y, u, v in inner), 16*256*denominator)
                imaginary[i][j] += Fraction(sum(x*v - y*u for x, y, u, v in inner), 16*256*denominator)
    diagonal = gram[0][0]
    assert diagonal > 0
    for i, j in product(range(6), repeat=2):
        assert gram[i][j] == (diagonal if i == j else 0) and imaginary[i][j] == 0
    return diagonal


if __name__ == "__main__":
    check_spin()
    print("Verified raw-word and left-tag signs, both chiral projections, and 16 spin blocks.")
    print(f"Exact period-four clover variance in one Wilson-law colour coordinate: {check_fourier()}.")

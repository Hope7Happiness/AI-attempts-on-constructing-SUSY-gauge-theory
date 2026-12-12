"""Exact inversion and blocked mixed-SUSY row on the frozen period-three cell."""

from collections import Counter
from functools import cache
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

import sympy as sp


SITES = tuple(product(range(3), repeat=4))
ORIGIN = (0, 0, 0, 0)
PLANES = tuple(combinations(range(1, 5), 2))
# U = diag(q^e, q^-e); both diagonal matrix units are tested as well as both roots.
WEIGHTS = tuple(product((1, -1), repeat=2))
M = 8192
Q = sp.QQ_I.convert((M*M-1 + 2*M*sp.I) / sp.Integer(M*M+1))


@cache
def power(exponent):
    return Q**exponent


@cache
def invert(site):
    return tuple(-x % 3 for x in site)


@cache
def edge(site, direction):
    axis = abs(direction)-1
    step = 1 if direction > 0 else -1
    end = list(site)
    end[axis] = (end[axis]+step) % 3
    end = tuple(end)
    base = site if step == 1 else end
    exponent = step*axis*(1, 0, -1)[sum(base) % 3]
    return end, exponent


def leaves(plane):
    p, q = plane
    return ((p, q, -p, -q), (q, -p, -q, p),
            (-p, -q, p, q), (-q, p, q, -p))


@cache
def leaf_edges(site, path):
    edges = []
    for direction in path:
        end, exponent = edge(site, direction)
        edges.append((site, end, exponent, direction))
        site = end
    assert site == edges[0][0]
    return edges


def reduced(counter):
    return {key: value for key, value in counter.items() if value}


def clover(site, plane, direction, left, right):
    """16 times the varied clover. Keys are input site and Laurent exponent of q."""
    row = Counter()
    for path in leaves(plane):
        edges = leaf_edges(site, path)
        total = sum(e for _, _, e, _ in edges)
        prefix = 0
        for start, end, e, step in edges:
            if abs(step) == direction:
                # Differentiate P - P^-1: dP + P^-1 dP P^-1.
                suffix = total-prefix-e
                for inverse_factor in (0, -(left+right)*total):
                    transport = left*prefix + right*suffix + inverse_factor
                    sign = 1 if step > 0 else -1
                    row[start, transport+right*e] += sign
                    row[end, transport+left*e] += sign
            prefix += e
    return reduced(row)


def central(site, direction, left, right):
    """Twice the central covariant difference, before the factor 4 v_mu."""
    row = Counter()
    for sign in (-1, 1):
        end, e = edge(site, sign*direction)
        row[end, (left-right)*e] += sign
    return reduced(row)


@cache
def block_exponent(residue):
    site, exponent = ORIGIN, 0
    for direction, length in enumerate(residue, 1):
        for _ in range(length):
            site, e = edge(site, direction)
            exponent += e
    assert site == residue
    return exponent


def check_geometry():
    assert Q*power(-1) == sp.QQ_I.one and Q != sp.QQ_I.one
    holonomies = set()
    for site in SITES:
        for direction in range(1, 5):
            end, e = edge(site, direction)
            assert edge(invert(site), -direction) == (invert(end), e)
            x, h = site, 0
            for _ in range(3):
                x, segment = edge(x, direction)
                h += segment
            assert (x, h) == (site, 0)
        for plane in PLANES:
            holonomies.add(sum(e for _, _, e, _ in leaf_edges(site, leaves(plane)[0])))
        assert block_exponent(site) == block_exponent(invert(site))
    assert max(map(abs, holonomies)) == 6
    for h in holonomies:
        deficit = sp.QQ_I.to_sympy(2-power(h)-power(-h))
        assert 0 <= deficit < sp.Rational(1, 240**2)
    assert any(power(2*block_exponent(site)) != sp.QQ_I.one for site in SITES)


def check_rows(rows, left, right):
    """Test simultaneous inversion and each physical-average column on the even subspace."""
    averaged = Counter()
    for site, row in rows.items():
        assert rows[invert(site)] == {(invert(x), e): -value for (x, e), value in row.items()}
        transport = (left-right)*block_exponent(site)
        for (x, e), value in row.items():
            averaged[min(x, invert(x)), e+transport] += value
    assert not reduced(averaged)


def check_all_columns():
    for left, right in WEIGHTS:
        for plane in PLANES:
            for direction in plane:
                check_rows({x: clover(x, plane, direction, left, right) for x in SITES}, left, right)
        for direction in range(1, 5):
            check_rows({x: central(x, direction, left, right) for x in SITES}, left, right)


def constant_value(row):
    return sum((value*power(e) for (_, e), value in row.items()), sp.QQ_I.zero)


def matrix_clover_check():
    """Independent ordinary 2-by-2 product-rule check with traceless anti-Hermitian tangents."""
    to_expr = sp.QQ_I.to_sympy
    site, plane, direction = (1, 0, 0, 0), (2, 4), 4
    field = sp.Matrix([[sp.I, 2+sp.I], [-2+sp.I, -sp.I]])
    variation_sum = sp.zeros(2)
    for path in leaves(plane):
        hol, variation = sp.eye(2), sp.zeros(2)
        for _, _, e, step in leaf_edges(site, path):
            link = sp.diag(to_expr(power(e)), to_expr(power(-e)))
            tangent = sp.zeros(2)
            if abs(step) == direction:
                tangent = (1 if step > 0 else -1)*(field*link + link*field)/2
            variation = (variation*link + hol*tangent).applyfunc(sp.expand)
            hol = hol*link
        variation_sum += variation + hol.H*variation*hol.H
    actual = (2*variation_sum).applyfunc(sp.expand)
    expected = sp.Matrix(2, 2, lambda i, j: field[i, j]*to_expr(constant_value(
        clover(site, plane, direction, (1, -1)[i], (1, -1)[j]))))
    assert actual == expected.applyfunc(sp.expand) and actual[0, 1] != 0


def fine_witness():
    gamma, _, charge = run_path(str(Path(__file__).with_name("check_ward_mass_response.py")))["donor_spin"]()
    xi, eta = sp.eye(4)[:, 0], sp.eye(4)[:, 3]
    v = [(xi.T*charge*g*eta)[0] for g in gamma]
    slash = sum((x*g for x, g in zip(v, gamma)), sp.zeros(4))
    assert slash == 2*(eta*xi.T*charge+xi*eta.T*charge)
    # Fine row on a constant upper-root column. The traceless anti-Hermitian field
    # E_12-E_21 has the identical upper-root response, since transport is Cartan.
    site = (1, 0, 0, 0)
    response = sp.zeros(4)
    for plane in PLANES:
        rho, sigma = plane
        for direction in plane:
            value = constant_value(clover(site, plane, direction, 1, -1))
            response += sp.QQ_I.to_sympy(value)*gamma[rho-1]*gamma[sigma-1]*slash*gamma[direction-1]
    for direction in range(1, 5):
        value = constant_value(central(site, direction, 1, -1))
        response += 32*v[direction-1]*sp.QQ_I.to_sympy(value)*sp.eye(4)
    response = (response/16).applyfunc(sp.expand)
    assert response != sp.zeros(4)
    for i, j in product(range(4), repeat=2):
        if response[i, j]:
            # Describe the exact nonzero value compactly in F_101, with i mapped to 10.
            real, imag = response[i, j].as_real_imag()
            residue = int(real.p)*pow(int(real.q), -1, 101) + 10*int(imag.p)*pow(int(imag.q), -1, 101)
            if residue % 101:
                return i+1, j+1, residue % 101
    raise AssertionError("No nonzero finite-field witness")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_geometry()
    check_all_columns()
    matrix_clover_check()
    i, j, value = fine_witness()
    print("PASS: 81 inversions and physical root transports; all four color matrix units,")
    print("all oriented clover tangents and central differences have zero block average on even inputs.")
    print(f"At (1,0,0,0), constant upper root, ghosts e1,e4: A'[{i},{j}] = {value} mod 101 (i -> 10).")

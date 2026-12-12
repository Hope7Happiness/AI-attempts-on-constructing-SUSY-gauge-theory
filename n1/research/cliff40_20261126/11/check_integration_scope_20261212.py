#!/usr/bin/env python3
"""Exact scope controls for the 2026-12-12 review of PR #280.

All spin-color examples use all twelve coordinates. These are finite algebraic
negative controls of claimed implications, not suppliers for the physical
conditional SU(2) law, its supported forest expansion, or an RG trajectory.
The original seven-suite verifier and Lean module remain unchanged.
"""

from fractions import Fraction
from functools import lru_cache
from itertools import product
from pathlib import Path
import ast
import hashlib
import json


assertions = 0


def verify(condition, label):
    global assertions
    assertions += 1
    if not condition:
        raise AssertionError(label)


def add(left, right):
    result = dict(left)
    for mask, value in right.items():
        result[mask] = result.get(mask, Fraction(0)) + value
        if result[mask] == 0:
            del result[mask]
    return result


def scale(value, item):
    return {mask: value * coeff for mask, coeff in item.items()
            if value * coeff}


def multiply(left, right):
    result = {}
    for left_mask, left_value in left.items():
        for right_mask, right_value in right.items():
            if left_mask & right_mask:
                continue
            parity = sum((right_mask & ((1 << index) - 1)).bit_count()
                         for index in range(12) if (left_mask >> index) & 1)
            value = left_value * right_value * (-1 if parity & 1 else 1)
            mask = left_mask | right_mask
            result[mask] = result.get(mask, Fraction(0)) + value
            if result[mask] == 0:
                del result[mask]
    return result


def exponential(item):
    verify(item.get(0, 0) == 0, 'nilpotent exponential body')
    result = {0: Fraction(1)}
    power = {0: Fraction(1)}
    factorial = 1
    for degree in range(1, 13):
        power = multiply(power, item)
        factorial *= degree
        result = add(result, scale(Fraction(1, factorial), power))
    return result


def logarithm(item):
    verify(item.get(0, 0) == 1, 'unit logarithm body')
    nilpotent = add(item, {0: Fraction(-1)})
    power = {0: Fraction(1)}
    result = {}
    for degree in range(1, 13):
        power = multiply(power, nilpotent)
        result = add(result, scale(Fraction((-1) ** (degree + 1), degree), power))
    return result


def matrix_product(left, right):
    return [[sum((left[row][middle] * right[middle][column]
                  for middle in range(len(right))), Fraction(0))
             for column in range(len(right[0]))]
            for row in range(len(left))]


def rational_complex_multiply(left, right):
    return (left[0] * right[0] - left[1] * right[1],
            left[0] * right[1] + left[1] * right[0])


def quadratic(matrix):
    return {(1 << row) | (1 << column): matrix[row][column]
            for row in range(12) for column in range(row + 1, 12)
            if matrix[row][column]}


def full_charge_conjugation():
    matrix = [[Fraction(0) for column in range(12)] for row in range(12)]
    for color in range(3):
        for left, right, value in ((0, 3, 1), (1, 2, -1)):
            matrix[4 * color + left][4 * color + right] = Fraction(value)
            matrix[4 * color + right][4 * color + left] = Fraction(-value)
    return matrix


def pfaffian_function(matrix):
    @lru_cache(maxsize=None)
    def pfaffian(indices):
        if not indices:
            return Fraction(1)
        if len(indices) & 1:
            return Fraction(0)
        return sum(((-1) ** (position + 1)
                    * matrix[indices[0]][indices[position]]
                    * pfaffian(indices[1:position] + indices[position + 1:])
                    for position in range(1, len(indices))), Fraction(0))
    return pfaffian


def run():
    packet = Path(__file__).resolve().parent
    pins = {
        'SourceRadiusTransportSaturation.lean':
            'c78864f2ef82230d76d321c435c4baaf889c17551099b8b3d964bc5a0e63440d',
        'source_registry.json':
            'c372363243bbc56e5e21c7bf8de3b1efa4155aeb90e25b45db965a54993b4d9f',
        'scope_review.md':
            '151d8dd8c4e02711a4870617702ad619b0da0cf70345e0f854fe1df6d238653a',
        'verify_source_radius_transport_saturation.py':
            'b481b85154c0382153fe08cd64326683c1f0782f98abbb4c6ba71b5b46e41b8a',
    }
    for name, digest in pins.items():
        verify(hashlib.sha256((packet / name).read_bytes()).hexdigest() == digest,
               'preserved original ' + name)
    tree = ast.parse(Path(__file__).read_text(encoding='ascii'))
    for node in ast.walk(tree):
        verify(not isinstance(node, ast.Constant)
               or type(node.value).__name__ not in ('float', 'complex'),
               'exact arithmetic literal')
    for path in packet.iterdir():
        if path.is_file() and not path.name.startswith('.'):
            path.read_text(encoding='ascii')

    # SO(3) adjoint and the signed antiperiodic transport are distinct.
    adjoint = (-1, -1, 1)
    signed = tuple(-entry for entry in adjoint)
    verify(adjoint[0] * adjoint[1] * adjoint[2] == 1, 'adjoint determinant')
    verify(signed == (1, 1, -1), 'signed seam entries')
    verify(signed[0] * signed[1] * signed[2] == -1, 'signed seam determinant')

    # delta=log(3/2), tau=1: e*delta>1 from exact lower bounds, but
    # (tau+1)*exp(-delta*tau)=4/3>1. The original scalar bound fails.
    logarithm_lower = sum((Fraction((-1) ** (index + 1), index * 2 ** index)
                          for index in range(1, 5)), Fraction(0))
    exponential_lower = Fraction(1) + 1 + Fraction(1, 2) + Fraction(1, 6)
    verify(logarithm_lower == Fraction(77, 192), 'log lower sum')
    verify(logarithm_lower * exponential_lower > 1, 'e times delta exceeds one')
    verify(2 * Fraction(2, 3) == Fraction(4, 3) > 1, 'old scalar bound fails')

    # Full 6^4 torus, twelve rows per site, every supported word reaches root.
    # Its coefficient is 4^(-distance). Endpoint rows at alpha=log(4) are one.
    # Pinned sums at alpha'=log(2) require spatial counting.
    site_pin = Fraction(0)
    for site in product(range(6), repeat=4):
        distance = sum(min(coordinate, 6 - coordinate) for coordinate in site)
        for spin_color in range(12):
            coefficient = Fraction(1, 4 ** distance)
            verify(4 ** distance * coefficient == 1, 'complete endpoint row')
            site_pin += 2 ** distance * coefficient
    verify(site_pin == 12 * Fraction(21, 8) ** 4 == Fraction(583443, 1024),
           'exact finite-torus pin sum')
    corrected_pin_bound = 12 * ((1 + Fraction(1, 2)) / (1 - Fraction(1, 2))) ** 4
    verify(site_pin > 1, 'endpoint bound does not equal arbitrary pin bound')
    verify(site_pin <= corrected_pin_bound == 972, 'four-dimensional pin bound')

    # Full physical twelve-coordinate charge-conjugation matrix.
    charge = full_charge_conjugation()
    charge_squared = matrix_product(charge, charge)
    for row in range(12):
        for column in range(12):
            verify(charge_squared[row][column] == (-1 if row == column else 0),
                   'complete C squared')
    charge_pfaffian = pfaffian_function(charge)
    verify(charge_pfaffian(tuple(range(12))) == -1, 'three-color orientation')
    complete_quadratic = quadratic(charge)
    full_mask = (1 << 12) - 1

    # Averaging a local quadratic produces a quartic. Both c^{-1}=9/4 and 3
    # lie in the H-01 interval for L=9. Every one of the twelve fields remains.
    law = add(scale(Fraction(1, 2), exponential(scale(Fraction(-9, 4), complete_quadratic))),
              scale(Fraction(1, 2), exponential(scale(Fraction(-3), complete_quadratic))))
    connected = logarithm(law)
    quartet_mask = (1 << 0) | (1 << 3) | (1 << 4) | (1 << 7)
    verify(connected[quartet_mask] == Fraction(9, 64), 'local Gaussian variance quartic')
    verify(full_mask in law, 'all twelve retained fields saturated')
    restored = exponential(connected)
    for mask in range(1 << 12):
        verify(restored.get(mask, 0) == law.get(mask, 0), 'complete log identity')

    # Full residual Pfaffian reads its covariance coefficient even with no
    # forest edge. M=(1+t^2) I_12 is accretive and endpoint diagonal.
    residual_values = []
    for coefficient in (Fraction(1), Fraction(5, 4)):
        weight = exponential(scale(-coefficient, complete_quadratic))
        numerator = multiply(multiply(complete_quadratic, complete_quadratic), weight)
        residual_values.append(numerator[full_mask] / weight[full_mask])
        verify(residual_values[-1] == Fraction(30) / coefficient ** 2,
               'full twelve-field residual moment')
    verify(residual_values == [Fraction(30), Fraction(96, 5)], 'remote read survives')

    # Ward generator A=I and D=M=I: S=C^{-1}=-C. For the complete source row
    # F=I, S C D S - A S=0. The originally printed plus sign leaves 2S.
    covariance = [[-entry for entry in row] for row in charge]
    source_contact = matrix_product(matrix_product(covariance, charge), covariance)
    correct_contact = [[source_contact[row][column] - covariance[row][column]
                        for column in range(12)] for row in range(12)]
    wrong_contact = [[source_contact[row][column] + covariance[row][column]
                      for column in range(12)] for row in range(12)]
    source_gaussian = exponential(scale(-1, quadratic(covariance)))
    correct_ward = multiply(scale(2, quadratic(correct_contact)), source_gaussian)
    broken_ward = multiply(scale(2, quadratic(wrong_contact)), source_gaussian)
    for mask in range(1 << 12):
        verify(correct_ward.get(mask, 0) == 0, 'complete-source linear Ward contact')
    verify(bool(broken_ward), 'incorrect Ward sign gives a nonzero polynomial')

    # Full12 source disc witness, identified by independent integration review:
    # M=I_12, B=(i/2)I_12. Pfaffian ratio=(1+i/2)^6 has negative real part.
    # The principal square root of its determinant square is its negative.
    continued_branch = (Fraction(1), Fraction(0))
    for unused in range(6):
        continued_branch = rational_complex_multiply(
            continued_branch, (Fraction(1), Fraction(1, 2)))
    verify(continued_branch == (Fraction(-117, 64), Fraction(11, 16)),
           'exact full twelve-coordinate Pfaffian branch')
    determinant_ratio = (Fraction(1), Fraction(0))
    for unused in range(12):
        determinant_ratio = rational_complex_multiply(
            determinant_ratio, (Fraction(1), Fraction(1, 2)))
    verify(rational_complex_multiply(continued_branch, continued_branch)
           == determinant_ratio, 'branch squares to determinant ratio')
    verify(continued_branch[0] < 0 and continued_branch[1] > 0,
           'continued branch differs from principal scalar root')

    # One complete zero quartet and two massive colors. All principal
    # cofactors exist, but many saturated source index sets still give zero.
    singular = [[charge[row][column] if column >= 4 else Fraction(0)
                 for column in range(12)] for row in range(12)]
    cofactor = pfaffian_function(singular)
    saturated_zero = 0
    saturated_nonzero = 0
    for mask in range(1 << 12):
        if mask.bit_count() & 1:
            continue
        complement = tuple(index for index in range(12) if not (mask >> index) & 1)
        value = cofactor(complement)
        if mask.bit_count() < 4:
            verify(value == 0, 'insufficient saturation vanishes')
        elif value == 0:
            saturated_zero += 1
        else:
            saturated_nonzero += 1
    verify(cofactor(tuple(range(4, 12))) == 1, 'one rank-sized cofactor is nonzero')
    verify(cofactor((2, 3, 6, 7, 8, 9, 10, 11)) == 0, 'another saturated cofactor vanishes')
    verify(saturated_zero > 0 and saturated_nonzero > 0, 'saturation is not universal nonvanishing')

    return {
        'status': 'PASS',
        'assertions': assertions,
        'original_head': '085e02ba8ee538ee36cd33da09bffbf7f9bf0789',
        'preserved_file_sha256': pins,
        'finite_torus': [6, 6, 6, 6],
        'spin_color_coordinates_per_site': 12,
        'site_pin': str(site_pin),
        'corrected_pin_bound': str(corrected_pin_bound),
        'local_gaussian_quartic': str(connected[quartet_mask]),
        'residual_moments': [str(value) for value in residual_values],
        'complete_source_masks_checked': 1 << 12,
        'incorrect_ward_sign_nonzero_blades': len(broken_ward),
        'continued_pfaffian_branch': [str(value) for value in continued_branch],
        'saturated_zero_cofactors': saturated_zero,
        'saturated_nonzero_cofactors': saturated_nonzero,
        'scope': 'finite exact controls; physical conditional suppliers remain obligations',
        'score_change_requested': False,
    }


if __name__ == '__main__':
    print(json.dumps(run(), indent=2, sort_keys=True))

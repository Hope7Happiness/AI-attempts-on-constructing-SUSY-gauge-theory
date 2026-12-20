#!/usr/bin/env python3
"""Checks for the terminal Schur anti-concentration reduction."""

from fractions import Fraction
import math

import numpy as np
import sympy as sp


def exact_quartet_checks() -> int:
    checked = 0
    identity = sp.eye(4)
    skew = sp.Matrix(
        [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]
    )
    assert skew.T == -skew
    assert skew * skew == -identity
    checked += 2

    chirality = sp.diag(1, -1, 1, -1)
    k_matrix = sp.diag(1, -1)
    charge = sp.zeros(4)
    charge[:2, 2:] = k_matrix
    charge[2:, :2] = -k_matrix
    kramers = sp.zeros(4)
    kramers[:2, 2:] = sp.eye(2)
    kramers[2:, :2] = -sp.eye(2)

    def pfaffian_four(matrix: sp.Matrix):
        assert matrix.T == -matrix
        return (
            matrix[0, 1] * matrix[2, 3]
            - matrix[0, 2] * matrix[1, 3]
            + matrix[0, 3] * matrix[1, 2]
        )

    assert charge.T == -charge
    assert charge * charge == -identity
    assert charge * skew == -skew * charge
    assert pfaffian_four(charge) == 1
    assert kramers * kramers == -identity
    assert kramers * skew == skew * kramers
    assert kramers * chirality == chirality * kramers
    checked += 7

    for b in (3, 9, 27):
        for y in (1, 2, 5, 17):
            c = sp.Rational(b - 1, 2 * b)
            t = sp.Rational(2, b - 1)
            s = sp.Rational(b + 1, 2 * b)
            fine = (identity + y * skew).inv()
            shifted = fine + t * identity
            terminal = c ** -1 * (identity - t * shifted.inv())
            terminal_from_covariance = (s * identity + sp.Rational(y, b) * skew).inv()

            assert (fine + fine.T) / 2 == fine.T * fine
            assert fine.T == chirality * fine * chirality
            assert fine.T * charge == charge * fine
            assert terminal == terminal_from_covariance
            assert sp.factor(c**4 * shifted.det() * terminal.det() - fine.det()) == 0
            assert sp.factor(
                c**2
                * pfaffian_four(charge * shifted)
                * pfaffian_four(charge * terminal)
                - pfaffian_four(charge * fine)
            ) == 0
            expected_shifted_square = t * t + (1 + 2 * t) / (1 + y * y)
            assert sp.factor((shifted.T * shifted)[0, 0] - expected_shifted_square) == 0
            assert shifted.T * shifted == expected_shifted_square * identity
            assert terminal.T * terminal == (
                1 / (s * s + sp.Rational(y * y, b * b))
            ) * identity
            checked += 9
    return checked


def conditional_gate_checks() -> int:
    rng = np.random.default_rng(20261220)
    checked = 0
    for trial in range(80):
        groups = 5
        samples = 11
        size = 6
        matrices = []
        labels = []
        for group in range(groups):
            raw = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
            mean = raw / (18.0 + group)
            for _ in range(samples):
                noise = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
                matrices.append(mean + noise / (80.0 + trial))
                labels.append(group)

        conditional_means = {}
        for group in range(groups):
            indices = [index for index, label in enumerate(labels) if label == group]
            conditional_means[group] = sum(matrices[index] for index in indices) / samples

        gaps = {
            group: np.linalg.svd(np.eye(size) - conditional_means[group], compute_uv=False)[-1]
            for group in range(groups)
        }
        kappa = sorted(gaps.values())[2]
        event_groups = {group for group, gap in gaps.items() if gap >= kappa}
        pi = len(event_groups) / groups
        variance = sum(
            np.linalg.norm(matrices[index] - conditional_means[labels[index]], "fro") ** 2
            for index in range(len(matrices))
            if labels[index] in event_groups
        ) / len(matrices)
        threshold = kappa / 2.0
        actual = sum(
            np.linalg.svd(np.eye(size) - matrix, compute_uv=False)[-1] >= threshold
            for matrix in matrices
        ) / len(matrices)
        lower = pi - 4.0 * variance / (kappa * kappa)
        assert actual + 2.0e-12 >= lower
        checked += 1

    # Exact scalar fixture for the conditional Pythagorean identity.
    values = [Fraction(1, 10), Fraction(3, 10), Fraction(7, 10), Fraction(9, 10)]
    fine_groups = [0, 0, 1, 1]
    coarse_groups = [0, 0, 0, 0]

    def conditional_means(data, groups):
        result = {}
        for group in set(groups):
            subset = [value for value, label in zip(data, groups) if label == group]
            result[group] = sum(subset, Fraction(0)) / len(subset)
        return result

    fine_means = conditional_means(values, fine_groups)
    coarse_means = conditional_means(values, coarse_groups)
    total = sum((value - coarse_means[0]) ** 2 for value in values) / len(values)
    within = sum((value - fine_means[group]) ** 2 for value, group in zip(values, fine_groups)) / len(values)
    discarded = sum((fine_means[group] - coarse_means[0]) ** 2 for group in fine_groups) / len(values)
    assert total == within + discarded
    checked += 1
    return checked


def asymptotic_checks() -> int:
    checked = 0
    rank = 12 * 32**4
    for n in (96, 288, 864, 2592):
        b = n / 32.0
        volume = float(n**4)
        t = 2.0 / (b - 1.0)
        s = (1.0 + 1.0 / b) / 2.0
        log_y = math.log(b) + n**3

        # Stable logarithms for y=b exp(N^3).
        log_one_plus_y2 = 2.0 * log_y + math.log1p(math.exp(-2.0 * log_y))
        log_sigma_d_inverse = 0.5 * log_one_plus_y2
        correction = (1.0 + 2.0 * t) * math.exp(-log_one_plus_y2)
        sigma_a_square = t * t + correction
        absolute_log_sigma_a = abs(0.5 * math.log(sigma_a_square))
        log_terminal_inverse = 0.5 * (
            2.0 * n**3 + math.log1p(s * s * math.exp(-2.0 * n**3))
        )

        assert log_terminal_inverse >= n**3 - 1.0e-12
        assert absolute_log_sigma_a <= math.log(2.0 / t) + 1.0e-12
        w_upper = 13.0 + 4.0 / (volume * t * t)
        assert w_upper < 14.0

        shifted_moment = (
            4.0 * absolute_log_sigma_a**2
            + (rank - 4.0) * abs(math.log1p(t)) ** 2
        ) / volume
        assert shifted_moment < 1.0

        for p in (1.0, 1.1, 1.2, 1.3):
            unshifted = 4.0 * log_sigma_d_inverse**p / volume
            target_power = n ** (3.0 * p - 4.0)
            ratio = unshifted / target_power
            assert 3.9 < ratio < 4.2
            checked += 1

        endpoint = 4.0 * log_sigma_d_inverse ** (4.0 / 3.0) / volume
        assert 3.9 < endpoint < 4.2
        checked += 5
    return checked


if __name__ == "__main__":
    counts = {
        "exact quartet and Schur": exact_quartet_checks(),
        "one-power conditional gate": conditional_gate_checks(),
        "surface asymptotics": asymptotic_checks(),
    }
    print(counts)
    print("PASS", sum(counts.values()))

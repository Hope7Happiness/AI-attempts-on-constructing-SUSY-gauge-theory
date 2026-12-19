#!/usr/bin/env python3
"""Checks for the zero-mode-safe compensated-mark Hessian."""

from __future__ import annotations

from fractions import Fraction
import math

import numpy as np


TOLERANCE = 2.0e-9


def scalar_functions(value: float, scale: float) -> tuple[float, float, float]:
    first = scale + (1.0 - scale) * value
    second = 4.0 * scale + (1.0 - 4.0 * scale) * value
    function = scale * scale * (1.0 - value) ** 2 / (first * second)
    derivative = scale / 3.0 * (second**-2 - first**-2)
    second_derivative = 2.0 * scale / 3.0 * (
        (1.0 - scale) * first**-3
        - (1.0 - 4.0 * scale) * second**-3
    )
    return function, derivative, second_derivative


def check_exact_scalar_grid() -> int:
    checks = 0
    for denominator in range(5, 55):
        scale = Fraction(1, denominator)
        if not scale < Fraction(1, 4):
            continue
        for value_denominator in range(1, 31):
            for numerator in range(value_denominator + 1):
                value = Fraction(numerator, value_denominator)
                first = scale + (1 - scale) * value
                second = 4 * scale + (1 - 4 * scale) * value
                direct = scale * scale * (1 - value) ** 2 / (first * second)
                partial = (
                    scale * scale / ((1 - scale) * (1 - 4 * scale))
                    + scale / (3 * (1 - scale) * first)
                    - scale / (3 * (1 - 4 * scale) * second)
                )
                derivative = scale / 3 * (second**-2 - first**-2)
                second_derivative = 2 * scale / 3 * (
                    (1 - scale) * first**-3
                    - (1 - 4 * scale) * second**-3
                )
                assert direct == partial
                assert derivative <= 0
                assert second_derivative >= 0
                checks += 3
    for denominator in range(5, 55):
        scale = Fraction(1, denominator)
        function, derivative, second_derivative = scalar_functions(0.0, float(scale))
        assert abs(function - 0.25) <= TOLERANCE
        assert abs(derivative + 5.0 / (16.0 * float(scale))) <= TOLERANCE
        expected = (21.0 - 20.0 * float(scale)) / (32.0 * float(scale) ** 2)
        assert abs(second_derivative - expected) <= TOLERANCE * expected
        checks += 3
    return checks


def matrix_function(matrix: np.ndarray, scale: float) -> tuple[np.ndarray, np.ndarray]:
    values, vectors = np.linalg.eigh(matrix)
    functions = np.array([scalar_functions(float(x), scale)[0] for x in values])
    derivatives = np.array([scalar_functions(float(x), scale)[1] for x in values])
    return (vectors * functions) @ vectors.conj().T, (vectors * derivatives) @ vectors.conj().T


def triple_trace(resolvent: np.ndarray, change: np.ndarray) -> float:
    value = np.trace(resolvent @ change @ resolvent @ change @ resolvent)
    return float(value.real)


def hessian_value(matrix: np.ndarray, change: np.ndarray, scale: float) -> float:
    identity = np.eye(matrix.shape[0])
    first = np.linalg.inv(scale * identity + (1.0 - scale) * matrix)
    second = np.linalg.inv(4.0 * scale * identity + (1.0 - 4.0 * scale) * matrix)
    return 2.0 * scale / 3.0 * (
        (1.0 - scale) * triple_trace(first, change)
        - (1.0 - 4.0 * scale) * triple_trace(second, change)
    )


def check_matrix_hessian() -> int:
    rng = np.random.default_rng(305660)
    checks = 0
    for dimension in (4, 7, 11):
        for scale in (1.0 / 64.0, 1.0 / 144.0, 1.0 / 400.0):
            for _ in range(24):
                values = rng.uniform(0.0, 1.0, size=dimension)
                values[0] = 0.0
                values[-1] = 1.0
                matrix = np.diag(values)
                raw = rng.normal(size=(dimension, dimension)) + 1j * rng.normal(
                    size=(dimension, dimension)
                )
                change = (raw + raw.conj().T) / (8.0 * dimension)
                analytic = hessian_value(matrix, change, scale)
                assert analytic >= -TOLERANCE

                eigenvalues = values
                divided = 0.0
                for left in range(dimension):
                    for right in range(dimension):
                        left_derivative = scalar_functions(
                            float(eigenvalues[left]), scale
                        )[1]
                        right_derivative = scalar_functions(
                            float(eigenvalues[right]), scale
                        )[1]
                        if abs(eigenvalues[left] - eigenvalues[right]) < 1.0e-14:
                            kernel = scalar_functions(float(eigenvalues[left]), scale)[2]
                        else:
                            kernel = (left_derivative - right_derivative) / (
                                eigenvalues[left] - eigenvalues[right]
                            )
                        assert kernel >= -TOLERANCE
                        divided += kernel * abs(change[left, right]) ** 2
                        checks += 1
                assert abs(analytic - divided) <= TOLERANCE * max(1.0, analytic)
                checks += 2
    return checks


def random_contraction(rng: np.random.Generator, dimension: int) -> np.ndarray:
    raw = rng.normal(size=(dimension, dimension)) + 1j * rng.normal(
        size=(dimension, dimension)
    )
    unitary, _ = np.linalg.qr(raw)
    values = rng.uniform(0.0, 1.0, size=dimension)
    values[0] = 0.0
    values[-1] = 1.0
    return (unitary * values) @ unitary.conj().T


def check_global_remainder() -> int:
    rng = np.random.default_rng(658660)
    nodes, weights = np.polynomial.legendre.leggauss(96)
    times = (nodes + 1.0) / 2.0
    weights = weights / 2.0
    checks = 0
    for dimension in (4, 6, 9):
        for scale in (1.0 / 64.0, 1.0 / 256.0):
            for _ in range(12):
                initial = random_contraction(rng, dimension)
                final = random_contraction(rng, dimension)
                change = final - initial
                initial_function, initial_derivative = matrix_function(initial, scale)
                final_function, _ = matrix_function(final, scale)
                left = float(
                    (
                        np.trace(final_function)
                        - np.trace(initial_function)
                        - np.trace(initial_derivative @ change)
                    ).real
                )
                integral = 0.0
                upper = 0.0
                for time, weight in zip(times, weights, strict=True):
                    intermediate = initial + time * change
                    identity = np.eye(dimension)
                    first = np.linalg.inv(
                        scale * identity + (1.0 - scale) * intermediate
                    )
                    second = np.linalg.inv(
                        4.0 * scale * identity + (1.0 - 4.0 * scale) * intermediate
                    )
                    first_trace = triple_trace(first, change)
                    second_trace = triple_trace(second, change)
                    bracket = (1.0 - scale) * first_trace - (
                        1.0 - 4.0 * scale
                    ) * second_trace
                    assert bracket >= -2.0e-7
                    integral += weight * (1.0 - time) * 2.0 * scale / 3.0 * bracket
                    upper += (
                        weight
                        * (1.0 - time)
                        * 2.0
                        * scale
                        / 3.0
                        * (1.0 - scale)
                        * first_trace
                    )
                    checks += 1
                assert left >= -2.0e-7
                assert left <= upper + 2.0e-7
                assert abs(left - integral) <= 3.0e-7 * max(1.0, abs(left))
                checks += 3
    return checks


def check_selection_rules() -> int:
    rng = np.random.default_rng(660305)
    checks = 0
    for momentum_count in (5, 7, 11, 16):
        color_count = 3
        dimension = momentum_count * color_count
        diagonal = rng.uniform(0.0, 1.0, size=dimension)
        diagonal[0] = 0.0
        for scale in (1.0 / 64.0, 1.0 / 196.0):
            derivative = np.diag(
                [scalar_functions(float(value), scale)[1] for value in diagonal]
            )
            for shift in range(1, momentum_count):
                color_raw = rng.normal(size=(color_count, color_count)) + 1j * rng.normal(
                    size=(color_count, color_count)
                )
                change = np.zeros((dimension, dimension), dtype=complex)
                for momentum in range(momentum_count):
                    target = (momentum + shift) % momentum_count
                    for left_color in range(color_count):
                        for right_color in range(color_count):
                            left = target * color_count + left_color
                            right = momentum * color_count + right_color
                            change[left, right] += color_raw[left_color, right_color]
                change = change + change.conj().T
                assert abs(np.trace(derivative @ change)) <= TOLERANCE
                checks += 1

            # Constant off-Cartan root mixing has zero color diagonal.
            root_change = np.array(
                [[0.0, 1.0 + 0.2j, -0.3j], [1.0 - 0.2j, 0.0, 0.7], [0.3j, 0.7, 0.0]],
                dtype=complex,
            )
            change = np.kron(np.eye(momentum_count), root_change)
            assert abs(np.trace(derivative @ change)) <= TOLERANCE
            checks += 1
    return checks


def main() -> None:
    scalar_checks = check_exact_scalar_grid()
    hessian_checks = check_matrix_hessian()
    remainder_checks = check_global_remainder()
    selection_checks = check_selection_rules()
    total = scalar_checks + hessian_checks + remainder_checks + selection_checks
    print("PASS compensated flat-comparator Hessian")
    print(f"exact scalar checks={scalar_checks}")
    print(f"matrix Hessian checks={hessian_checks}")
    print(f"global remainder checks={remainder_checks}")
    print(f"Fourier/color selection checks={selection_checks}")
    print(f"total checks={total}")


if __name__ == "__main__":
    main()

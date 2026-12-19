#!/usr/bin/env python3
"""Finite checks for the complete tail-to-relative-phase moment bridge."""

from __future__ import annotations

import math

import numpy as np


TOLERANCE = 8.0e-10
PHYSICAL_QUARTETS = 3 * 32**4


def comparator_floor() -> float:
    return (1.0 + 1.0 / (16.0 * PHYSICAL_QUARTETS)) ** -0.5


def random_unitary(size: int, rng: np.random.Generator) -> np.ndarray:
    raw = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
    unitary, triangular = np.linalg.qr(raw)
    diagonal = np.diag(triangular)
    phases = np.where(np.abs(diagonal) > 0.0, diagonal / np.abs(diagonal), 1.0)
    return unitary @ np.diag(np.conjugate(phases))


def circle_matrix(
    singular_values: np.ndarray, unitary: np.ndarray
) -> np.ndarray:
    eigenvalues: list[complex] = []
    for singular_value in singular_values:
        angle = math.acos(float(singular_value))
        value = math.cos(angle) * np.exp(1j * angle)
        eigenvalues.extend((value, value, np.conjugate(value), np.conjugate(value)))
    return unitary @ np.diag(eigenvalues) @ np.conjugate(unitary.T)


def difference_square(actual: np.ndarray, comparator: np.ndarray) -> np.ndarray:
    difference = actual - comparator
    return np.conjugate(difference.T) @ difference


def trace_power(matrix: np.ndarray, order: int) -> float:
    eigenvalues = np.maximum(np.linalg.eigvalsh(matrix), 0.0)
    return float(np.sum(eigenvalues**order))


def check_noncommuting_tail_moments() -> tuple[int, float]:
    rng = np.random.default_rng(651305)
    floor = comparator_floor()
    cases = 0
    smallest_margin = math.inf
    for quartets in range(1, 9):
        size = 4 * quartets
        for _ in range(180):
            actual_singular = rng.uniform(0.0, 1.0, size=quartets)
            comparator_singular = rng.uniform(floor, 1.0, size=quartets)
            actual = circle_matrix(actual_singular, random_unitary(size, rng))
            comparator = circle_matrix(
                comparator_singular, random_unitary(size, rng)
            )
            square = difference_square(actual, comparator)
            threshold = float(rng.uniform(0.08, 0.96))
            minimum_threshold = 1.0 - floor * floor
            threshold = max(threshold, minimum_threshold + 1.0e-5)
            gap = floor - math.sqrt(1.0 - threshold)
            tail_count = int(np.sum(1.0 - actual_singular**2 > threshold))
            for order in (1, 2, 3, 4):
                moment = trace_power(square, order)
                required = 4.0 * tail_count * gap ** (2 * order)
                assert moment + TOLERANCE >= required
                smallest_margin = min(smallest_margin, moment - required)
            cases += 1
    return cases, smallest_margin


def check_collision_substitution() -> tuple[int, float]:
    rng = np.random.default_rng(646637)
    floor = comparator_floor()
    cases = 0
    smallest_margin = math.inf
    for quartets in range(1, 10):
        size = 4 * quartets
        for _ in range(160):
            actual_singular = rng.uniform(0.0, 1.0, size=quartets)
            comparator_singular = rng.uniform(floor, 1.0, size=quartets)
            actual = circle_matrix(actual_singular, random_unitary(size, rng))
            comparator = circle_matrix(
                comparator_singular, random_unitary(size, rng)
            )
            square = difference_square(actual, comparator)
            defects = 1.0 - actual_singular**2
            threshold = float(rng.uniform(0.05, 0.94))
            threshold = max(threshold, 1.0 - floor * floor + 1.0e-5)
            gap = floor - math.sqrt(1.0 - threshold)
            collision = float(np.sum(defects**2))
            mean_mark = float(np.sum(defects))
            for order in (1, 2, 3):
                moment = trace_power(square, order)
                upper = (
                    threshold * mean_mark
                    + (1.0 - threshold)
                    * moment
                    / (4.0 * gap ** (2 * order))
                )
                assert collision <= upper + TOLERANCE
                smallest_margin = min(smallest_margin, upper - collision)
            cases += 1
    return cases, smallest_margin


def check_weighted_laws() -> tuple[int, float]:
    rng = np.random.default_rng(637646)
    floor = comparator_floor()
    cases = 0
    smallest_margin = math.inf
    for _ in range(360):
        quartets = int(rng.integers(1, 8))
        size = 4 * quartets
        sample_count = int(rng.integers(8, 25))
        weights = rng.random(sample_count)
        weights /= np.sum(weights)
        threshold = float(rng.uniform(0.15, 0.9))
        threshold = max(threshold, 1.0 - floor * floor + 1.0e-5)
        gap = floor - math.sqrt(1.0 - threshold)
        mean_counts = 0.0
        mean_moments = {1: 0.0, 2: 0.0, 3: 0.0}
        for weight in weights:
            actual_singular = rng.uniform(0.0, 1.0, size=quartets)
            comparator_singular = rng.uniform(floor, 1.0, size=quartets)
            actual = circle_matrix(actual_singular, random_unitary(size, rng))
            comparator = circle_matrix(
                comparator_singular, random_unitary(size, rng)
            )
            square = difference_square(actual, comparator)
            mean_counts += weight * float(
                np.sum(1.0 - actual_singular**2 > threshold)
            )
            for order in mean_moments:
                mean_moments[order] += weight * trace_power(square, order)
        for order, moment in mean_moments.items():
            upper = moment / (4.0 * gap ** (2 * order))
            assert mean_counts <= upper + TOLERANCE
            smallest_margin = min(smallest_margin, upper - mean_counts)
        cases += 1
    return cases, smallest_margin


def check_conditional_prediction_decomposition() -> tuple[int, float]:
    rng = np.random.default_rng(634646)
    floor = comparator_floor()
    cases = 0
    largest_residual = 0.0
    for _ in range(240):
        quartets = int(rng.integers(1, 5))
        size = 4 * quartets
        group_weights = rng.random(5)
        group_weights /= np.sum(group_weights)
        total_square = 0.0
        conditional_variance = 0.0
        prediction_square = 0.0
        for group_weight in group_weights:
            sample_weights = rng.random(7)
            sample_weights /= np.sum(sample_weights)
            comparator_singular = rng.uniform(floor, 1.0, size=quartets)
            comparator = circle_matrix(
                comparator_singular, random_unitary(size, rng)
            )
            samples: list[np.ndarray] = []
            for _sample in sample_weights:
                actual_singular = rng.uniform(0.0, 1.0, size=quartets)
                samples.append(
                    circle_matrix(actual_singular, random_unitary(size, rng))
                )
            conditional_mean = sum(
                weight * sample
                for weight, sample in zip(sample_weights, samples)
            )
            for sample_weight, sample in zip(sample_weights, samples):
                total_square += group_weight * sample_weight * float(
                    np.vdot(sample - comparator, sample - comparator).real
                )
                conditional_variance += group_weight * sample_weight * float(
                    np.vdot(sample - conditional_mean, sample - conditional_mean).real
                )
            prediction_square += group_weight * float(
                np.vdot(
                    conditional_mean - comparator,
                    conditional_mean - comparator,
                ).real
            )
        residual = abs(total_square - conditional_variance - prediction_square)
        assert residual <= 2.0e-10
        largest_residual = max(largest_residual, residual)
        cases += 1
    return cases, largest_residual


def check_total_mark_variance() -> tuple[int, float]:
    rng = np.random.default_rng(646314)
    cases = 0
    largest_residual = 0.0
    for _ in range(300):
        group_count = int(rng.integers(2, 8))
        group_weights = rng.random(group_count)
        group_weights /= np.sum(group_weights)
        all_values: list[float] = []
        all_weights: list[float] = []
        conditional_variance = 0.0
        conditional_means: list[float] = []
        for group_weight in group_weights:
            sample_count = int(rng.integers(3, 10))
            within_weights = rng.random(sample_count)
            within_weights /= np.sum(within_weights)
            values = rng.uniform(0.0, 12.0, size=sample_count)
            mean = float(np.dot(within_weights, values))
            conditional_means.append(mean)
            conditional_variance += group_weight * float(
                np.dot(within_weights, (values - mean) ** 2)
            )
            all_values.extend(float(value) for value in values)
            all_weights.extend(
                float(group_weight * weight) for weight in within_weights
            )
        overall_mean = float(np.dot(all_weights, all_values))
        total_variance = float(
            np.dot(all_weights, (np.asarray(all_values) - overall_mean) ** 2)
        )
        discarded_mean_variance = float(
            np.dot(
                group_weights,
                (np.asarray(conditional_means) - overall_mean) ** 2,
            )
        )
        residual = abs(
            total_variance - conditional_variance - discarded_mean_variance
        )
        assert residual <= 2.0e-11
        largest_residual = max(largest_residual, residual)
        cases += 1
    return cases, largest_residual


def check_phase_quartic_and_resonance() -> tuple[int, float]:
    rng = np.random.default_rng(637019)
    cases = 0
    smallest_margin = math.inf
    for size in (4, 8, 16, 28):
        for repetition in range(220):
            if repetition == 0:
                phases = np.full(size, math.pi)
            elif repetition == 1:
                phases = np.zeros(size)
            else:
                phases = rng.uniform(-math.pi, math.pi, size=size)
            eigenvalues = np.sin(phases / 2.0) ** 2
            quartic_moment = float(np.sum(eigenvalues**2))
            phase_bound = float(np.sum(phases**4)) / 16.0
            assert quartic_moment <= phase_bound + TOLERANCE
            smallest_margin = min(smallest_margin, phase_bound - quartic_moment)
            if repetition == 0:
                assert abs(quartic_moment - size) <= TOLERANCE
            cases += 1
    return cases, smallest_margin


def check_limiting_sharpness() -> tuple[int, float]:
    floor = comparator_floor()
    threshold = 0.75
    boundary = math.sqrt(1.0 - threshold)
    ratios: list[float] = []
    for exponent in range(2, 10):
        actual = (boundary - 10.0 ** (-exponent)) * np.eye(4)
        comparator = floor * np.eye(4)
        square = difference_square(actual, comparator)
        gap = floor - boundary
        moment = trace_power(square, 2)
        ratios.append(moment / (4.0 * gap**4))
        assert ratios[-1] >= 1.0 - TOLERANCE
    assert ratios[-1] < ratios[0]
    assert abs(ratios[-1] - 1.0) < 2.0e-7
    return len(ratios), ratios[-1]


def main() -> None:
    noncommuting_cases, noncommuting_margin = check_noncommuting_tail_moments()
    collision_cases, collision_margin = check_collision_substitution()
    weighted_cases, weighted_margin = check_weighted_laws()
    decomposition_cases, decomposition_residual = (
        check_conditional_prediction_decomposition()
    )
    variance_cases, variance_residual = check_total_mark_variance()
    phase_cases, phase_margin = check_phase_quartic_and_resonance()
    sharpness_cases, sharpness_ratio = check_limiting_sharpness()
    total = (
        noncommuting_cases * 4
        + collision_cases * 3
        + weighted_cases * 3
        + decomposition_cases
        + variance_cases
        + phase_cases
        + sharpness_cases
    )
    print("PASS complete tail-to-relative-phase moment bridge")
    print(f"assertion families={total}")
    print(f"noncommuting complete-matrix cases={noncommuting_cases}")
    print(f"collision-substitution cases={collision_cases}")
    print(f"weighted algebraic terminal-law cases={weighted_cases}")
    print(f"conditional prediction decompositions={decomposition_cases}")
    print(f"total-variance decompositions={variance_cases}")
    print(f"phase/resonance cases={phase_cases}")
    print(f"limiting-sharpness cases={sharpness_cases}")
    print(f"smallest noncommuting margin={noncommuting_margin:.12e}")
    print(f"smallest collision margin={collision_margin:.12e}")
    print(f"smallest weighted-law margin={weighted_margin:.12e}")
    print(f"largest prediction residual={decomposition_residual:.12e}")
    print(f"largest total-variance residual={variance_residual:.12e}")
    print(f"smallest phase margin={phase_margin:.12e}")
    print(f"limiting sharpness ratio={sharpness_ratio:.12f}")


if __name__ == "__main__":
    main()

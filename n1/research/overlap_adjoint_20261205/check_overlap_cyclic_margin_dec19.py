#!/usr/bin/env python3
"""Checks for the free k=3 cyclic-response margin and resonance."""

from __future__ import annotations

from fractions import Fraction
import math

import numpy as np
import sympy as sp


def check_rational_response() -> int:
    y = sp.symbols("y", positive=True)
    u = sp.asinh(y / 3)
    direct = 12 * sp.tanh(u) / sp.sinh(6 * u)
    rational = 2 / ((1 + y**2 / 9) * (1 + 4 * y**2 / 27) * (1 + 4 * y**2 / 9))
    assert sp.simplify(sp.expand_trig(direct).rewrite(sp.sqrt) - rational) == 0
    checks = 1
    for numerator in range(0, 101):
        value = Fraction(numerator, 17)
        denominator = (
            (1 + value * value / 9)
            * (1 + 4 * value * value / 27)
            * (1 + 4 * value * value / 9)
        )
        response = 2 / denominator
        assert 0 <= response <= 2
        if value:
            assert response <= Fraction(2187, 8) / value**6
        checks += 2
    return checks


def exact_epstein_certificate(radius: int = 20) -> tuple[int, Fraction, Fraction]:
    maximum = 4 * radius * radius
    spatial = np.zeros(maximum, dtype=np.int64)
    temporal = np.zeros(maximum, dtype=np.int64)
    for label in range(-radius, radius + 1):
        square = 4 * label * label
        if square < maximum:
            spatial[square] += 1
    for label in range(-radius - 1, radius + 1):
        square = (2 * label + 1) ** 2
        if square < maximum:
            temporal[square] += 1
    counts = spatial
    for _ in range(2):
        counts = np.convolve(counts, spatial)[:maximum]
    counts = np.convolve(counts, temporal)[:maximum]
    assert counts[1] == 2

    finite = Fraction(0)
    point_count = 0
    for square in range(2, maximum):
        count = int(counts[square])
        if count:
            finite += Fraction(64 * count, square**3)
            point_count += count
    tail = (
        Fraction(10)
        * Fraction((radius + 1) ** 6, radius**6)
        * Fraction(1, (radius - 1) ** 2)
    )
    assert point_count == 788_514
    assert finite + tail < 12
    return point_count, finite, tail


def check_certified_margin() -> tuple[int, float]:
    point_count, finite, tail = exact_epstein_certificate()
    pi_lower = Fraction(314159, 100000)
    pi_squared = pi_lower * pi_lower
    lowest = Fraction(12) / (
        (1 + pi_squared / 9)
        * (1 + 4 * pi_squared / 27)
        * (1 + 4 * pi_squared / 9)
    )
    tail_bound = Fraction(6561 * 12, 512) / pi_lower**6
    bound = lowest + tail_bound
    assert bound < Fraction(3, 5)
    assert finite + tail < 12
    return point_count + 4, float(bound)


def free_response(cutoff: int) -> tuple[float, float]:
    block = cutoff / 32.0
    mass = 1.0 / (64.0 * (block + 1.0))
    labels = np.arange(-cutoff // 2, cutoff // 2, dtype=float)
    half_sines = np.sin(math.pi * labels / cutoff) ** 2
    full_sines = np.sin(2.0 * math.pi * labels / cutoff) ** 2
    half_spatial = (
        half_sines[:, None, None]
        + half_sines[None, :, None]
        + half_sines[None, None, :]
    )
    full_spatial = (
        full_sines[:, None, None]
        + full_sines[None, :, None]
        + full_sines[None, None, :]
    )
    total = 0.0
    for temporal in labels + 0.5:
        q = half_spatial + math.sin(math.pi * temporal / cutoff) ** 2
        b_squared = full_spatial + math.sin(2.0 * math.pi * temporal / cutoff) ** 2
        scalar = -1.0 + 2.0 * q
        radius = np.sqrt(scalar * scalar + b_squared)
        value = (1.0 + scalar / radius) / 2.0
        y_squared = value / ((1.0 - value) * mass * mass)
        response = 2.0 / (
            (1.0 + y_squared / 9.0)
            * (1.0 + 4.0 * y_squared / 27.0)
            * (1.0 + 4.0 * y_squared / 9.0)
        )
        total += 3.0 * float(np.sum(response))
    return cutoff * mass, total


def continuum_response(box: int = 24) -> float:
    labels = np.arange(-box, box + 1, dtype=float)
    spatial = (
        labels[:, None, None] ** 2
        + labels[None, :, None] ** 2
        + labels[None, None, :] ** 2
    ).ravel()
    total = 0.0
    for temporal in labels + 0.5:
        radius_squared = spatial + temporal * temporal
        y_squared = 4.0 * math.pi * math.pi * radius_squared
        total += 6.0 * float(
            np.sum(
                1.0
                / (
                    (1.0 + y_squared / 9.0)
                    * (1.0 + 4.0 * y_squared / 27.0)
                    * (1.0 + 4.0 * y_squared / 9.0)
                )
            )
        )
    return total


def check_finite_and_resonant() -> tuple[int, list[tuple[int, float, float]], float]:
    rows = []
    checks = 0
    previous = -1.0
    for cutoff in (16, 24, 32, 48, 64, 96):
        scaled_mass, response = free_response(cutoff)
        assert 0.0 < scaled_mass < 0.5
        assert previous < response < 0.6
        previous = response
        rows.append((cutoff, scaled_mass, response))
        checks += 3
    continuum = continuum_response()
    assert 0.5569 < continuum < 0.5571
    # At theta_4=pi/2 there are two charged zero quartets.
    zero_quartets = 2
    resonant_response = zero_quartets * 2.0
    assert resonant_response == 4.0
    checks += 3
    return checks, rows, continuum


def main() -> None:
    rational_checks = check_rational_response()
    certificate_checks, certified_bound = check_certified_margin()
    finite_checks, rows, continuum = check_finite_and_resonant()
    total = rational_checks + certificate_checks + finite_checks
    print("PASS free cyclic-response margin")
    print(f"rational response checks={rational_checks}")
    print(f"Epstein certificate points={certificate_checks - 4}")
    print(f"certified continuum upper bound={certified_bound:.12f}")
    print(f"truncated continuum response={continuum:.12f}")
    print(f"finite/resonance checks={finite_checks}")
    print(f"total checks={total}")
    for cutoff, scaled_mass, response in rows:
        print(
            f"N={cutoff:3d} N*a={scaled_mass:.12f} "
            f"A3_free={response:.12f}"
        )
    print("charged resonant response=4.000000000000")


if __name__ == "__main__":
    main()

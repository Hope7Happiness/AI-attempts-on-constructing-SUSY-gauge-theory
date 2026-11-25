"""Exact finite checks of the actual thin-path Gaussian obstruction.

No floating point arithmetic and no physical-field truncation.  The finite
checks support the separate arbitrary-depth proof; they do not certify it.
"""

from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path


PERIOD = 6
COS = tuple(map(Fraction, (1, Fraction(1, 2), Fraction(-1, 2), -1,
                          Fraction(-1, 2), Fraction(1, 2))))


def step(position, direction, period):
    result = list(position)
    result[direction] = (result[direction] + 1) % period
    return tuple(result)


def plaquette_current(period, first, second):
    origin = (0, 0, 0, 0)
    one_first = step(origin, first, period)
    one_second = step(origin, second, period)
    return {(origin, first): 1, (one_first, second): 1,
            (one_second, first): -1, (origin, second): -1}


def current_data(current, period):
    divergence = {}
    periods = [0] * 4
    for (position, direction), value in current.items():
        endpoint = step(position, direction, period)
        divergence[position] = divergence.get(position, 0) - value
        divergence[endpoint] = divergence.get(endpoint, 0) + value
        periods[direction] += value
    return (sum(value * value for value in current.values()),
            all(value == 0 for value in divergence.values()), periods)


def lift(current, factor):
    result = {}
    for (position, direction), value in current.items():
        fine_position = tuple(factor * coordinate for coordinate in position)
        for _ in range(factor):
            key = (fine_position, direction)
            assert key not in result, "Different coarse paths shared a fine edge"
            result[key] = value
            fine_position = step(fine_position, direction, PERIOD)
    return result


def line_norm_squared(momentum, factor):
    return factor + 2 * sum(
        (factor - offset) * COS[(momentum * offset) % PERIOD]
        for offset in range(1, factor)
    )


def exact_fourier_variance(factor, first, second):
    total_variance = Fraction(0)
    parseval = Fraction(0)
    largest_laplacian = Fraction(0)
    nonzero_momenta = 0
    for momentum in product(range(PERIOD), repeat=4):
        eigenvalue = 2 * sum(1 - COS[k] for k in momentum)
        numerator = (
            line_norm_squared(momentum[first], factor)
            * 2 * (1 - COS[(factor * momentum[second]) % PERIOD])
            + line_norm_squared(momentum[second], factor)
            * 2 * (1 - COS[(factor * momentum[first]) % PERIOD])
        )
        assert numerator >= 0
        parseval += numerator
        largest_laplacian = max(largest_laplacian, eigenvalue)
        if eigenvalue:
            nonzero_momenta += 1
            total_variance += numerator / eigenvalue
        else:
            # This is the exact numerator of the regulated zero-mode term.
            assert numerator == 0
    volume = PERIOD ** 4
    assert parseval / volume == 4 * factor
    assert largest_laplacian == 16
    assert nonzero_momenta == volume - 1
    total_variance /= volume
    assert total_variance >= Fraction(factor, 4)
    return total_variance


def main():
    cases = []
    for factor in (1, 3):
        coarse_period = PERIOD // factor
        values = []
        for first, second in combinations(range(4), 2):
            current = plaquette_current(coarse_period, first, second)
            fine_current = lift(current, factor)
            coarse_norm, coarse_closed, coarse_periods = current_data(
                current, coarse_period)
            fine_norm, fine_closed, fine_periods = current_data(
                fine_current, PERIOD)
            assert coarse_norm == 4
            assert fine_norm == factor * coarse_norm
            assert coarse_closed and fine_closed
            assert coarse_periods == fine_periods == [0, 0, 0, 0]
            values.append(exact_fourier_variance(factor, first, second))
        assert len(set(values)) == 1
        # The quadratic proof gives the tensor product with the identity
        # on all three adjoint colors.  Record that exact multiplicity;
        # do not pretend to have constructed a 15,552-square matrix.
        cases.append({
            "blocking_factor": factor,
            "coarse_period": coarse_period,
            "plaquette_planes_checked": len(values),
            "fine_current_squared_norm": fine_norm,
            "one_color_variance_over_g_squared": str(values[0]),
            "three_color_variance_over_g_squared": str(3 * values[0]),
            "one_color_lower_bound": str(Fraction(factor, 4)),
        })

    volume = PERIOD ** 4
    certificate = {
        "scope": "Exact finite path and full Fourier identities only",
        "analytic_claims_certified_by_script": False,
        "passed": True,
        "fine_period": PERIOD,
        "fine_sites": volume,
        "gauge_directions": 4,
        "adjoint_colors": 3,
        "full_real_gauge_matrix_dimension": 3 * 4 * volume,
        "full_matrix_materialized": False,
        "nonzero_gauge_eigenvalues_with_multiplicity": 3 * 3 * (volume - 1),
        "zero_gauge_eigenvalues_retained_in_regulated_formula": 3 * (volume + 3),
        "largest_gauge_eigenvalue": 16,
        "cases": cases,
    }
    target = Path(__file__).with_name("thin_path_scale_certificate.json")
    target.write_text(json.dumps(certificate, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(certificate, indent=2))


if __name__ == "__main__":
    main()

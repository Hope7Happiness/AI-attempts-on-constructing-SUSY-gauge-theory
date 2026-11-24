"""Exact rational checks of the positive-reference construction.

The analytic proof uses the actual complete repeated symbol. This finite
certificate checks the algebraic construction using a rational finite-support
square-root kernel on a complete periodic 2^4 lattice. It does not replace the
analytic locality theorem, approximate its Fourier integrals, or certify an
interacting renormalization trajectory. Every link and every color is kept.
Quaternions represent q0 I - i sum(q_a sigma_a); all arithmetic is rational.
"""

from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
import json
from pathlib import Path


ZERO = (0, 0, 0, 0)
SITES = tuple(product(range(2), repeat=4))
ONE = (F(1), F(0), F(0), F(0))
PLANES = tuple(combinations(range(4), 2))


def add(x, z):
    return tuple((a + b) % 2 for a, b in zip(x, z))


def shift(mu, amount=1):
    return tuple(amount if a == mu else 0 for a in range(4))


def conj(q):
    return (q[0], -q[1], -q[2], -q[3])


def multiply(q, r):
    return (
        q[0] * r[0] - sum(q[a] * r[a] for a in range(1, 4)),
        q[0] * r[1] + q[1] * r[0] + q[2] * r[3] - q[3] * r[2],
        q[0] * r[2] + q[2] * r[0] + q[3] * r[1] - q[1] * r[3],
        q[0] * r[3] + q[3] * r[0] + q[1] * r[2] - q[2] * r[1],
    )


def rotate(q, vector):
    r = multiply(multiply(q, (F(0), *vector)), conj(q))
    assert r[0] == 0
    return r[1:]


def dot(v, w):
    return sum(a * b for a, b in zip(v, w))


def scaled_sum(terms):
    out = [F(0)] * 3
    for coefficient, vector in terms:
        for a in range(3):
            out[a] += coefficient * vector[a]
    return tuple(out)


@lru_cache(None)
def path_word(z):
    first = next((a for a in z if a), 0)
    if first < 0:
        return tuple(-a for a in reversed(path_word(tuple(-a for a in z))))
    return tuple((mu + 1) * (1 if z[mu] > 0 else -1)
                 for mu in range(4) for _ in range(abs(z[mu])))


class CompleteGaugeField:
    def __init__(self, links):
        assert len(links) == 64
        assert all(sum(a * a for a in q) == 1 for q in links.values())
        self.links = links

    @lru_cache(None)
    def transport(self, x, z):
        current, q = x, ONE
        for step in path_word(z):
            mu = abs(step) - 1
            if step > 0:
                q = multiply(q, self.links[current, mu])
                current = add(current, shift(mu))
            else:
                current = add(current, shift(mu, -1))
                q = multiply(q, conj(self.links[current, mu]))
        assert current == add(x, z)
        return q

    @lru_cache(None)
    def plaquette(self, x, mu, nu):
        q = multiply(self.links[x, mu], self.links[add(x, shift(mu)), nu])
        q = multiply(q, conj(self.links[add(x, shift(nu)), mu]))
        return multiply(q, conj(self.links[x, nu]))

    def curvature(self, x, plane):
        return tuple(-2 * a for a in self.plaquette(x, *plane)[1:])


def convolved_coefficients(coefficients, constant):
    result = defaultdict(F)
    result[ZERO] = constant
    for y, a in coefficients.items():
        for z, b in coefficients.items():
            result[tuple(i + j for i, j in zip(y, z))] += a * b
    return dict(result)


def actions(field, coefficients, constant):
    kernel = convolved_coefficients(coefficients, constant)
    wilson = F(0)
    squared_correction = F(0)
    curvature_norm = F(0)
    square_sum = F(0)
    old_quadratic = F(0)
    for x in SITES:
        for plane in PLANES:
            w = field.plaquette(x, *plane)[0]
            f = field.curvature(x, plane)
            wilson += 4 * (1 - w)
            squared_correction += 2 * (1 - w) ** 2
            curvature_norm += dot(f, f) / 2
            lf = scaled_sum((a, rotate(field.transport(x, z),
                                      field.curvature(add(x, z), plane)))
                            for z, a in coefficients.items())
            square_sum += dot(lf, lf) / 2
            kf = scaled_sum((a, rotate(field.transport(x, z),
                                      field.curvature(add(x, z), plane)))
                            for z, a in kernel.items())
            old_quadratic += dot(f, kf) / 2
    positive = constant * curvature_norm + square_sum + squared_correction
    old = old_quadratic + squared_correction
    exact_remainder = square_sum + (1 - constant) * squared_correction
    assert positive - constant * wilson == exact_remainder
    assert positive >= constant * wilson >= 0
    return {"wilson": wilson, "positive": positive, "old": old,
            "positive_minus_lower_bound": exact_remainder,
            "positive_minus_old": positive - old}


def rotation(axis, cosine=F(3, 5), sine=F(4, 5)):
    return (cosine, *(sine if a == axis else F(0) for a in range(3)))


def exact_covariant_matrix(field, coefficients):
    result = [[F(0) for _ in range(48)] for _ in range(48)]
    position = {x: i for i, x in enumerate(SITES)}
    for x in SITES:
        for z, coefficient in coefficients.items():
            q = field.transport(x, z)
            for b in range(3):
                column = rotate(q, tuple(F(int(a == b)) for a in range(3)))
                for a in range(3):
                    result[3 * position[x] + a][3 * position[add(x, z)] + b] += coefficient * column[a]
    return result


def check_complete_flat_factorization(field, coefficients, constant):
    assert all(field.plaquette(x, *plane) == ONE for x in SITES for plane in PLANES)
    square_root = exact_covariant_matrix(field, coefficients)
    old = exact_covariant_matrix(field, convolved_coefficients(coefficients, constant))
    assert all(square_root[i][j] == square_root[j][i]
               for i in range(48) for j in range(48))
    for i in range(48):
        for j in range(48):
            squared = sum(square_root[k][i] * square_root[k][j] for k in range(48))
            assert old[i][j] == squared + (constant if i == j else 0)
    return 48 * 48


def main():
    identity = {(x, mu): ONE for x in SITES for mu in range(4)}
    center = dict(identity)
    center[ZERO, 0] = (-F(1), F(0), F(0), F(0))
    single = dict(identity)
    single[ZERO, 0] = rotation(0)
    curved = {(x, mu): rotation((sum(x) + mu) % 3)
              if (sum(x) + mu) % 2 else ONE for x in SITES for mu in range(4)}
    flat = {(x, mu): rotation(0) if mu % 2 == 0 else ONE
            for x in SITES for mu in range(4)}
    families = {"identity": identity, "center_link": center,
                "single_noncentral_link": single,
                "complete_noncommuting_field": curved,
                "flat_nontrivial_holonomy": flat}
    coefficients = {ZERO: F(1, 2)}
    for mu in range(4):
        coefficients[shift(mu)] = coefficients[shift(mu, -1)] = F(1, 16)
    constant = F(1, 8)
    results = {}
    initial_equalities = 0
    for label, links in families.items():
        field = CompleteGaugeField(links)
        record = actions(field, coefficients, constant)
        results[label] = {key: str(value) for key, value in record.items()}
        initial = actions(field, {ZERO: F(3, 4)}, F(7, 16))
        assert initial["positive"] == initial["wilson"] == initial["old"]
        initial_equalities += 1
    assert any(F(row["positive_minus_old"]) != 0 for row in results.values())

    gauge = {x: rotation(sum(x) % 3) for x in SITES}
    transformed = {(x, mu): multiply(multiply(gauge[x], q),
                                     conj(gauge[add(x, shift(mu))]))
                   for (x, mu), q in curved.items()}
    transformed_record = actions(CompleteGaugeField(transformed), coefficients, constant)
    assert all(str(value) == results["complete_noncommuting_field"][key]
               for key, value in transformed_record.items())

    flat_entries = sum(check_complete_flat_factorization(CompleteGaugeField(links),
                                                        coefficients, constant)
                       for links in (identity, flat))
    result = {
        "passed": True,
        "human_operator": "Li Botao",
        "ai_author": "GPT-6 Astra Pro, root research agent",
        "scope": "Exact rational full-field construction identities; uniform analytic theorem is a separate written proof.",
        "finite_reference_only": "The rational finite-support square-root symbol is a verification input, not a replacement for the actual repeated reference symbol.",
        "periods": [2, 2, 2, 2],
        "sites": 16,
        "complete_links": 64,
        "complete_real_link_coordinates": 192,
        "plaquettes": 96,
        "all_three_colors_retained": True,
        "all_path_windings_retained": True,
        "square_root_coefficients": {str(k): str(v) for k, v in coefficients.items()},
        "constant": str(constant),
        "field_results": results,
        "exact_initial_wilson_equalities": initial_equalities,
        "exact_gauge_covariance_fields": 1,
        "complete_flat_factorization_entries_checked": flat_entries,
        "curved_reference_difference_nonzero": True,
        "no_milestone_completion_claim": True,
    }
    target = Path(__file__).with_name("positive_reference_certificate.json")
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items()
                      if k not in ("square_root_coefficients", "field_results")}, indent=2))


if __name__ == "__main__":
    main()

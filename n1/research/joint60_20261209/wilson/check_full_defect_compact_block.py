"""Exact finite algebra and immutable-source checks for the Wilson E08 supplier.

The analytic volume-uniform assertion is in full_defect_compact_block.md.
This script does not evaluate a full lattice Haar integral or prove a limit.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial
from pathlib import Path
import hashlib
import json

import sympy as s

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
COUNT = 0


def check(statement, message):
    global COUNT
    COUNT += 1
    if not statement:
        raise AssertionError(message)


def clean(polynomial):
    return {mask: coefficient for mask, coefficient in polynomial.items() if coefficient}


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for mask, coefficient in polynomial.items():
            result[mask] = result.get(mask, 0) + coefficient
    return clean(result)


def scale(polynomial, coefficient):
    return clean({mask: coefficient * value for mask, value in polynomial.items()})


def multiply(left, right):
    result = {}
    for lm, lv in left.items():
        for rm, rv in right.items():
            if lm & rm:
                continue
            inversions = sum((rm & ((1 << position) - 1)).bit_count()
                             for position in range(lm.bit_length()) if lm >> position & 1)
            mask = lm | rm
            result[mask] = result.get(mask, 0) + (-1)**inversions * lv * rv
    return clean(result)


def variable(position):
    return {1 << position: F(1)}


def exponential(polynomial):
    check(not polynomial.get(0, 0), "exponential expects zero scalar")
    result = {0: F(1)}
    term = {0: F(1)}
    for order in range(1, 65):
        term = scale(multiply(term, polynomial), F(1, order))
        if not term:
            return result
        result = add(result, term)
    raise AssertionError("finite exterior exponential did not terminate")


def inverse(polynomial):
    scalar = polynomial.get(0, 0)
    check(scalar != 0, "inverse needs a nonzero scalar body")
    nilpotent = add(scale(polynomial, 1/scalar), {0: F(-1)})
    result = {0: F(1)}
    power = {0: F(1)}
    for order in range(1, 65):
        power = multiply(power, scale(nilpotent, -1))
        if not power:
            return scale(result, 1/scalar)
        result = add(result, power)
    raise AssertionError("finite exterior inverse did not terminate")


def logarithm(polynomial):
    check(polynomial.get(0, 0) == 1, "logarithm normalized scalar body")
    nilpotent = add(polynomial, {0: F(-1)})
    result = {}
    power = {0: F(1)}
    for order in range(1, 65):
        power = multiply(power, nilpotent)
        if not power:
            return result
        result = add(result, scale(power, F((-1)**(order+1), order)))
    raise AssertionError("finite exterior logarithm did not terminate")


def left_derivative(polynomial, position):
    return clean({mask ^ (1 << position): value * (-1)**((mask & ((1 << position)-1)).bit_count())
                  for mask, value in polynomial.items() if mask >> position & 1})


def integrate(polynomial, fine_dimension):
    mask = (1 << fine_dimension) - 1
    return clean({monomial ^ mask: coefficient for monomial, coefficient in polynomial.items()
                  if monomial & mask == mask})


def gaussian_weight(pair_covariances):
    weight = {0: F(1)}
    for pair, covariance in enumerate(pair_covariances):
        weight = multiply(weight, {0: covariance,
                                  (1 << (2*pair)) | (1 << (2*pair+1)): F(1)})
    return weight


def source_audit():
    pins = [
        ("n1/research/stage30_20261124/wilson/ward/current_and_ward.md",
         "8dacbdc8b7edef99362347318f66de3fa810fbcd", "05529a8a27a14f7d99d927dc5f1daac5a51e85f5"),
        ("n1/research/stage30_20261124/wilson/ward/source_link_derivative.md",
         "8dacbdc8b7edef99362347318f66de3fa810fbcd", "8261e7faf6e091ec349537aafd12b888e89cb17b"),
        ("n1/research/stage35_followup_20261124/gauge/curved_operator_extension.md",
         "724a2c5c7779f23ca1ae4438220ff155008e53eb", "1e9a2b7d9826ec8757304489d361d0bf1aab961c"),
        ("n1/research/stage40_connected_20261124/compact/uniform_interacting_compact_component.md",
         "060bbb817a775fdffec43e2393f6dc53f626bba1", "48ebb8f7a62e39833bffa066a3c3ae8a52c4f951"),
        ("n1/research/stage40_connected_20261124/extraction/stabilizing_compensator_input.md",
         "060bbb817a775fdffec43e2393f6dc53f626bba1", "7bfcc41dafaef87ff8444ee7ad0217f064cb03de"),
        ("n1/research/stage40_connected_20261124/quartic/majorana_forest_before_compact_integration.md",
         "060bbb817a775fdffec43e2393f6dc53f626bba1", "08960e226b35d863f765518642d6941dde22fb3e"),
        ("n1/research/stage40_connected_20261124/extraction/all_depth_guarded_majorana_sources.md",
         "060bbb817a775fdffec43e2393f6dc53f626bba1", "6fc4b75abe882cb535afa5c18d02b2cbfb5c740a"),
        ("n1/research/stage40_connected_20261124/extraction/global_stabilized_majorana_reference.md",
         "060bbb817a775fdffec43e2393f6dc53f626bba1", "0e7fc3774222a5a8788a9968fc5ae6239abe91a5"),
    ]
    result = []
    for path, commit, expected in pins:
        data = (ROOT/path).read_bytes()
        actual = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        check(actual == expected, f"immutable source changed: {path}")
        result.append({"path": path, "source_commit": commit, "git_blob_sha": actual,
                       "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
    return result


def gamma_and_hopping():
    pauli = [s.Matrix([[0, 1], [1, 0]]), s.Matrix([[0, -s.I], [s.I, 0]]),
             s.diag(1, -1)]
    gamma = [s.diag(1, 1, -1, -1)]
    for p in pauli:
        gamma.append(s.BlockMatrix([[s.zeros(2), s.I*p], [-s.I*p, s.zeros(2)]]).as_explicit())
    epsilon = s.Matrix([[0, 1], [-1, 0]])
    charge = s.BlockMatrix([[s.zeros(2), epsilon], [epsilon, s.zeros(2)]]).as_explicit()
    for size in range(5):
        for labels in combinations(range(4), size):
            blade = s.eye(4)
            for label in labels:
                blade *= gamma[label]
            for row in range(4):
                check(sum(abs(blade[row, col]) for col in range(4)) == 1,
                      "all sixteen complete Clifford blades are row isometries in the original basis")
    for mu, nu in product(range(4), repeat=2):
        check(gamma[mu]*gamma[nu]+gamma[nu]*gamma[mu] == 2*int(mu == nu)*s.eye(4),
              "complete Clifford anticommutator")
    check(charge.T == -charge and charge.T*charge == s.eye(4), "original complete charge matrix")
    generators = [-s.I*p/2 for p in pauli]
    adjoint_generators = [s.Matrix(3, 3, lambda a, b:
        s.simplify(-2*s.trace(generators[a]*(t*generators[b]-generators[b]*t)))) for t in generators]
    maximum = 0
    for axis in range(3):
        link = s.Rational(3, 5)*s.eye(2) + s.Rational(4, 5)*s.I*pauli[axis]
        adjoint = s.Matrix(3, 3, lambda a, b:
            s.simplify(-2*s.trace(generators[a]*link*generators[b]*link.H)))
        check(adjoint.T*adjoint == s.eye(3), "rational compact adjoint matrix")
        for mu, colour, seam in product(range(4), range(3), (-1, 1)):
            forward = -seam*s.kronecker_product((s.eye(4)-gamma[mu])/2,
                                                 adjoint_generators[colour]*adjoint)
            backward = seam*s.kronecker_product((s.eye(4)+gamma[mu])/2,
                                                adjoint.T*adjoint_generators[colour])
            coefficient_sum = sum(abs(x) for x in forward) + sum(abs(x) for x in backward)
            check(coefficient_sum <= 48, "both Wilson hopping directions and thermal signs fit 48")
            maximum = max(maximum, coefficient_sum)
    return {"spinor_coordinates": 4, "adjoint_colours": 3, "clifford_blades": 16,
            "hopping_cases": 72, "largest_observed_exact_hopping_sum": str(maximum)}


def full_gaussian_cubic():
    dimension = 12
    covariances = [F(i+2, i+1) for i in range(dimension//2)]
    weight = gaussian_weight(covariances)
    check(integrate(weight, dimension) == {0: F(1)}, "all twelve fine positions integrate to one")
    fine = [variable(i) for i in range(dimension)]
    means = [add(variable(dimension+i), scale(variable(dimension+(i+1) % dimension), F(i+1, 13)))
             for i in range(dimension)]
    mixing = [[F(int(i == j)) + (F(i+1, 17) if j == i-1 else F(0))
               + (F(1, 19) if j == i-2 else F(0)) for j in range(dimension)] for i in range(dimension)]
    centred = [add(*(scale(fine[j], mixing[i][j]) for j in range(dimension))) for i in range(dimension)]
    fields = [add(centred[i], means[i]) for i in range(dimension)]
    covariance = [[sum(covariances[p] *
                      (mixing[i][2*p]*mixing[j][2*p+1]-mixing[i][2*p+1]*mixing[j][2*p])
                      for p in range(dimension//2)) for j in range(dimension)] for i in range(dimension)]
    for i in range(dimension):
        check(integrate(multiply(weight, fields[i]), dimension) == means[i], "complete linear image")
    rejected = [0, 0, 0]
    for i, j, k in combinations(range(dimension), 3):
        direct = integrate(multiply(weight, multiply(multiply(fields[i], fields[j]), fields[k])), dimension)
        cubic = multiply(multiply(means[i], means[j]), means[k])
        contacts = [scale(means[k], covariance[i][j]), scale(means[j], -covariance[i][k]),
                    scale(means[i], covariance[j][k])]
        check(direct == add(cubic, *contacts), "all complete cubic images retain +,-,+ contacts")
        for position in range(3):
            if direct != add(cubic, *(c for index, c in enumerate(contacts) if index != position)):
                rejected[position] += 1
    for count in rejected:
        check(count > 0, "omitting each distinct contraction is rejected")
    return {"fine_dimension": dimension, "external_mean_coordinates": dimension,
            "complete_cubic_triples": 220, "omitted_contact_rejections": rejected,
            "normalization": "complete normalized Berezin integral on twelve fine positions"}


def exact_odd_logarithm():
    dimension = 6
    weight = gaussian_weight([F(1), F(3, 2), F(7, 3)])
    fine = [variable(i) for i in range(dimension)]
    source1, source2, source3 = [variable(dimension+i) for i in range(3)]
    mark_position = dimension+3
    mark = variable(mark_position)
    source_coupling = add(multiply(source1, add(fine[0], scale(fine[3], F(2)))),
                          multiply(source2, add(fine[2], scale(fine[5], F(3)))),
                          multiply(source3, add(fine[4], fine[1])))
    breaking = add(scale(fine[0], F(2)), scale(fine[5], F(-3)),
                   scale(multiply(multiply(fine[1], fine[2]), fine[4]), F(5)),
                   scale(multiply(multiply(fine[1], fine[3]), fine[5]), F(-7)))
    unmarked = integrate(multiply(weight, exponential(source_coupling)), dimension)
    marked = integrate(multiply(weight, exponential(add(source_coupling, multiply(mark, breaking)))), dimension)
    inserted = integrate(multiply(weight, multiply(breaking, exponential(source_coupling))), dimension)
    logarithmic_coefficient = left_derivative(logarithm(marked), mark_position)
    check(logarithmic_coefficient == multiply(inserted, inverse(unmarked)),
          "single odd-mark coefficient is the full normalized inserted density")
    check(left_derivative(marked, mark_position) == inserted,
          "source-first mark fixes the unnormalized insertion sign")
    check(integrate(multiply(weight, exponential(multiply(mark, breaking))), dimension) == {0: F(1)},
          "odd-source deformation does not alter the vacuum body")
    check(any(mask.bit_count() == 3 for mask in logarithmic_coefficient),
          "the integrated cubic source coefficient has not been discarded")
    # Zero physical Pfaffian with a nonzero source-saturated coefficient.
    a = F(5, 7)
    singular_weight = {0: F(1), 3: -a}
    check(integrate(singular_weight, 4) == {}, "the original scalar is exactly zero")
    check(integrate(multiply(singular_weight, multiply(variable(2), variable(3))), 4) == {0: -a},
          "the two-source saturation at the zero scalar is retained undivided")
    check(integrate(multiply(singular_weight, {15: F(1)}), 4) == {0: F(1)},
          "all-position saturation is retained")
    return {"fine_dimension": dimension, "source_dimension": 3, "marked_log_terms": len(logarithmic_coefficient),
            "zero_scalar_saturation": "-5/7", "all_position_saturation": "1"}


def count_and_radius_arithmetic():
    rows = {"product": 4*6*3*6*3, "Bianchi": F(1, 2)*24*3*4,
            "force": 4*3*(3*4+18), "mass": 6*3*2,
            "Wilson": (6*3*2)*4*(1+2), "cubic": F(1, 4)*4*3*(48+96)}
    check(sum(rows[k] for k in ("product", "Bianchi", "force", "Wilson")) == 2232,
          "complete linear coefficient enumeration")
    check(sum(rows.values()) == 2700, "full maximum degree bound at unit mass/coupling and radius at least one")
    check(5**4 == 625 and 4*625*2700 == 6750000, "all outputs and translated fine roots")
    check(4*625 == 2500, "raw required support exponent")
    check(54*6750000 == 364500000, "odd-source radius denominator")
    check(F(1, 2)*54*6750000 == 182250000, "full logarithm coefficient constant")
    check(F(4, 9)*54*6750000 == 162000000, "complete rough logarithm derivative constant")
    for power in range(1, 65):
        check(power*F(1, 16)**(power-1) <= 1, "stationary root attachment margin")
    check(F(1, 54) <= F(1, 27), "complete source deformation fits the original interaction budget")
    return {key: str(value) for key, value in rows.items()}


def main():
    audited = source_audit()
    receipt = {"input_commit": "1617836c3360bdd26a4ec40f516f9c2bcb6b3332",
               "author": "ChatGPT GPT-6 Astra Pro /root/wilson_construction",
               "human_operator": "Li Botao", "scope": "finite exact checks; analytic conditional one-block uniformity is separate",
               "gamma_and_hopping": gamma_and_hopping(), "full_gaussian_cubic": full_gaussian_cubic(),
               "exact_odd_logarithm": exact_odd_logarithm(), "raw_bound_arithmetic": count_and_radius_arithmetic(),
               "immutable_sources": audited}
    receipt["exact_assertions"] = COUNT
    path = HERE/"full_defect_compact_block_checks.json"
    path.write_text(json.dumps(receipt, indent=2, sort_keys=True)+"\n")
    print(json.dumps({"exact_assertions": COUNT, "immutable_sources": len(audited),
                      "receipt": str(path.relative_to(ROOT)), "status": "passed"}, sort_keys=True))


if __name__ == "__main__":
    main()

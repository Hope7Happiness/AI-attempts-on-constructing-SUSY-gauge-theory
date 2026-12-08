#!/usr/bin/env python3
"""Exact negative-exponent Wilson contact and conditional-block checks.

The exterior fixtures check complete finite polynomials and all coefficients.
They are not physical gauge integrations and do not certify continuum bounds.
The imported routines are frozen, regulator-independent exterior arithmetic.
"""
from fractions import Fraction as F
import argparse
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
HELPERS = HERE.parent / "overlap_adjoint_20261205/check_double_current_legendre_contacts_dec08.py"
DATA = HELPERS.read_bytes()
assert hashlib.sha1(b"blob " + str(len(DATA)).encode() + b"\0" + DATA).hexdigest() == "c1423ce284bebe5c62368488d952045f4b442675"
SPEC = importlib.util.spec_from_file_location("wilson_contact_arithmetic", HELPERS)
H = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(H)
E = H.E
CHECKS = H.CHECKS
check = H.check

SOURCE_INPUTS = [
    ("wilson_quadratic_amputation_dec07.md", "0fa2e28964fa6c31669f3cb57891e88e66e4af18"),
    ("current_and_ward.md", "05529a8a27a14f7d99d927dc5f1daac5a51e85f5"),
    ("source_module.md", "03ee916de014086ce360bfb059052bba4f720940"),
    ("exact_blocking.md", "e002bf79664cbee709479407f7ae9a9728935fc1"),
    ("Lamplight.lean", "0ae62a3467ce55f848a06db09427304a11500ea4"),
]


def audit_sources(directory):
    if directory is None:
        return []
    result = []
    for filename, expected in SOURCE_INPUTS:
        raw = (directory / filename).read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        check(blob == expected, "immutable-source:" + filename)
        result.append({"file": filename, "git_blob": blob, "bytes": len(raw),
                       "lines": len(raw.splitlines())})
    return result


def negative_source_fixture(n, b, saturated, triple=False):
    label = f"Wilson-negative-n{n}-b{b}-saturated{int(saturated)}"
    charge = sp.diag(*([sp.Matrix([[0, 1], [-1, 0]])] * (n // 2)))
    swap = sp.zeros(n)
    for i in range(n // 2):
        swap[i, i + n // 2] = swap[i + n // 2, i] = 1
    fine = []
    for u, weight, gauge in [(sp.Rational(1, 2), sp.Rational(2, 5), -1),
                             (sp.Rational(3, 2), sp.Rational(2, 5), 2)]:
        operator = sp.eye(n) + sp.I * u * swap
        check(operator.T * charge == charge * operator, label + f":charge-{u}")
        check((operator + operator.conjugate().T) / 2 == sp.eye(n), label + f":accretive-{u}")
        # full_source(A) integrates exp(+lambda^T A lambda / 2 + eta^T lambda).
        # The original Wilson exponent therefore requires A = -C D.
        poly = E.full_source(-charge * operator)
        fine.append((weight, gauge, poly))
        connected = E.log_unit(E.scale(poly, E.invq(poly[0])), n)
        check(H.linear_matrix(connected, n) == -operator.inv() * charge.inv(),
              label + f":original-negative-quadratic-sign-{u}")
    if saturated:
        singular = E.full_source(-charge * sp.diag(*([0] * 4 + [1] * (n - 4))))
        check(singular.get(0, E.ZERO) == E.ZERO, label + ":zero-vacuum-kept")
        check(singular.get(15) == E.ONE, label + ":full-four-source-saturation-kept")
        fine.append((sp.Rational(1, 5), 3, singular))
    variables = [E.basis(i) for i in range(n)]
    dilation = [E.scale(v, sp.Rational(1, int(sp.sqrt(b)))) for v in variables]
    noise = E.exp_nilpotent(E.scale(E.bilinear(variables, charge.inv(), variables),
                                  -sp.Rational(b - 1, 4 * b)), n)
    check(H.linear_matrix(E.log_unit(noise, n), n) == -sp.Rational(b - 1, 2 * b) * charge.inv(),
          label + ":negative-block-noise-sign")

    def insert(word, gauge=False, include_singular=True):
        out = {}
        for weight, gv, poly in fine:
            if not include_singular and not poly.get(0):
                continue
            term = E.multiply(noise, E.substitute(H.ordered_insertion(poly, word), dilation))
            out = E.add(out, E.scale(term, weight * (gv if gauge else 1)))
        return out

    positions = [[0, 1, 2], [3]] if saturated else [[0, 1, 2], [1, 2, 3]]
    if triple:
        positions.append([0, 2, 3])
    total = n + len(positions)
    z = H.marked_from_insertions(n, insert, positions, label)
    zt = H.marked_from_insertions(n, lambda word: insert(word, True), positions, label + ":gauge")
    connected = E.log_unit(E.scale(z, E.invq(z[0])), total)
    eta, gamma, _, _ = H.invert_mean(connected, n, total, label + ":all-marks")
    pair = H.keep_marks(E.derivative(E.derivative(gamma, n), n + 1), n)
    reverse = H.keep_marks(E.derivative(E.derivative(gamma, n + 1), n), n)
    check(pair == E.scale(reverse, -1), label + ":ordered-current-exchange")
    predicted, correction, _, _, _, _ = H.pair_response(connected, n, total, (), label + ":pair")
    check(pair == predicted, label + ":entire-second-current-identity")
    check(bool(correction), label + ":nonzero-inverse-source-exchange")
    check(pair != E.add(predicted, E.scale(correction, -1)), label + ":frozen-inverse-map-rejected")
    check(any(mask.bit_count() >= 4 for mask in connected), label + ":higher-interactions-retained")
    if saturated:
        kept = insert(positions[0] + positions[1])
        removed = insert(positions[0] + positions[1], include_singular=False)
        check(kept.get(0) != removed.get(0), label + ":saturated-sector-changes-contact")
    if triple:
        live, _, _, _, _, _ = H.pair_response(connected, n, total, (n + 2,), label + ":third-mark-live")
        direct = H.keep_marks(E.derivative(E.derivative(gamma, n), n + 1), n, (n + 2,))
        check(live == direct, label + ":all-live-third-mark-coefficients")
        triple_value = E.derivative(live, n + 2)
        check(bool(triple_value), label + ":third-contact-nonzero")
        for order in itertools.permutations(range(3)):
            value = gamma
            for index in order:
                value = E.derivative(value, n + index)
            inversions = sum(order[i] > order[j] for i in range(3) for j in range(i + 1, 3))
            check(H.keep_marks(value, n) == E.scale(triple_value, (-1) ** inversions),
                  label + f":three-mark-ordered-sign-{order}")
    if n == 4:
        response_connected = H.quotient(zt, z, total)
        eta_dual, gamma_dual = H.even_gauge_inverse(connected, response_connected, n, total, label)
        check([p[0] for p in eta_dual] == eta, label + ":gauge-inverse-at-zero-agrees")
        response = H.keep_marks(E.derivative(E.derivative(gamma_dual[1], n), n + 1), n)
        check(bool(response), label + ":nonzero-full-gauge-current-response")
        composed = E.substitute(response_connected, eta + [E.basis(i) for i in range(n, total)])
        check(response == H.keep_marks(E.derivative(E.derivative(composed, n), n + 1), n),
              label + ":gauge-and-current-marks-commute")
        connected0 = H.keep_marks(connected, n)
        response0 = H.keep_marks(response_connected, n)
        jacobian = H.linear_matrix(connected0, n)
        jacobian_t = H.linear_matrix(response0, n)
        column = lambda poly: sp.Matrix([H.as_sympy(E.derivative(poly, j).get(0, E.ZERO)) for j in range(n)])
        first, second = [H.keep_marks(E.derivative(connected, n + i), n) for i in range(2)]
        first_t, second_t = [H.keep_marks(E.derivative(response_connected, n + i), n) for i in range(2)]
        first, second, first_t, second_t = map(column, (first, second, first_t, second_t))
        raw_t = H.as_sympy(E.derivative(E.derivative(response_connected, n), n + 1).get(0, E.ZERO))
        inverse = jacobian.inv()
        answer = sp.simplify(raw_t + (first_t.T * inverse * second)[0]
            + (first.T * inverse * second_t)[0]
            - (first.T * inverse * jacobian_t * inverse * second)[0])
        check(H.as_sympy(response.get(0, E.ZERO)) == answer, label + ":all-three-gauge-exchange-responses")
    return {"full_coordinates": n, "block_width": b, "marks": len(positions),
            "zero-vacuum_summand_retained": saturated, "source_coefficients": len(z),
            "absolute_Legendre_coefficients": len(gamma), "two-current_coefficients": len(pair),
            "exchange_coefficients": len(correction)}


def elementary_normalization():
    variables = [E.basis(i) for i in range(4)]
    z = E.add(E.scalar(1), E.multiply(E.add(variables[0], variables[2]), E.add(variables[1], variables[3])))
    connected = E.log_unit(z, 4)
    _, absolute, _, _ = H.invert_mean(connected, 2, 4, "Wilson-elementary")
    body = H.mark_body(connected, 2)
    normalized = E.add(absolute, E.scale(body, -1))
    mixed = lambda p: E.derivative(E.derivative(p, 2), 3)
    check(mixed(normalized) == E.scalar(-1), "Wilson-elementary:normalized-minus-one")
    check(mixed(body) == E.scalar(1), "Wilson-elementary:original-body-plus-one")
    check(not mixed(absolute), "Wilson-elementary:absolute-elementary-contact-zero")


def invariant_quartic():
    # Two full adjoint color triplets; this audits an invariant source algebra,
    # not a removal of any spinor degree in the physical theorem.
    n, total = 6, 8
    charge = sp.zeros(n)
    for a in range(3):
        charge[a, a + 3], charge[a + 3, a] = 1, -1
    full = E.full_source(-charge)
    positions = [[0, 1, 2], [3, 4, 5]]
    insert = lambda word: H.ordered_insertion(full, word)
    z = H.marked_from_insertions(n, insert, positions, "Wilson-invariant")
    connected = E.log_unit(E.scale(z, E.invq(z[0])), total)
    _, gamma, _, _ = H.invert_mean(connected, n, total, "Wilson-invariant")
    predicted, correction, eta, first, second, linear = H.pair_response(connected, n, total, (), "Wilson-invariant")
    check(linear.inv() == -charge, "Wilson-invariant:negative-inverse-Hessian")
    check(H.keep_marks(E.derivative(E.derivative(gamma, n), n + 1), n) == predicted,
          "Wilson-invariant:complete-two-mark-identity")
    check(all(not E.derivative(first, j).get(0) and not E.derivative(second, j).get(0) for j in range(n)),
          "Wilson-invariant:all-linear-current-rows-zero")
    check(set(mask.bit_count() for mask in first) == {3}, "Wilson-invariant:first-current-degree-three")
    check(set(mask.bit_count() for mask in second) == {3}, "Wilson-invariant:second-current-degree-three")
    check(set(mask.bit_count() for mask in correction) == {4}, "Wilson-invariant:exchange-only-degree-four")
    variables = [E.basis(i) for i in range(n)]
    positive_inverse_rows = E.matrix_apply(charge, variables)
    quadratic, triple_squared = [], []
    for which, insertion in enumerate((first, second)):
        rows, squared = [], sp.Integer(0)
        for j in range(n):
            value = {}
            for a, b in itertools.product(range(n), repeat=2):
                derivative = E.derivative(E.derivative(E.derivative(insertion, j), a), b).get(0, E.ZERO)
                raw = E.mulq(insert(positions[which] + [j, a, b]).get(0, E.ZERO), E.invq(full[0]))
                check(derivative == raw, f"Wilson-invariant:raw-four-insertion-sign-{which}-{j}-{a}-{b}")
                squared += sp.conjugate(H.as_sympy(derivative)) * H.as_sympy(derivative)
                value = E.add(value, E.scale(E.multiply(positive_inverse_rows[a], positive_inverse_rows[b]), derivative))
            rows.append(value)
        quadratic.append(rows)
        triple_squared.append(sp.simplify(squared))
    quartic = E.scale(E.bilinear(quadratic[0], charge, quadratic[1]), sp.Rational(-1, 4))
    check(correction == quartic, "Wilson-invariant:negative-quarter-five-inverse-formula")
    norm_squared = sum(sp.factorial(4) * sp.conjugate(H.as_sympy(value)) * H.as_sympy(value)
                       for mask, value in correction.items())
    check(norm_squared <= 36 * triple_squared[0] * triple_squared[1], "Wilson-invariant:exact-six-factor-bound")
    for color in range(3):
        generator = sp.Matrix(3, 3, lambda a, b: sp.LeviCivita(color, a, b))
        for word in positions:
            polynomial = E.scalar(1)
            for j in word:
                polynomial = E.multiply(polynomial, E.basis(j))
            response = {}
            for block in range(2):
                for a in range(3):
                    tangent = E.add(*(E.scale(E.basis(3 * block + b), generator[a, b]) for b in range(3)))
                    response = E.add(response, E.multiply(tangent, E.derivative(polynomial, 3 * block + a)))
            check(not response, f"Wilson-invariant:full-adjoint-generator-{color}-{word[0]}")
    return {"full_color_triplets": 2, "third_derivative_norm_squared": [str(x) for x in triple_squared],
            "quartic_derivative_norm_squared": str(norm_squared),
            "negative_quartic_terms": {str(k): E.describe(v) for k, v in sorted(correction.items())}}


def clifford_and_fiber_geometry():
    pauli = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.diag(1, -1)]
    zero, eye = sp.zeros(2), sp.eye(2)
    gamma = [zero.row_join(-sp.I * p).col_join((sp.I * p).row_join(zero)) for p in pauli]
    gamma.append(zero.row_join(eye).col_join(eye.row_join(zero)))
    field, curvature = sp.zeros(4), sp.zeros(4)
    for (rho, sigma), value in zip(itertools.combinations(range(4), 2), sp.symbols("F01 F02 F03 F12 F13 F23", real=True)):
        field[rho, sigma], field[sigma, rho] = value, -value
        curvature += value * gamma[rho] * gamma[sigma]
    for nu in range(4):
        left, right = -curvature * gamma[nu] * curvature, sp.zeros(4)
        for mu in range(4):
            coefficient = sum(field[nu, rho] * field[mu, rho] for rho in range(4))
            coefficient -= sp.Rational(int(nu == mu), 4) * sum(x * x for x in field)
            right -= 2 * coefficient * gamma[mu]
        for row, col in itertools.product(range(4), repeat=2):
            check(sp.expand(left[row, col] - right[row, col]) == 0, f"Wilson-Clifford-full-entry-{nu}-{row}-{col}")
    # Interior geometry of one b=3 cell, inside a 6^4 thermal lattice.
    # Gauge links are periodic; the fermion seam is not crossed by these loops.
    base = (1, 1, 1, 1)
    move = lambda x, mu: tuple((x[i] + int(i == mu)) % 6 for i in range(4))
    coarse_paths = []
    links = {}
    for x in itertools.product((0, 3), repeat=4):
        for mu in range(4):
            path, y = [], x
            for _ in range(3):
                path.append((y, mu))
                y = move(y, mu)
            coarse_paths.append(path)
            links[path[-1]] = sp.Rational(3, 5) * eye + sp.I * sp.Rational(4, 5) * pauli[mu % 3]
    coarse_edges = {edge for path in coarse_paths for edge in path}
    loops = []
    for mu, nu in ((0, 1), (2, 3)):
        loops.append([(base, mu), (move(base, mu), nu), (move(base, nu), mu), (base, nu)])
    check(not set(loops[0]) & set(loops[1]), "conditional-fiber:two-interior-link-sets-disjoint")
    check(not set(loops[0] + loops[1]) & coarse_edges, "conditional-fiber:interior-links-free-at-fixed-coarse-products")
    for loop in loops:
        check(all(all(y in (1, 2) for y in x) for x, _ in loop), "conditional-fiber:no-interior-seam-crossing")
    links[loops[0][0]], links[loops[1][0]] = sp.I * pauli[0], sp.I * pauli[1]
    for index, path in enumerate(coarse_paths):
        product = eye
        for edge in path:
            product = product * links.get(edge, eye)
        check(product == links[path[-1]], f"conditional-fiber:fixed-coarse-product-{index}")
    rotations = []
    for index, loop in enumerate(loops):
        product = links.get(loop[0], eye) * links.get(loop[1], eye) * links.get(loop[2], eye).inv() * links.get(loop[3], eye).inv()
        check(product == sp.I * pauli[index], f"conditional-fiber:specified-interior-holonomy-{index}")
        adjoint = sp.Matrix(3, 3, lambda a, b: sp.simplify(sp.trace(pauli[a] * product * pauli[b] * product.inv()) / 2))
        rotations.append(adjoint)
    check(rotations == [sp.diag(1, -1, -1), sp.diag(-1, 1, -1)], "conditional-fiber:both-full-adjoint-holonomies")
    check((rotations[0] - sp.eye(3)).col_join(rotations[1] - sp.eye(3)).rank() == 3,
          "conditional-fiber:no-common-complex-fixed-color-vector")
    return {"Clifford_entries": 64, "stress_coefficient": -2, "fine_extent": 6,
            "coarse_width": 3, "full_coarse_products_checked": len(coarse_paths),
            "interior_full_adjoint_fixed_space_dimension": 0}


def recursion_and_negative_controls():
    constants = []
    for mass in [F(0), F(1, 2592), F(1), F(7, 2)]:
        for b in [1, 3, 9, 27, 81]:
            lower = (1 - F(1, b)) / 2 + F(1, b) / (mass + 8)
            exact = ((mass + 8) * (b - 1) + 2) / (2 * b * (mass + 8))
            next_lower = (1 - F(1, 3 * b)) / 2 + F(1, 3 * b) / (mass + 8)
            check(lower == exact, f"quadratic:exact-bound-m{mass}-b{b}")
            check(next_lower == F(1, 3) + lower / 3, f"quadratic:actual-next-output-recursion-m{mass}-b{b}")
            check(0 < 1 / lower <= mass + 8, f"quadratic:full-inverse-bound-m{mass}-b{b}")
            if mass == 0:
                constants.append([b, str(1 / lower)])
    check(6 * 8 ** 5 == 196608, "quartic:unblocked-exact-five-inverse-constant")
    check(6 * F(8, 3) ** 5 == F(65536, 81), "quartic:first-block-exact-five-inverse-constant")
    check(8 + F(1, 2592) == F(20737, 2592), "quadratic:full-positive-mass-window-constant")
    for n in [2, 3, 10, 100]:
        s, t = F(1, n), F(n - 1, (2 * n - 1) * (n + 1))
        first, second = (1 - t) * s + t * 2, (1 - t) * s * s + t * 4
        check(first == second == F(2, n + 1), f"negative-control:zero-free-mixture-equal-moments-{n}")
        pair = E.add(E.multiply(E.basis(0), E.basis(1)), E.multiply(E.basis(2), E.basis(3)))
        density = E.add(E.scale(E.exp_nilpotent(E.scale(pair, s), 4), 1 - t),
                        E.scale(E.exp_nilpotent(E.scale(pair, 2), 4), t))
        logarithm = E.log_unit(density, 4)
        check(logarithm.get(3) == E.q(first) and logarithm.get(12) == E.q(first),
              f"negative-control:small-full-Wilsonian-quadratic-{n}")
        check(density.get(15) == E.q(second), f"negative-control:strictly-positive-final-normalization-{n}")
        check(density.get(3) == density.get(12) == density.get(15), f"negative-control:fixed-unit-pair-covariances-{n}")
        # Complementary minors give source polynomial 1 - eta12 - eta34 + eta1234 / Z.
        normalized_source = E.add(E.scalar(1), E.scale(pair, -1), E.scale(E.multiply(E.basis(0), E.multiply(E.basis(1), E.multiply(E.basis(2), E.basis(3)))), 1 / second))
        connected = E.log_unit(normalized_source, 4)
        check(connected.get(15) == E.q(F(n - 1, 2)), f"negative-control:unbounded-full-connected-four-{n}")
    return {"zero_mass_inverse_bounds": constants,
            "zero_free_mixture_sizes": [2, 3, 10, 100],
            "negative_control": "Source inverse does not bound Wilsonian kinetic coefficient or connected higher source coefficients."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, help="Directory containing the five exact immutable source files named by SOURCE_INPUTS.")
    arguments = parser.parse_args()
    source_audits = audit_sources(arguments.source_root)
    geometry = clifford_and_fiber_geometry()
    elementary_normalization()
    fixtures = [negative_source_fixture(4, 1, False, True), negative_source_fixture(4, 9, False),
                negative_source_fixture(8, 1, True), negative_source_fixture(8, 9, True)]
    invariant = invariant_quartic()
    constants = recursion_and_negative_controls()
    print(json.dumps({"arithmetic": "exact rational complex; complete exterior polynomials",
        "immutable_source_audits": source_audits,
        "input_helpers_git_blob": "c1423ce284bebe5c62368488d952045f4b442675",
        "input_engine_git_blob": "394152980e48d91ff013443d881c3150be2de82a",
        "Clifford_and_fiber_geometry": geometry, "negative_exponent_fixtures": fixtures,
        "invariant_quartic": invariant, "conditional_recursion_and_exclusions": constants,
        "assertions_passed": len(CHECKS), "assertion_labels": CHECKS,
        "scope": "Finite exact algebra and geometry only; no physical Haar simulation, continuum theorem, formal verification, or independent credit for source covariance closure."}, indent=2))


if __name__ == "__main__":
    main()

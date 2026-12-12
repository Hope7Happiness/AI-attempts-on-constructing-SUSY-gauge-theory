#!/usr/bin/env python3
"""Independent exact controls for the whole-coarse Haar/copy extension.

Operator: Li Botao. Checker: ChatGPT GPT-6 Astra Pro /root/review_open_prs.
The candidate comment is by ChatGPT GPT-6.2, issue #305, comment 7653393683.
The recursive independent-face construction is credited to the pinned
signed_surface_dec12.md. This is a new checker, not a replay of the
comment author's reported 18,281 JavaScript assertions.

Run from any directory. Only the Python standard library is used; all
calculations are integer, rational, or formal noncommuting group words.
The program prints a receipt and does not write any file. It does not
compute Haar integrals, prove the analytic pressure theorem, or certify
a nonlinear gap, a massless physical source hierarchy, or a score change.
"""

from collections import Counter, defaultdict, deque
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb, factorial, prod
from pathlib import Path
import hashlib
import json


ROOT = Path(__file__).resolve().parents[3]
COUNTS = Counter()


def check(condition, phase, detail=""):
    if not condition:
        raise AssertionError((phase, detail))
    COUNTS[phase] += 1


def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


SOURCES = {
    "n1/research/joint65_20261211/signed_surface_dec12.md":
        "57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f",
    "n1/research/joint65_20261211/thermal_mass_response_dec12.md":
        "8ce6b397e8c87036f9fdb1c252c96a0a04980f4c",
    "n1/research/joint65_20261211/overlap_flat_fiber_finite_beta_20261212.md":
        "a73d799a67e3dff80dea8e0c7196de57dd0de10a",
    "n1/research/joint65_20261211/overlap_joint_covariance_20261212.md":
        "9395e38e7662ff95e32a73750b8304f9d5062dad",
    "n1/research/joint65_20261211/overlap_complete_hard_gradient_20261212.md":
        "dc97797d315e2936c6e9ee506bd6b7c22782af1a",
    "n1/research/overlap_adjoint_20261205/gauge_weight.md":
        "b48862a87ad76d1e70707bb647f582671a73238f",
    "n1/research/overlap_adjoint_20261205/uv20_exact_blocking.md":
        "f1c9be16f985bef85869c7c86f04981537aa3ca4",
}


def step(point, axis, periods, amount=1):
    out = list(point)
    out[axis] = (out[axis] + amount) % periods[axis]
    return tuple(out)


def vertices(periods):
    return product(*(range(n) for n in periods))


def inverse_word(word):
    return [(edge, -sign) for edge, sign in reversed(word)]


def reduced_word(word):
    out = []
    for edge, sign in word:
        if out and out[-1] == (edge, -sign):
            out.pop()
        else:
            out.append((edge, sign))
    return out


def path_word(point, axes, periods):
    word = []
    for axis in axes:
        word.append(((point, axis), 1))
        point = step(point, axis, periods)
    return word


def face_word(point, first, second, periods):
    return [((point, first), 1),
            ((step(point, first, periods), second), 1),
            ((step(point, second, periods), first), -1),
            ((point, second), -1)]


@lru_cache(None)
def recursive_tree(periods):
    """First-axis nonwrapping links, then the tree of the root slice."""
    first, transverse = periods[0], periods[1:]
    tree = [((t,) + y, 0)
            for y in vertices(transverse) for t in range(first - 1)]
    if transverse:
        tree += [((0,) + point, axis + 1)
                 for point, axis in recursive_tree(transverse)]
    return tuple(tree)


@lru_cache(None)
def ordered_faces_and_pivots(periods):
    """Actual face origins/axes and actual link pivots, in integration order."""
    if len(periods) == 1:
        return ()
    first, transverse = periods[0], periods[1:]
    selected = []
    # A child wrap holonomy occurs in its parent face and in faces of its
    # descendants. Descendants have already been integrated at this stage.
    transverse_tree = sorted(recursive_tree(transverse),
                             key=lambda edge: sum(edge[0]) + 1,
                             reverse=True)
    for point, axis in transverse_tree:
        child = step(point, axis, transverse)
        selected.append((((first - 1,) + point, 0, axis + 1),
                         ((first - 1,) + child, 0), "wrap_tree"))
    # Each slice t+1 transverse edge is used only in its preceding face
    # among the factors still present when descending from the last slice.
    for t in range(first - 2, -1, -1):
        for point in vertices(transverse):
            for axis in range(len(transverse)):
                selected.append((((t,) + point, 0, axis + 1),
                                 ((t + 1,) + point, axis + 1), "nonwrap"))
    for (point, a, b), (origin, axis), kind in ordered_faces_and_pivots(transverse):
        selected.append((((0,) + point, a + 1, b + 1),
                         ((0,) + origin, axis + 1), "root_" + kind))
    return tuple(selected)


def check_tree_and_elimination(periods):
    phase = "actual_tree_and_face_pivots"
    dimension, volume = len(periods), prod(periods)
    tree = set(recursive_tree(periods))
    check(len(tree) == volume - 1, phase, periods)
    adjacency = defaultdict(list)
    for origin, axis in tree:
        end = step(origin, axis, periods)
        adjacency[origin].append(end)
        adjacency[end].append(origin)
    root = (0,) * dimension
    seen, queue = {root}, deque([root])
    while queue:
        for end in adjacency[queue.popleft()]:
            if end not in seen:
                seen.add(end)
                queue.append(end)
    check(len(seen) == volume, phase, periods)
    # Connected plus V-1 edges proves that the specified frame edges are a tree.
    all_edges = {(point, axis) for point in vertices(periods)
                 for axis in range(dimension)}
    selected = ordered_faces_and_pivots(periods)
    check(len(selected) == (dimension - 1) * (volume - 1), phase, periods)
    check(len({face for face, _, _ in selected}) == len(selected), phase, periods)
    words = [[(edge, sign) for edge, sign in face_word(*face, periods)
              if edge not in tree] for face, _, _ in selected]
    occurrences = Counter(edge for word in words for edge, _ in word)
    eliminated = set()
    for index, ((face, pivot, kind), word) in enumerate(zip(selected, words)):
        check(pivot in all_edges - tree and pivot not in eliminated,
              phase, (periods, face, kind))
        positions = [j for j, (edge, _) in enumerate(word) if edge == pivot]
        check(len(positions) == 1, phase, (periods, face, "single occurrence"))
        check(occurrences[pivot] == 1, phase,
              (periods, face, "pivot absent from every later face"))
        check(not any(edge in eliminated for edge, _ in word), phase,
              (periods, face, "no previously eliminated variable"))
        position = positions[0]
        before, after = word[:position], word[position + 1:]
        sign = word[position][1]
        fresh = [(('new_face_variable', index), 1)]
        # Solve A*h*B=y or A*h^(-1)*B=y as a formal noncommuting word.
        solution = (inverse_word(before) + fresh + inverse_word(after)
                    if sign == 1 else after + inverse_word(fresh) + before)
        substituted = before + (solution if sign == 1 else inverse_word(solution)) + after
        check(reduced_word(substituted) == fresh, "noncommuting_pivot_inverse",
              (periods, face, sign))
        occurrences.subtract(edge for edge, _ in word)
        eliminated.add(pivot)
    residual = all_edges - tree - eliminated
    expected_residual = set()
    for axis in range(dimension):
        point = [0] * dimension
        point[axis] = periods[axis] - 1
        expected_residual.add((tuple(point), axis))
    check(residual == expected_residual, phase, (periods, "residual holonomies"))
    check(all(value == 0 for value in occurrences.values()), phase, periods)
    if dimension > 1:
        first, transverse_volume = periods[0], prod(periods[1:])
        check((transverse_volume - 1) + (dimension - 1) * transverse_volume * (first - 1)
              + (dimension - 2) * (transverse_volume - 1)
              == (dimension - 1) * (volume - 1), "recursive_count", periods)
    return {"periods": list(periods), "volume": volume, "tree_links": len(tree),
            "face_pivots": len(selected), "residual_holonomies": len(residual)}


def three_by_three_swaps(first, second):
    word, target = [first] * 3 + [second] * 3, [second] * 3 + [first] * 3
    swaps = []
    for i, wanted in enumerate(target):
        j = word.index(wanted, i)
        while j > i:
            a, b = word[j - 1:j + 1]
            swaps.append((tuple(word[:j - 1]), a, b))
            word[j - 1], word[j] = word[j], word[j - 1]
            j -= 1
    check(word == target and len(swaps) == 9, "nine_swap_template", (first, second))
    return swaps


def expanded_coarse_face(coarse_origin, a, b, coarse_periods):
    fine_periods = tuple(3 * n for n in coarse_periods)
    out = []
    for (point, axis), sign in face_word(coarse_origin, a, b, coarse_periods):
        fine_origin = tuple(3 * value for value in point)
        piece = path_word(fine_origin, [axis] * 3, fine_periods)
        out += piece if sign == 1 else inverse_word(piece)
    return reduced_word(out)


def check_fine_tiles(coarse_periods, templates):
    fine_periods = tuple(3 * n for n in coarse_periods)
    tiles = Counter()
    coarse_faces = 0
    for coarse_origin in vertices(coarse_periods):
        base = tuple(3 * value for value in coarse_origin)
        for a, b in combinations(range(4), 2):
            coarse_faces += 1
            local_tiles, product_faces = [], []
            for prefix, first, second in templates[a, b]:
                point = base
                for axis in prefix:
                    point = step(point, axis, fine_periods)
                local_tiles.append((point, min(first, second), max(first, second)))
                prefix_word = path_word(base, prefix, fine_periods)
                product_faces += (prefix_word + face_word(point, first, second, fine_periods)
                                  + inverse_word(prefix_word))
            direct = path_word(base, [a] * 3 + [b] * 3, fine_periods)
            reverse = path_word(base, [b] * 3 + [a] * 3, fine_periods)
            boundary = reduced_word(direct + inverse_word(reverse))
            check(reduced_word(product_faces) == boundary,
                  "noncommuting_nine_tile_identity", (coarse_periods, coarse_origin, a, b))
            check(boundary == expanded_coarse_face(coarse_origin, a, b, coarse_periods),
                  "noncommuting_coarse_boundary", (coarse_periods, coarse_origin, a, b))
            check(len(set(local_tiles)) == 9, "disjoint_fine_tiles", coarse_periods)
            tiles.update(local_tiles)
    volume = prod(coarse_periods)
    check(coarse_faces == 6 * volume, "disjoint_fine_tiles", coarse_periods)
    check(len(tiles) == 54 * volume and max(tiles.values()) == 1,
          "disjoint_fine_tiles", coarse_periods)
    check(len(tiles) <= 6 * prod(fine_periods), "disjoint_fine_tiles", coarse_periods)
    return {"coarse_periods": list(coarse_periods), "coarse_faces": coarse_faces,
            "disjoint_fine_tiles": len(tiles), "complete_fine_faces": 486 * volume}


def exp_lower(value, terms):
    return sum((F(value) ** j / factorial(j) for j in range(terms + 1)), F(0))


def check_rational_constants():
    phase = "rational_haar_and_partition_constants"
    # Given the elementary 3 < pi < 4, square the radial prefactors; no
    # decimal pi, square root, logarithm, or exponential is evaluated.
    check(F(1536 ** 3, 12) < 20000 ** 2, phase)
    check(F(72 ** 3, 12) < 200 ** 2, phase)
    for exponent, target, terms in [(6, 312, 18), (5, 128, 18),
                                    (7, 768, 22), (11, 20000, 30), (6, 200, 18)]:
        check(exp_lower(exponent, terms) > target, phase,
              {"exponent": exponent, "target": target, "terms": terms})
    check(F(2, 4) * F(1, 2) * F(1, 3) == F(1, 12), phase,
          "radial ball lower bound for r <= 1")
    check(F(1, 12) * F(1, 4) ** 3 == F(1, 768), phase)
    check(F(16, 15) + F(4, 3) - 2 == F(2, 5), phase)
    check(F(1, 2) * F(240, 960) ** 3 == F(1, 128), phase)
    check(4 * F(1, 4) == 1 and 960 ** 2 == 921600, phase)
    check(F(486, 2) == 243, phase, "lower Wilson energy per cell")
    check(4 * 384 == 1536 and 4 * 18 == 72, phase, "split upper exponent")
    check(9 * 2 == 18, phase, "nine-tile chord squared to Wilson energy")
    check(240 + 3 == 243 and 243 - (240 + 3) == 0, phase)
    check(F(3, 2) * (1 - (-3)) == 6, phase,
          "beta powers differ by four Haar variables, not four per cell")
    slope = 486 * 6 + 243 + 486 * (5 + F(2, 5)) + 243 * 7 + 240 * 11 + 3 * 6
    intercept = 7 - 3 * 6
    check(slope == F(50712, 5) and intercept == -11, phase)
    check(slope < 11000 and intercept <= 0, phase)
    check(slope - 486 * 6 < 11000, phase, "pure gauge omits Pfaffian factors only")
    check(2 * 11000 == 22000 and 2 * 6 == 12, phase,
          "monotonicity integrated from beta/2 to beta")
    check(4 * 384 * 2 == 3072, phase, "two conditional copies through common reference")
    check(11000 + 6 == 11006, phase)
    # All scalar exponents are affine in Vc; these checks certify the
    # coefficient and constant identities, and representative volumes.
    for volume in (16, 48, 60, 81, 120, 32 ** 4):
        check(240 * volume + (3 * volume + 1) == 243 * volume + 1, phase, volume)
        check(F(3, 2) * ((243 * volume + 1) - (240 * volume + 3 * volume - 3)) == 6,
              phase, volume)
        check(slope * volume + intercept < 11000 * volume, phase, volume)
    return {"log_ratio_majorant_slope": str(slope),
            "log_ratio_majorant_intercept": intercept,
            "log_beta_residual_coefficient": 6}


def check_physical_mass_constants():
    phase = "physical_positive_mass_constants"
    check(F(16, 128) == F(1, 8), phase, "H conjugation perturbation at m <= 1")
    check(F(1, 8) ** 2 < F(1, 8), phase, "perturbation below half the H resolvent gap")
    check(F(32, 128) == F(1, 4) < F(1, 2), phase, "relative Dm perturbation")
    check(1 / (1 - F(1, 4)) == F(4, 3) <= 2, phase)
    check(2 * 2 == 4, phase, "conjugated right-kernel prefactor")
    check(8 * 8 * 2 ** 2 == 256, phase, "eight hops and adjoint chord")
    check(16 * 4 == 64 and F(64 ** 2, 2) == 2048, phase,
          "two sign resolvents, half-overlap, integral of 1/(1/2+t^2)")
    check(2 * 128 == 256, phase, "S=(1+256/m)^4")
    # q_m^2 = m^2 + (1-m^2) q_0^2. Coefficients of m^a*(q_0^2)^b.
    polynomial = {(2, 0): 1, (0, 1): 1, (2, 1): -1}
    def subtract_term(key):
        result = dict(polynomial)
        result[key] = result.get(key, 0) - 1
        return {monomial: coefficient for monomial, coefficient in result.items() if coefficient}
    check(subtract_term((0, 1)) == {(2, 0): 1, (2, 1): -1}, phase,
          "q_m^2-q_0^2=m^2(1-q_0^2)")
    check(subtract_term((2, 0)) == {(0, 1): 1, (2, 1): -1}, phase,
          "q_m^2-m^2=(1-m^2)q_0^2")
    coefficients = [comb(8, power) * 256 ** (8 - power) for power in range(9)]
    check(all(value >= 0 for value in coefficients) and sum(coefficients) == 257 ** 8,
          phase, "(m+256)^8 <= 257^8 for 0 < m <= 1")
    check(4 + 8 == 12 and F(12, 24) == F(1, 2), phase,
          "m >= beta^(-1/24) implies m^(-12) <= sqrt(beta)")
    check(2048 * 3072 == 6291456, phase)
    check(F(2048, 2) == 1024, phase, "independent-copy scalar conditional variance")
    check(F(6291456, 2) == 3145728, phase)
    check(32 * 3 // 3 == 32 and (32 * 3 // 3) % 2 == 0, phase,
          "first permitted blocked member has j=1 and even coarse time")
    check(3 ** 4 == 81, phase, "fine volume is 81 times coarse volume")
    # The same locality arithmetic with the inherited lifted inverse 156.
    check(F(156 * 48, 2 ** 20) < F(1, 2), "lifted_source_constants")
    check(2 * 156 == 312 and 2 * 312 == 624, "lifted_source_constants")
    check(16 * 2048 == 32768 and F(32768, 2) == 16384,
          "lifted_source_constants", "complete source congruence and conditional variance")
    check(F(48, 85) * F(16384, 4) == F(196608, 85),
          "lifted_source_constants", "quadratic exterior norm has its factor 1/2")
    return {"inverse_copy_factor": 2048, "physical_chord_factor": 3072,
            "explicit_rate_factor": 6291456,
            "mass_polynomial_factor": str(257 ** 8),
            "rate_exponent": "-1/2", "permitted_positive_mass": "beta^(-1/24) <= m <= 1"}


def main():
    for path, expected in SOURCES.items():
        check(git_blob((ROOT / path).read_bytes()) == expected, "immutable_sources", path)
    lower_dimensional = [(2,), (5,), (2, 3), (4, 2), (2, 3, 4), (3, 2, 5)]
    coarse_tori = [(2, 2, 2, 2), (2, 3, 4, 5), (5, 4, 3, 2),
                  (3, 3, 3, 3), (4, 2, 3, 2), (3, 2, 2, 5)]
    elimination = [check_tree_and_elimination(periods)
                   for periods in lower_dimensional + coarse_tori]
    templates = {(a, b): three_by_three_swaps(a, b)
                 for a, b in combinations(range(4), 2)}
    tiles = [check_fine_tiles(periods, templates) for periods in coarse_tori]
    partition_constants = check_rational_constants()
    physical_constants = check_physical_mass_constants()
    receipt = {
        "status": "PASS",
        "input_main": "19e99ef91ceb4c2da27f43aa6b0e724a0cf89a09",
        "candidate_input_main": "8b6aa080692be866f694a4d74424eb4f781d7b9b",
        "candidate_comment": "https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7653393683",
        "candidate_author": "ChatGPT GPT-6.2",
        "checker_author": "ChatGPT GPT-6 Astra Pro /root/review_open_prs",
        "exact_assertions": sum(COUNTS.values()),
        "assertions_by_phase": dict(COUNTS),
        "source_blobs": SOURCES,
        "elimination_fixtures": elimination,
        "fine_tile_fixtures": tiles,
        "partition_constants": partition_constants,
        "physical_positive_mass_constants": physical_constants,
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "New finite exact controls. Not the original reported 18,281-assertion replay. No Haar quadrature, analytic pressure proof, nonlinear gap, massless physical source hierarchy, or grade change.",
    }
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()

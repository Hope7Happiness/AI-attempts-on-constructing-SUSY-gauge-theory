#!/usr/bin/env python3
"""Exact finite identities only; no numerical compact gauge integration."""
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from math import factorial
from pathlib import Path
import json
import random

HERE = Path(__file__).resolve().parent
checks = 0


def check(statement, label):
    global checks
    if not statement:
        raise AssertionError(label)
    checks += 1


def zero(n, m=None):
    return [[Q(0) for _ in range(n if m is None else m)] for _ in range(n)]


def identity(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def trans(a):
    return [list(row) for row in zip(*a)]


def add(a, b):
    return [[x + y for x, y in zip(r, s)] for r, s in zip(a, b)]


def scale(a, t):
    return [[t * x for x in r] for r in a]


def mul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), Q(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def trace(a):
    return sum((a[i][i] for i in range(len(a))), Q(0))


def matrix_check(a, b, label):
    check(len(a) == len(b) and len(a[0]) == len(b[0]), label + " shape")
    for i, (r, s) in enumerate(zip(a, b)):
        for j, (x, y) in enumerate(zip(r, s)):
            check(x == y, f"{label} {i},{j}")


def inverse(a):
    n = len(a)
    b = [list(a[i]) + identity(n)[i] for i in range(n)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if b[i][j])
        b[j], b[pivot] = b[pivot], b[j]
        d = b[j][j]
        b[j] = [x / d for x in b[j]]
        for i in range(n):
            if i != j:
                d = b[i][j]
                b[i] = [x - d * y for x, y in zip(b[i], b[j])]
    return [r[n:] for r in b]


def block_three(a):
    out = zero(12)
    for colour in range(3):
        for i in range(4):
            for j in range(4):
                out[4 * colour + i][4 * colour + j] = Q(a[i][j])
    return out


C = block_three([[0, 1, 0, 0], [-1, 0, 0, 0],
                 [0, 0, 0, 1], [0, 0, -1, 0]])
chir = block_three([[1, 0, 0, 0], [0, 1, 0, 0],
                    [0, 0, -1, 0], [0, 0, 0, -1]])
kinetic = block_three([[0, 0, 1, 0], [0, 0, 0, -1],
                       [-1, 0, 0, 0], [0, 1, 0, 0]])
unit = identity(12)
F = [[Q(((i + 1) * (j + 2)) % 7 - 3, 7)
      for j in range(12)] for i in range(4)]


def pfaffians(a):
    @lru_cache(None)
    def pf(mask):
        if mask == 0:
            return Q(1)
        if mask.bit_count() % 2:
            return Q(0)
        first = (mask & -mask).bit_length() - 1
        rest = mask ^ (1 << first)
        total = Q(0)
        sign = 1
        left = rest
        while left:
            bit = left & -left
            j = bit.bit_length() - 1
            if a[first][j]:
                total += sign * a[first][j] * pf(rest ^ bit)
            sign = -sign
            left ^= bit
        return total
    return pf


def dual_pfaffian(a, da):
    @lru_cache(None)
    def pf(mask):
        if not mask:
            return Q(1), Q(0)
        first = (mask & -mask).bit_length() - 1
        rest = mask ^ (1 << first)
        value = derivative = Q(0)
        sign = 1
        left = rest
        while left:
            bit = left & -left
            j = bit.bit_length() - 1
            if a[first][j] or da[first][j]:
                p, dp = pf(rest ^ bit)
                value += sign * a[first][j] * p
                derivative += sign * (da[first][j] * p + a[first][j] * dp)
            sign = -sign
            left ^= bit
        return value, derivative
    return pf((1 << len(a)) - 1)


def joint_matrix(g):
    # Coefficient encoding: for a monomial with r retained coordinates,
    # the stored rational coefficient is multiplied by (sqrt(3))**r.
    # This is an exact representation of the physical coefficients:
    # no field substitution is performed.
    out = zero(16)
    ac = mul(C, add(unit, scale(g, -1)))
    fm = mul(F, g)
    hh = mul(mul(mul(F, g), scale(C, -1)), trans(F))
    for i in range(12):
        for j in range(12):
            out[i][j] = ac[i][j]
    for i in range(4):
        for j in range(12):
            out[12 + i][j] = fm[i][j]
            out[j][12 + i] = -fm[i][j]
    for i in range(4):
        for j in range(4):
            out[12 + i][12 + j] = hh[i][j]
    return out


def fiber(t):
    d = scale(add(scale(unit, t * t), scale(kinetic, t)), 1 / (1 + t * t))
    lifted = add(unit, d)
    g = inverse(lifted)
    matrix_check(mul(trans(d), C), mul(C, d), "charge transpose")
    matrix_check(add(mul(d, chir), mul(chir, d)),
                 scale(mul(mul(d, chir), d), 2), "Ginsparg Wilson")
    matrix_check(add(d, trans(d)), scale(mul(trans(d), d), 2),
                 "full overlap circle")
    matrix_check(mul(g, lifted), unit, "full lifted inverse")
    value, derivative = dual_pfaffian(mul(C, lifted),
                                     mul(C, add(unit, scale(d, -1))))
    score = trace(mul(g, add(unit, scale(d, -1)))) / 2
    check(derivative == value * score, "direct differentiated Pfaffian")
    check(score == 6 / (1 + 4 * t * t), "closed full score")
    check(value == ((1 + 4 * t * t) / (1 + t * t)) ** 3,
          "full twelve coordinate Pfaffian")
    joint = joint_matrix(g)
    matrix_check(joint, scale(trans(joint), -1), "complete joint skewness")
    all_pf = pfaffians(joint)
    for i in range(16):
        for j in range(i + 1, 16):
            check(all_pf((1 << i) | (1 << j)) == joint[i][j],
                  "ordered quadratic coefficient has no extra half")
    original = pfaffians(mul(mul(mul(F, inverse(d)), scale(C, -1)), trans(F)))
    fine_pf = pfaffians(mul(C, d))((1 << 12) - 1)
    for mask in range(1 << 4):
        if mask.bit_count() % 2 == 0:
            # 3^-6 in the kernel and (sqrt(3))^12 cancel exactly.
            check(value * all_pf(((1 << 12) - 1) | (mask << 12))
                  == fine_pf * original(mask),
                  "exact normalized kernel, every exterior source slot")
    return {"D": d, "G": g, "K": joint, "pf": all_pf,
            "weight": value / (3 ** 6), "score": score}


left = fiber(Q(1, 3))
right = fiber(Q(2, 3))
center = fiber(Q(1, 2))


def two_blocks(a, b):
    n = len(a)
    out = zero(2 * n)
    for i in range(n):
        for j in range(n):
            out[i][j] = a[i][j]
            out[n + i][n + j] = b[i][j]
    return out


def inverse_first_jet(a, da):
    """Dual-number Gaussian elimination, independent of the inverse formula."""
    def times(x, y):
        return x[0] * y[0], x[0] * y[1] + x[1] * y[0]

    def inv(x):
        return 1 / x[0], -x[1] / x[0] ** 2

    n = len(a)
    out = [[(a[i][j], da[i][j]) for j in range(n)]
           + [(Q(i == j), Q(0)) for j in range(n)] for i in range(n)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if out[i][j][0])
        out[j], out[pivot] = out[pivot], out[j]
        factor = inv(out[j][j])
        out[j] = [times(x, factor) for x in out[j]]
        for i in range(n):
            if i != j:
                factor = out[i][j]
                terms = [times(factor, x) for x in out[j]]
                out[i] = [(x[0] - y[0], x[1] - y[1])
                          for x, y in zip(out[i], terms)]
    return ([[out[i][n + j][0] for j in range(n)] for i in range(n)],
            [[out[i][n + j][1] for j in range(n)] for i in range(n)])


# Two complete twelve-coordinate fine sites, with the complete twelve
# retained coordinates. The normalized averaging row is (I,I)/sqrt(2).
# The rational site rotation makes both [G,D] and [dot m,D] nonzero.
c_two = two_blocks(C, C)
unit_two = identity(24)
rotation = zero(24)
for i in range(12):
    rotation[i][i] = rotation[12 + i][12 + i] = Q(3, 5)
    rotation[i][12 + i] = Q(4, 5)
    rotation[12 + i][i] = -Q(4, 5)
d_two = mul(mul(rotation, two_blocks(left["D"], right["D"])), trans(rotation))
q_row = [unit[i] + unit[i] for i in range(12)]
lifted_two = add(d_two, scale(mul(trans(q_row), q_row), Q(1, 2)))
g_two = inverse(lifted_two)
check(mul(g_two, d_two) != mul(d_two, g_two), "noncommuting full G and D")
matrix_check(mul(trans(d_two), c_two), mul(c_two, d_two),
             "two-site complete charge transpose")
matrix_check(mul(trans(g_two), c_two), mul(c_two, g_two),
             "two-site complete inverse charge transpose")
for mass_left, mass_right in ((Q(1), Q(0)), (Q(0), Q(1)), (Q(2, 7), -Q(3, 11))):
    local_mass = two_blocks(scale(unit, mass_left), scale(unit, mass_right))
    variation = add(local_mass, scale(add(mul(local_mass, d_two),
                                          mul(d_two, local_mass)), -Q(1, 2)))
    check(mul(local_mass, d_two) != mul(d_two, local_mass),
          "local multiplication does not commute with D")
    direct_score = trace(mul(g_two, variation)) / 2
    ordered_score = trace(mul(mul(local_mass, g_two),
                              add(unit_two, scale(d_two, -1)))) / 2
    check(direct_score == ordered_score, "local mass score trace identity")
    value, derivative = dual_pfaffian(mul(c_two, lifted_two), mul(c_two, variation))
    check(derivative == value * ordered_score,
          "noncommuting full twenty-four-coordinate Pfaffian derivative")
    if mass_left == Q(2, 7):
        direct_g, direct_dg = inverse_first_jet(lifted_two, variation)
        product = mul(mul(g_two, variation), g_two)
        matrix_check(direct_g, g_two, "dual elimination original inverse")
        matrix_check(direct_dg, scale(product, -1),
                     "dual elimination differentiated inverse")
        matrix_check(
            scale(mul(mul(mul(C, q_row), direct_dg), trans(q_row)), -Q(3, 2)),
            scale(mul(mul(mul(C, q_row), product), trans(q_row)), Q(3, 2)),
            "complete A_c derivative")
        # M's exact common scalar sqrt(3/2) is retained symbolically.
        matrix_check(mul(direct_dg, trans(q_row)),
                     scale(mul(product, trans(q_row)), -1), "complete M derivative")
        matrix_check(mul(direct_dg, scale(c_two, -1)),
                     scale(mul(product, scale(c_two, -1)), -1),
                     "complete H derivative")

p = left["weight"] / (left["weight"] + right["weight"])
dp = p * (1 - p) * (left["score"] - right["score"])
score_mean = p * left["score"] + (1 - p) * right["score"]
delta = add(left["K"], scale(right["K"], -1))
delta_pf = pfaffians(delta)


@lru_cache(None)
def stirling(n, k):
    if n == k == 0:
        return 1
    if n == 0 or k == 0 or k > n:
        return 0
    return k * stirling(n - 1, k) + stirling(n - 1, k - 1)


# Direct ordinary series division of
# dp*(exp(z)-1)/(1+p*(exp(z)-1)), through degree eight.
quotient = [Q(0)] * 9
for n in range(1, 9):
    quotient[n] = dp / factorial(n)
    quotient[n] -= sum((p * quotient[n - k] / factorial(k)
                       for k in range(1, n + 1)), Q(0))
check(2 * quotient[2] == dp * (1 - 2 * p),
      "explicit differentiated quartic cumulant")

response = {0: Q(0)}
nonzero_by_degree = {}
digest = sha256()
for mask in range(1 << 16):
    degree = mask.bit_count()
    if degree % 2:
        continue
    if degree:
        j = degree // 2
        cumulant_derivative = dp * sum(
            (Q((-1) ** (k - 1) * factorial(k - 1) * stirling(j, k) * k)
             * p ** (k - 1) for k in range(1, j + 1)), Q(0))
        value = cumulant_derivative * delta_pf(mask)
        check(value == factorial(j) * quotient[j] * delta_pf(mask),
              "all-source cumulant versus direct series division")
        response[mask] = value
        if value:
            nonzero_by_degree[degree] = nonzero_by_degree.get(degree, 0) + 1
    digest.update(f"{mask}:{response[mask]}\n".encode())

check(nonzero_by_degree.get(4, 0) > 0, "genuine connected quartic score response")
check(any(mask >> 12 and response[mask] for mask in response),
      "nonzero original-source response")
check(any((mask & ((1 << 12) - 1)) and (mask >> 12) and response[mask]
          for mask in response), "nonzero mixed retained/original response")


def grassmann_sign(a, b):
    inversions = 0
    while a:
        bit = a & -a
        inversions += (b & (bit - 1)).bit_count()
        a ^= bit
    return -1 if inversions % 2 else 1


# Independently multiply the full source density by the asserted logarithmic
# response and compare with its centered, directly marked density.
rng = random.Random(20261211)
selected = {0, (1 << 16) - 1}
for degree in range(2, 17, 2):
    candidates = [sum(1 << j for j in row)
                  for row in combinations(range(16), degree)]
    selected.update(candidates[:2])
    selected.update(candidates[-2:])
    selected.update(rng.sample(candidates, min(4, len(candidates))))
for target in sorted(selected):
    product = Q(0)
    sub = target
    while True:
        other = target ^ sub
        if sub.bit_count() % 2 == 0:
            density = p * left["pf"](sub) + (1 - p) * right["pf"](sub)
            product += grassmann_sign(sub, other) * density * response[other]
        if not sub:
            break
        sub = (sub - 1) & target
    direct = dp * (left["pf"](target) - right["pf"](target))
    check(product == direct, "independent full exterior product identity")


def jadd(a, b):
    return tuple(x + y for x, y in zip(a, b))


def jscale(a, s):
    return tuple(s * x for x in a)


def jmul(a, b):
    return tuple(sum((a[k] * b[n - k] for k in range(n + 1)), Q(0))
                 for n in range(3))


def jinv(a):
    out = [1 / a[0], Q(0), Q(0)]
    for n in range(1, 3):
        out[n] = -sum((a[k] * out[n - k] for k in range(1, n + 1)), Q(0)) / a[0]
    return tuple(out)


one = (Q(1), Q(0), Q(0))
t = (Q(1, 2), Q(1), Q(0))
t2 = jmul(t, t)
denominator = jadd(one, jscale(t2, 4))
inverse_denominator = jinv(denominator)
g_scalar = jmul(jadd(one, jscale(t2, 2)), inverse_denominator)
g_kinetic = jscale(jmul(t, inverse_denominator), -1)
g_jets = [[[g_scalar[n] * unit[i][j] + g_kinetic[n] * kinetic[i][j]
            for j in range(12)] for i in range(12)] for n in range(3)]
joint_jets = [joint_matrix(g_jets[0])]
for n in (1, 2):
    # joint_matrix is affine in G; subtract its G=0 value.
    joint_jets.append(add(joint_matrix(g_jets[n]),
                          scale(joint_matrix(zero(12)), -1)))
matrix_check(joint_jets[0], center["K"], "stationary full joint source matrix")
score_jet = jscale(inverse_denominator, 6)
ratio_jet = jmul(denominator, jinv(jadd(one, t2)))
weight_jet = jscale(jmul(jmul(ratio_jet, ratio_jet), ratio_jet), Q(1, 3 ** 6))
weighted_score_jet = jmul(weight_jet, score_jet)
check(score_jet[1] == -6, "nonzero first score derivative at the endpoint")


@lru_cache(None)
def pf_jet(mask):
    if mask == 0:
        return one
    first = (mask & -mask).bit_length() - 1
    rest = mask ^ (1 << first)
    out = (Q(0), Q(0), Q(0))
    sign = 1
    left_bits = rest
    while left_bits:
        bit = left_bits & -left_bits
        j = bit.bit_length() - 1
        entry = tuple(joint_jets[n][first][j] for n in range(3))
        out = jadd(out, jscale(jmul(entry, pf_jet(rest ^ bit)), sign))
        sign = -sign
        left_bits ^= bit
    return out


score_mean_second = (weighted_score_jet[2]
                     - score_jet[0] * weight_jet[2]) / weight_jet[0]
for mask in range(1 << 16):
    if mask.bit_count() % 2:
        continue
    gaussian = pf_jet(mask)
    density = jmul(weight_jet, gaussian)
    marked = jmul(weighted_score_jet, gaussian)
    check(marked[0] - score_jet[0] * density[0] == 0,
          "all endpoint connected score coefficients vanish")
    # Averaging +g and -g deletes the odd coefficients. This identity
    # is the complete g^2 centered-density coefficient before multiplying
    # by the inverse stationary Gaussian.
    check(marked[2] - score_jet[0] * density[2]
          - score_mean_second * density[0]
          == weight_jet[0] * score_jet[1] * gaussian[1],
          "complete even second-order score response")

check(any(score_jet[1] * x for row in joint_jets[1] for x in row),
      "nonzero quadratic logarithmic g^2 coefficient")

receipt = {
    "status": "passed",
    "exact_assertions": checks,
    "fine_majorana_coordinates": 12,
    "noncommuting_local_mass_fine_coordinates": 24,
    "retained_majorana_coordinates": 12,
    "independent_original_source_tags": 4,
    "complete_even_source_slots": 32768,
    "independent_exterior_product_targets": len(selected),
    "nonzero_score_response_by_total_degree": nonzero_by_degree,
    "complete_score_coefficient_sha256": digest.hexdigest(),
    "checker_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    "proof_sha256": sha256((HERE / "uniform_connected_mass_response.md").read_bytes()).hexdigest(),
    "scope": (
        "Exact rational full-coordinate Gaussian, normalized kernel, complete "
        "source coefficient and two-fiber even-jet identities. The fixture is "
        "not the interacting SU(2) compact integral. It proves no volume, "
        "coarse-domain, physical normalization or continuum estimate."
    ),
}
(HERE / "connected_mass_response_checks.json").write_text(
    json.dumps(receipt, indent=2, sort_keys=True) + "\n")
print(json.dumps(receipt, indent=2, sort_keys=True))

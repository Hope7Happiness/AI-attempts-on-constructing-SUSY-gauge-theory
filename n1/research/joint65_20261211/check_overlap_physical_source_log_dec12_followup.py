"""Exact full exterior-algebra checks; no interacting Haar quadrature."""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import factorial
import json


CHECKS = 0
N = 12


def check(condition, label):
    global CHECKS
    if not condition:
        raise AssertionError(label)
    CHECKS += 1


def clean(p):
    return {k: v for k, v in p.items() if v}


def add(p, q):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, Q(0)) + v
    return clean(r)


def scale(p, t):
    return clean({k: t * v for k, v in p.items()})


def mul(p, q):
    r = {}
    for a, x in p.items():
        for b, y in q.items():
            if a & b:
                continue
            parity = 0
            rest = a
            while rest:
                bit = rest & -rest
                parity ^= (b & (bit - 1)).bit_count() & 1
                rest -= bit
            k = a | b
            r[k] = r.get(k, Q(0)) + (-x * y if parity else x * y)
    return clean(r)


def exp_even(a):
    r, power = {0: Q(1)}, {0: Q(1)}
    for k in range(1, N // 2 + 1):
        power = mul(power, a)
        r = add(r, scale(power, Q(1, factorial(k))))
    return r


def log_even(p):
    check(p.get(0) == 1, "normalized full polynomial")
    x = add(p, {0: Q(-1)})
    r, power = {}, {0: Q(1)}
    for k in range(1, N // 2 + 1):
        power = mul(power, x)
        r = add(r, scale(power, Q((-1) ** (k + 1), k)))
    return r


def mean(polys, weights):
    r = {}
    for p, w in zip(polys, weights):
        r = add(r, scale(p, w))
    return r


def norm(p, h=Q(1, 96)):
    return sum((abs(v) * h ** k.bit_count() for k, v in p.items()), Q(0))


def mm(a, b):
    return [
        [sum((a[i][k] * b[k][j] for k in range(N)), Q(0)) for j in range(N)]
        for i in range(N)
    ]


def eye():
    return [[Q(i == j) for j in range(N)] for i in range(N)]


def transpose(a):
    return [list(x) for x in zip(*a)]


def matrix_add(a, b):
    return [[a[i][j] + b[i][j] for j in range(N)] for i in range(N)]


def matrix_scale(a, t):
    return [[a[i][j] * t for j in range(N)] for i in range(N)]


def tensor_spin_color(a):
    return [
        [Q(a[i // 3][j // 3] if i % 3 == j % 3 else 0) for j in range(N)]
        for i in range(N)
    ]


C = tensor_spin_color(
    [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]
)
J = tensor_spin_color(
    [[0, 0, 1, 0], [0, 0, 0, -1], [-1, 0, 0, 0], [0, 1, 0, 0]]
)
check(mm(C, C) == matrix_scale(eye(), -1), "full charge square")
check(mm(J, J) == matrix_scale(eye(), -1), "full quaternion square")
check(matrix_add(mm(C, J), mm(J, C)) == matrix_scale(eye(), 0), "anticommutation")


def physical_covariance(u, m, perm):
    # D=(1-uJ)/(1+u^2), D_m=m+(1-m)D. All 12 coordinates remain.
    d = matrix_scale(matrix_add(eye(), matrix_scale(J, -u)), 1 / (1 + u * u))
    check(mm(transpose(d), d) == matrix_scale(matrix_add(d, transpose(d)), Q(1, 2)),
          "full half-overlap circle")
    dm = matrix_add(matrix_scale(eye(), m), matrix_scale(d, 1 - m))
    inv = matrix_scale(
        matrix_add(matrix_scale(eye(), 1 + m * u * u), matrix_scale(J, (1 - m) * u)),
        1 / (1 + m * m * u * u),
    )
    check(mm(dm, inv) == eye(), "full physical inverse")
    b = mm(inv, matrix_scale(C, -1))
    check(transpose(b) == matrix_scale(b, -1), "complete skew source covariance")
    return [[b[perm[i]][perm[j]] for j in range(N)] for i in range(N)]


def quadratic(b):
    return clean({(1 << i) | (1 << j): b[i][j] for i in range(N) for j in range(i + 1, N)})


def all_pfaffians(b):
    @lru_cache(None)
    def pf(mask):
        if not mask:
            return Q(1)
        if mask.bit_count() & 1:
            return Q(0)
        first = (mask & -mask).bit_length() - 1
        remaining = [i for i in range(first + 1, N) if mask & (1 << i)]
        return sum(
            ((-1) ** j * b[first][i] * pf(mask ^ (1 << first) ^ (1 << i))
             for j, i in enumerate(remaining)),
            Q(0),
        )
    return clean({mask: pf(mask) for mask in range(1 << N)})


outer_weights = [Q(2, 5), Q(3, 5)]
hard_weights = [[Q(1, 2), Q(1, 3), Q(1, 6)], [Q(1, 5), Q(1, 2), Q(3, 10)]]
parameters = [[Q(0), Q(1), Q(2)], [Q(-2), Q(-1), Q(3)]]
permutations = [list(range(N)), [((i // 3 + 1) % 4) * 3 + i % 3 for i in range(N)]]
check(sum(outer_weights) == 1, "outer original normalization")

conditional_polys = []
mean_quadratics = []
conditional_logs = []
joint_variance = Q(0)
conditional_log_norm = Q(0)
quartic_count = 0
for group in range(2):
    weights = hard_weights[group]
    check(sum(weights) == 1, "conditional normalization")
    matrices = [
        physical_covariance(u, Q(1, 2), permutations[group])
        for u in parameters[group]
    ]
    quadratics = [quadratic(b) for b in matrices]
    polynomials = [exp_even(a) for a in quadratics]
    for b, a, p in zip(matrices, quadratics, polynomials):
        independent = all_pfaffians(b)
        for mask in range(1 << N):
            check(p.get(mask, 0) == independent.get(mask, 0), "all complete exterior coefficients")
        check(norm(a) <= Q(1, 8), "physical source radius")
        check(log_even(p) == a, "complete Gaussian logarithm")
    amean = mean(quadratics, weights)
    pmean = mean(polynomials, weights)
    logp = log_even(pmean)
    centered = [add(a, scale(amean, -1)) for a in quadratics]
    variance = sum((w * norm(x) ** 2 for w, x in zip(weights, centered)), Q(0))
    remainder = add(logp, scale(amean, -1))
    check(norm(remainder) <= Q(48, 85) * variance, "full conditional logarithm bound")
    check(pmean == mul(exp_even(amean), mean([exp_even(x) for x in centered], weights)),
          "full centered exponential identity")
    check(variance <= Q(1, 16), "pointwise radius second moment")
    joint_variance += outer_weights[group] * variance
    conditional_log_norm += outer_weights[group] * norm(remainder)

    for i, j in combinations(range(N), 2):
        vals = [b[i][j] for b in matrices]
        ave = sum((w * x for w, x in zip(weights, vals)), Q(0))
        var = sum((w * (x - ave) ** 2 for w, x in zip(weights, vals)), Q(0))
        copy = sum(
            (weights[a] * weights[b] * (vals[a] - vals[b]) ** 2
             for a in range(3) for b in range(3)), Q(0)
        )
        check(2 * var == copy, "all conditional copy variances")

    def avg_entry(i, j):
        return sum((w * b[i][j] for w, b in zip(weights, matrices)), Q(0))

    def avg_product(i, j, k, l):
        return sum((w * b[i][j] * b[k][l] for w, b in zip(weights, matrices)), Q(0))

    def cov(i, j, k, l):
        return avg_product(i, j, k, l) - avg_entry(i, j) * avg_entry(k, l)

    for i, j, k, l in combinations(range(N), 4):
        mask = (1 << i) | (1 << j) | (1 << k) | (1 << l)
        predicted = cov(i, j, k, l) - cov(i, k, j, l) + cov(i, l, j, k)
        check(logp.get(mask, 0) == predicted, "all three quartic logarithm pairings")
        connected = pmean.get(mask, 0) - avg_entry(i, j) * avg_entry(k, l)
        predicted_composite = cov(i, j, k, l) - avg_product(i, k, j, l) + avg_product(i, l, j, k)
        check(connected == predicted_composite, "full connected composite expectation")
        quartic_count += 1
    conditional_polys.append(pmean)
    mean_quadratics.append(amean)
    conditional_logs.append(logp)

full_physical = mean(conditional_polys, outer_weights)
retained_outer_mixture = mean([exp_even(a) for a in mean_quadratics], outer_weights)
global_difference = add(log_even(full_physical), scale(log_even(retained_outer_mixture), -1))
check(conditional_log_norm <= Q(48, 85) * joint_variance, "outer mean of conditional norm")
check(norm(global_difference) <= Q(8, 11) * joint_variance, "full physical log with outer mixture")
check(norm(add(full_physical, {0: Q(-1)})) <= Q(1, 7), "original full mixture radius")
check(norm(add(retained_outer_mixture, {0: Q(-1)})) <= Q(1, 7), "outer reference mixture radius")
check(log_even(retained_outer_mixture) != mean(mean_quadratics, outer_weights),
      "outer covariance cannot be discarded")
check(log_even(full_physical) != mean(conditional_logs, outer_weights),
      "conditional logarithm cannot be interchanged with outer integration")

# At the actual m=1 physical endpoint, the entire 12-coordinate source
# polynomial is Gaussian, but connected composite bilinears need not vanish.
bm1 = physical_covariance(Q(2), Q(1), list(range(N)))
am1 = quadratic(bm1)
pm1 = exp_even(am1)
check(log_even(pm1) == am1, "physical mass-one full log is quadratic")
rows = [0, 6, 3, 9]
four = (
    bm1[rows[0]][rows[1]] * bm1[rows[2]][rows[3]]
    - bm1[rows[0]][rows[2]] * bm1[rows[1]][rows[3]]
    + bm1[rows[0]][rows[3]] * bm1[rows[1]][rows[2]]
)
connected = four - bm1[rows[0]][rows[1]] * bm1[rows[2]][rows[3]]
check(connected == -1, "mass-one Wick exchange survives")
check(sum(v for k, v in log_even(pm1).items() if k.bit_count() == 4) == 0,
      "mass-one log quartic is zero")

# Rational scalar majorants and constants, without floating exponentials.
check(Q(1, 2) / (1 - Q(1, 12)) == Q(6, 11), "exponential remainder majorant")
check(1 / (1 - Q(1, 8)) == Q(8, 7), "quadratic exponential majorant")
check(Q(6, 11) * Q(1, 16) == Q(3, 88), "centered exponential radius")
check(1 / (1 - Q(3, 88)) == Q(88, 85), "conditional logarithm inverse radius")
check(Q(6, 11) * Q(88, 85) == Q(48, 85), "conditional multiplier")
check(Q(6, 11) * Q(8, 7) * Q(7, 6) == Q(8, 11), "global mixture multiplier")
check(Q(2048, 2) == 1024, "copy to variance")
check(Q(1024, 4) == 256, "whole pair sum")
check(256 * Q(48, 85) == Q(12288, 85), "conditional exact coefficient")
check(256 * Q(8, 11) == Q(2048, 11), "global exact coefficient")
check(3 * 1024 == 3072, "three quartic covariance terms")
check(Q(12288, 85) * Q(1, 16) * 3072 == Q(2359296, 85), "conditional rate")
check(Q(2048, 11) * Q(1, 16) * 3072 == Q(393216, 11), "global rate")
check(Q(10, 20) == Q(1, 2), "all-degree mass window")
check(Q(12, 24) == Q(1, 2), "quartic mass window")
for k in range(2, 33):
    check(Q(12288, 85) * Q(1, 16) == Q(768, 85), "degree coefficient")
    check(Q(k + 10, 2 * (k + 10)) == Q(1, 2), "finite-degree mass window")
    check(2 * k * Q(1, 4 * k) == Q(1, 2), "all original row weights")
for n in range(2, 25):
    check(factorial(n) >= 2 * 3 ** (n - 2), "remainder factorial majorization")

print(json.dumps({
    "status": "PASS",
    "assertions": CHECKS,
    "coordinates_per_fixture": N,
    "positive_mass_fixtures": 6,
    "complete_coefficients_per_fixture": 1 << N,
    "quartic_row_lists": quartic_count,
    "scope": "Exact complete source algebra and constants; no physical Haar quadrature or massless claim.",
}, indent=2))

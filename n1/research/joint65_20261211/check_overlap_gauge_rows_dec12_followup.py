"""Exact gauge-word, full-clover and complete moving-row source checks."""

from contextlib import redirect_stdout
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import io
import json
import runpy


with redirect_stdout(io.StringIO()) as inherited_output:
    inherited = runpy.run_path(
        str(Path(__file__).with_name("check_overlap_physical_source_log_dec12_followup.py"))
    )
inherited_result = json.loads(inherited_output.getvalue())
assert inherited_result["status"] == "PASS"

CHECKS = 0


def check(condition, label):
    global CHECKS
    if not condition:
        raise AssertionError(label)
    CHECKS += 1


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def scale(a, t):
    return tuple(t * x for x in a)


def mul(a, b):
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return (
        a0*b0-a1*b1-a2*b2-a3*b3,
        a0*b1+a1*b0+a2*b3-a3*b2,
        a0*b2-a1*b3+a2*b0+a3*b1,
        a0*b3+a1*b2-a2*b1+a3*b0,
    )


def inv(a):
    return (a[0], -a[1], -a[2], -a[3])


def norm2(a):
    return sum((x*x for x in a), Q(0))


ONE = (Q(1), Q(0), Q(0), Q(0))
ZERO = (Q(0),) * 4
SEEDS = [
    ONE,
    (Q(3, 5), Q(4, 5), Q(0), Q(0)),
    (Q(5, 13), Q(0), Q(12, 13), Q(0)),
    (Q(8, 17), Q(0), Q(0), Q(15, 17)),
    (Q(-3, 5), Q(0), Q(4, 5), Q(0)),
]
for seed in SEEDS:
    check(norm2(seed) == 1, "exact compact SU(2) quaternion")
    check(mul(seed, inv(seed)) == ONE, "exact inverse")


def shift(x, direction, step=1):
    return tuple((v + step) % 3 if i == direction else v for i, v in enumerate(x))


def uid(x, direction):
    return direction + 4 * (x[0] + 3 * (x[1] + 3 * (x[2] + 3 * x[3])))


def field_link(x, direction, variant):
    return SEEDS[(uid(x, direction) * (variant + 1) + 2*variant + direction) % len(SEEDS)]


def word_links(x, word, variant):
    links = []
    for signed_direction in word:
        direction = abs(signed_direction) - 1
        if signed_direction > 0:
            links.append(field_link(x, direction, variant))
            x = shift(x, direction)
        else:
            x = shift(x, direction, -1)
            links.append(inv(field_link(x, direction, variant)))
    return links, x


def word_product(links):
    result = ONE
    for q in links:
        result = mul(result, q)
    return result


def leaves(i, j):
    i, j = i + 1, j + 1
    return [(i, j, -i, -j), (j, -i, -j, i),
            (-i, -j, i, j), (-j, i, j, -i)]


def full_clover(x, i, j, variant):
    color = (Q(0), Q(0), Q(0))
    for word in leaves(i, j):
        links, end = word_links(x, word, variant)
        check(end == x, "every clover leaf based at original site")
        q = word_product(links)
        # Original factor 1/8(U-U^{-1}), with T_a=-i sigma_a/2:
        color = tuple(color[a] + q[a + 1] / 2 for a in range(3))
    return color


largest_copy_chord = max(
    norm2(sub(field_link(x, d, 0), field_link(x, d, 1)))
    for x in product(range(3), repeat=4) for d in range(4)
)
word_count = 0
clover_count = 0
clover_square_sum = [Q(0), Q(0)]
energy = [Q(0), Q(0)]
face_counts = {}
for x in product(range(3), repeat=4):
    for i in range(4):
        for j in range(i + 1, 4):
            full_occurrence_cost = Q(0)
            for word in leaves(i, j):
                a, enda = word_links(x, word, 0)
                b, endb = word_links(x, word, 1)
                check(enda == endb == x, "same complete source geometry")
                left = sub(word_product(a), word_product(b))
                right = ZERO
                for k in range(len(word)):
                    term = mul(mul(word_product(a[:k]), sub(a[k], b[k])),
                               word_product(b[k + 1:]))
                    right = add(right, term)
                check(left == right, "ordered endpoint telescoping")
                cost = sum((norm2(sub(p, q)) for p, q in zip(a, b)), Q(0))
                check(norm2(left) <= len(word) * cost, "whole word chord square")
                check(word_product([inv(q) for q in reversed(a)]) == inv(word_product(a)),
                      "full reverse word")
                full_occurrence_cost += cost
                for p, q in zip(a, b):
                    check(norm2(sub(inv(p), inv(q))) == norm2(sub(p, q)),
                          "reversed occurrence preserves chord")
                    dot = sum((v*w for v, w in zip(p, q)), Q(0))
                    check(4*(1-dot*dot) <= 4*norm2(sub(p, q)), "full adjoint chord factor")
                word_count += 1
            f = full_clover(x, i, j, 0)
            fp = full_clover(x, i, j, 1)
            clover_square_sum[0] += norm2(f)
            clover_square_sum[1] += norm2(fp)
            for variant in range(2):
                positive_leaf, _ = word_links(x, leaves(i, j)[0], variant)
                energy[variant] += 1 - word_product(positive_leaf)[0]
            for anchor in [x, shift(x, i, -1), shift(shift(x, i, -1), j, -1), shift(x, j, -1)]:
                face = (anchor, i, j)
                face_counts[face] = face_counts.get(face, 0) + 1
            check(norm2(f) <= 4 and norm2(fp) <= 4, "full compact clover color bound")
            check(norm2(sub(f, fp)) <= 4*full_occurrence_cost, "four-leaf difference bound")
            check(norm2(sub(f, fp)) <= 64*largest_copy_chord, "all sixteen occurrences")
            clover_count += 1
for count in face_counts.values():
    check(count == 4, "each original face in exactly four clovers")
for variant in range(2):
    check(clover_square_sum[variant] <= 8 * energy[variant],
          "complete six-plane clover moment versus original energy")

# Literal full twelve-coordinate row/inverse/row identity.
mm = inherited["mm"]
madd = inherited["matrix_add"]
mscale = inherited["matrix_scale"]
mt = inherited["transpose"]
eye = inherited["eye"]
covariance = inherited["physical_covariance"]
c1 = full_clover((0, 0, 0, 0), 0, 1, 0)[0]
c2 = full_clover((1, 0, 0, 0), 0, 1, 1)[0]
if c1*c1 == c2*c2:
    raise AssertionError("fixture must distinguish squared moving rows")
r = mscale(eye(), c1)
rp = mscale(eye(), c2)
k = covariance(Q(1), Q(1, 2), list(range(12)))
kp = covariance(Q(2), Q(1, 2), list(range(12)))
rdiff = madd(r, mscale(rp, -1))
left = madd(mm(mm(r, k), mt(r)), mscale(mm(mm(rp, kp), mt(rp)), -1))
right = madd(
    madd(mm(mm(rdiff, k), mt(r)), mm(mm(rp, madd(k, mscale(kp, -1))), mt(r))),
    mm(mm(rp, kp), mt(rdiff)),
)
for i in range(12):
    for j in range(12):
        check(left[i][j] == right[i][j], "complete three-term moving-row identity")

# Complete gauge-dependent clover-row mixture at physical m=1.
base = covariance(Q(1), Q(1), list(range(12)))
quadratic = inherited["quadratic"]
exp_even = inherited["exp_even"]
log_even = inherited["log_even"]
padd = inherited["add"]
pscale = inherited["scale"]
mean = inherited["mean"]
pnorm = inherited["norm"]
weights = [Q(1, 3), Q(2, 3)]
quadratics = [quadratic(mscale(base, c*c)) for c in [c1, c2]]
polys = [exp_even(a) for a in quadratics]
amean = mean(quadratics, weights)
pmean = mean(polys, weights)
remainder = padd(log_even(pmean), pscale(amean, -1))
variance = sum(
    (w * pnorm(padd(a, pscale(amean, -1)))**2 for w, a in zip(weights, quadratics)), Q(0)
)
for a, p in zip(quadratics, polys):
    check(pnorm(a) <= Q(1, 8), "moving-row complete source radius")
    check(log_even(p) == a, "each complete fixed-gauge source is Gaussian")
check(pnorm(remainder) <= Q(48, 85) * variance, "all-degree moving-row logarithm bound")
check(any(mask.bit_count() == 4 and coefficient for mask, coefficient in remainder.items()),
      "moving-row quartic survives at mass one")
for b, p in zip([mscale(base, c*c) for c in [c1, c2]], polys):
    independent = inherited["all_pfaffians"](b)
    for mask in range(1 << 12):
        check(p.get(mask, 0) == independent.get(mask, 0), "complete clover-row exterior polynomial")

# Exact coefficients; no loss hidden in source or current normalization.
check(Q(1, 2) * Q(1, 4) * Q(48, 85) == Q(6, 85), "conditional moving-row coefficient")
check(Q(1, 2) * Q(1, 4) * Q(8, 11) == Q(1, 11), "global moving-row coefficient")
check(32*32*2 == 2048, "ordered physical inverse difference")
check(Q(6, 85) * 2048 == Q(12288, 85), "fixed-row conditional recovery")
check(Q(1, 11) * 2048 == Q(2048, 11), "fixed-row global recovery")
check(Q(1, 8) * 2 * 2 * 16 == 8, "all leaf color difference occurrences")
check(6 * 2 == 12 and 6 * 8 == 48, "six complete current planes")
check(48*48 == 2304 and 12*12*16 == 2304, "full current relative row cost")
check(4 * 2 * 2 == 16, "current effective word budget")
check(12**4 == 20736 and Q(12**4, 16) == 1296, "literal current coupling factors")
check(Q(48 * 2, 81) == Q(32, 27), "physical row-energy moment")
check(Q(32, 27) / 4 == Q(8, 27), "physical coupling cancels row moment")
for word_length in range(17):
    for clover_factors in range(9):
        check(2 * word_length + 4 * clover_factors == 2 * (word_length + 2 * clover_factors),
              "complete finite monomial row budget")

print(json.dumps({
    "status": "PASS",
    "new_assertions": CHECKS,
    "inherited_source_log_assertions": inherited_result["assertions"],
    "oriented_leaf_words": word_count,
    "complete_four_leaf_clovers": clover_count,
    "moving_row_coordinates": 12,
    "scope": "Exact gauge/source algebra only; no physical Haar integral or massless claim.",
}, indent=2))

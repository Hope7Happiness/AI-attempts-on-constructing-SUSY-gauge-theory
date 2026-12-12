#!/usr/bin/env python3
"""Exact controls for charge_fiber_connected_sources.md.

All numerical arithmetic is rational or in Q(sqrt(3)). No finite fixture
is an original gauge Haar integration. All fine fields and all source
tags in each declared fixture are retained.
"""
import argparse
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import importlib.util
import itertools
import json
from math import comb, factorial
from pathlib import Path
import sys


parser = argparse.ArgumentParser()
parser.add_argument("--input-root", type=Path, default=Path(__file__).parent)
args = parser.parse_args()
here = Path(__file__).parent
manifest = json.loads((here / "charge_fiber_connected_sources_inputs.json").read_text())
for item in manifest["inputs"]:
    data = (args.input_root / Path(item["path"]).name).read_bytes()
    got = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    assert got == item["git_blob"], "Pinned input changed: " + item["path"]

spec = importlib.util.spec_from_file_location(
    "pinned_complete_source", args.input_root / "all_source_first_lift_envelope_check.py")
g = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = g
spec.loader.exec_module(g)


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def tr(a):
    return [list(row) for row in zip(*a)]


def mm(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def add(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def scale(a, s):
    return [[s * x for x in row] for row in a]


def inverse(a):
    n = len(a)
    b = [list(row) + ir for row, ir in zip(a, eye(n))]
    for j in range(n):
        k = next(i for i in range(j, n) if b[i][j])
        b[j], b[k] = b[k], b[j]
        v = b[j][j]
        b[j] = [x / v for x in b[j]]
        for i in range(n):
            if i != j:
                v = b[i][j]
                b[i] = [x - v*y for x, y in zip(b[i], b[j])]
    ans = [r[n:] for r in b]
    assert mm(a, ans) == eye(n)
    return ans


def determinant(a):
    b = [list(r) for r in a]
    ans = F(1)
    for j in range(len(b)):
        k = next((i for i in range(j, len(b)) if b[i][j]), None)
        if k is None:
            return F(0)
        if k != j:
            b[j], b[k] = b[k], b[j]
            ans = -ans
        v = b[j][j]
        ans *= v
        for i in range(j+1, len(b)):
            q = b[i][j] / v
            b[i] = [x - q*y for x, y in zip(b[i], b[j])]
    return ans


def kron(a, b):
    return [[x*y for x in rowa for y in rowb] for rowa in a for rowb in b]


def bilinear(f, a, h):
    return sum((f[i]*a[i][j]*h[j] for i in range(len(f))
                for j in range(len(h))), F(0))


def normsq(v):
    return sum((x*x for x in v), F(0))


def pf_coefficients(a):
    n = len(a)
    assert all(a[i][j] == -a[j][i] for i in range(n) for j in range(n))

    @lru_cache(None)
    def pf(mask):
        if not mask:
            return g.ONE
        if mask.bit_count() % 2:
            return g.ZERO
        indices = [j for j in range(n) if mask & (1 << j)]
        i = indices[0]
        ans = g.ZERO
        for position, j in enumerate(indices[1:]):
            ans += ((-1)**position) * a[i][j] * pf(mask ^ (1 << i) ^ (1 << j))
        return ans

    return {mask: pf(mask) for mask in range(1 << n) if pf(mask)}


def exterior_log(p, n):
    assert p.get(0, g.ZERO) == g.ONE
    u = g.add(p, {0: -g.ONE})
    ans, power = {}, {0: g.ONE}
    for j in range(1, n+1):
        power = g.wedge(power, u)
        if not power:
            return ans
        ans = g.add(ans, g.scale(power, F((-1)**(j+1), j)))
    assert not g.wedge(power, u)
    return ans


def qabs_bound(q):
    # sqrt(3) < 2, an upper bound sufficient for exact norm controls.
    return abs(q.rational) + 2*abs(q.radical)


def coefficient_norm_bound(p, radius):
    return sum((qabs_bound(v)*radius**k.bit_count() for k, v in p.items()), F(0))


C4 = [[F(0), F(1), F(0), F(0)],
      [F(-1), F(0), F(0), F(0)],
      [F(0), F(0), F(0), F(1)],
      [F(0), F(0), F(-1), F(0)]]
charge = kron(eye(2), C4)
Q = [[F(3, 5) * F(i == j) for j in range(4)] +
     [F(4, 5) * F(i == j) for j in range(4)] for i in range(4)]
assert mm(Q, tr(Q)) == eye(4)
assert mm(Q, charge) == mm(C4, Q)
rowmap = [[g.SQRT3*x for x in row] + [g.Qsqrt3(x) for x in unit]
          for row, unit in zip(mm(charge, tr(Q)), eye(8))]
bb = mm(rowmap, tr(rowmap))
# Charge is real orthogonal; B B^T has eigenvalues one and four.
assert mm(add(bb, scale(eye(8), -1)), add(bb, scale(eye(8), -4))) == \
       [[g.ZERO]*8 for _ in range(8)]


def complete_matrix(values):
    fine = kron([[values[i] * F(i == j) for j in range(2)] for i in range(2)], eye(4))
    lifted = add(fine, mm(tr(Q), Q))
    inv = inverse(lifted)
    retained = mm(C4, scale(add(eye(4), scale(mm(mm(Q, inv), tr(Q)), -1)), 3))
    mixed = mm(inv, tr(Q))
    contact = mm(inv, scale(charge, -1))
    out = [[g.ZERO]*12 for _ in range(12)]
    for i in range(4):
        for j in range(4):
            out[i][j] = g.Qsqrt3(retained[i][j])
    for i in range(8):
        for j in range(4):
            out[4+i][j] = g.SQRT3*mixed[i][j]
            out[j][4+i] = -out[4+i][j]
        for j in range(8):
            out[4+i][4+j] = g.Qsqrt3(contact[i][j])
    scalar_lift = [[values[i]*F(i == j) + F([3,4][i]*[3,4][j],25)
                   for j in range(2)] for i in range(2)]
    body = determinant(scalar_lift)**2/F(9)
    assert body > 0
    return {"inverse": inv, "matrix": out, "body": body,
            "polynomial": pf_coefficients(out)}


# A complete four-state algebraic fixture, not a physical gauge measure.
# All eight fine coordinates, four retained coordinates and eight original
# fine source tags are present. Three identical color copies give the full
# 24 fine / 12 retained coordinate tensor polynomial, without changing its
# common history or the normalized scalar factors.
states = list(itertools.product([0, 1], repeat=2))
fixtures = {s: complete_matrix([F(1,4) if bit == 0 else F(1) for bit in s])
            for s in states}
activities = {s: F(1,1024)**sum(s) * (F(3,2) if all(s) else F(1)) for s in states}
weights = {s: activities[s]*fixtures[s]["body"] for s in states}
total = sum(weights.values())
prob = {s: weights[s]/total for s in states}
assert all(p > 0 for p in prob.values()) and sum(prob.values()) == 1

# Exact complete congruences, at every history and each flip.
congruence_entries = 0
sensitivity_checks = 0
test_rows = [[F(i == j) for i in range(8)] for j in range(8)]
test_rows += [[F((i+1)*(-1)**i, 9) for i in range(8)], [F(1,3)]*8]
for s in states:
    for i in range(2):
        other = tuple(1-v if j == i else v for j, v in enumerate(s))
        dg = add(fixtures[other]["inverse"], scale(fixtures[s]["inverse"], -1))
        dk = add(fixtures[other]["matrix"], scale(fixtures[s]["matrix"], -1))
        congruence = mm(mm(tr(rowmap), mm(dg, scale(charge, -1))), rowmap)
        assert dk == congruence
        congruence_entries += 12*12
    for f in test_rows:
        for h in test_rows:
            lhs = F(0)
            for i in range(2):
                other = tuple(1-v if j == i else v for j, v in enumerate(s))
                dg = add(fixtures[other]["inverse"], scale(fixtures[s]["inverse"], -1))
                lhs += bilinear(f, dg, h)**2
            assert lhs <= F(156**4*26**2, 2)*normsq(f)*normsq(h)
            sensitivity_checks += 1


# Exact disjoint-support accounting at a common endpoint, including a
# negative control for incorrectly summing overlapping copies.
common = [F(i-3, 7) for i in range(8)]
assert normsq(common[:4]) + normsq(common[4:]) == normsq(common)
assert normsq(common) + normsq(common) > normsq(common)


# Exact conditional odds and the original conditional Dirichlet weights
# in the declared fixture (its weights are only algebraic test weights).
conditional = {}
for i in range(2):
    for bit in [0, 1]:
        low = tuple(0 if j == i else bit for j in range(2))
        high = tuple(1 if j == i else bit for j in range(2))
        conditional[(i, bit)] = weights[high]/(weights[low]+weights[high])
delta = max(p/(1-p) for p in conditional.values())
influence = [[F(0), abs(conditional[(1,1)]-conditional[(1,0)])],
             [abs(conditional[(0,1)]-conditional[(0,0)]), F(0)]]
assert max(sum(row) for row in influence) < F(1,2)
assert max(sum(col) for col in tr(influence)) < F(1,2)


def expectation(vals):
    return sum((prob[s]*vals[s] for s in states), F(0))


dirichlet_checks = 0
scalar_controls = []
for values in itertools.product(range(-1,2), repeat=4):
    vals = dict(zip(states, map(F, values)))
    mean = expectation(vals)
    var = expectation({s: (vals[s]-mean)**2 for s in states})
    form = F(0)
    for s in states:
        for i in range(2):
            other = tuple(1-v if j == i else v for j, v in enumerate(s))
            p = conditional[(i, s[1-i])]
            form += prob[s]*p*(1-p)*(vals[other]-vals[s])**2
    assert var <= 2*form
    dirichlet_checks += 1
    oscillations = []
    for i in range(2):
        oscillations.append(max(abs(vals[tuple(1-v if j == i else v
                                                  for j,v in enumerate(s))]-vals[s])
                                for s in states))
    scalar_controls.append((vals, mean, oscillations))

# The actual two-bit influences need not be symmetric. The proof uses
# their symmetric nonnegative majorant and its full classical inverse.
off_diagonal = max(influence[0][1], influence[1][0])
classical_inverse = inverse([[F(1), -off_diagonal], [-off_diagonal, F(1)]])
covariance_checks = 0
for fvals, fmean, fosc in scalar_controls:
    for hvals, hmean, hosc in scalar_controls:
        cov = expectation({s: fvals[s]*hvals[s] for s in states})-fmean*hmean
        bound = delta*bilinear(fosc, classical_inverse, hosc)
        assert abs(cov) <= bound
        covariance_checks += 1


# The entire normalized twelve-tag mixture and every connected coefficient.
mixture = g.add(*(g.scale(fixtures[s]["polynomial"], prob[s]) for s in states))
mean_matrix = [[sum((fixtures[s]["matrix"][i][j]*prob[s] for s in states), g.ZERO)
                for j in range(12)] for i in range(12)]
mean_action = {((1<<i)|(1<<j)): mean_matrix[i][j] for i in range(12)
               for j in range(i+1,12) if mean_matrix[i][j]}
connected = exterior_log(mixture, 12)
remainder = g.add(connected, g.scale(mean_action, -1))
assert all(k.bit_count() >= 4 for k in remainder)
assert any(k.bit_count() >= 6 for k in remainder)
assert g.exterior_exp(connected, 12) == mixture
assert pf_coefficients(mean_matrix) != mixture

# A retained full-source coefficient witnesses the remaining conditional
# mean covariance. Grouping one bit as external data does not make it zero.
retained_vals = {s: fixtures[s]["matrix"][0][1].rational for s in states}
retained_mean = expectation(retained_vals)
full_variance = expectation({s: (retained_vals[s]-retained_mean)**2 for s in states})
within, between = F(0), F(0)
for external in [0,1]:
    members = [s for s in states if s[0] == external]
    mass = sum(prob[s] for s in members)
    mean = sum(prob[s]*retained_vals[s] for s in members)/mass
    within += sum(prob[s]*(retained_vals[s]-mean)**2 for s in members)
    between += mass*(mean-retained_mean)**2
assert full_variance == within+between and between > 0
assert full_variance != within

quartic_checks = 0
for rows in itertools.combinations(range(12), 4):
    a,b,c,d = rows
    def cov(i,j,k,l):
        return sum((prob[s]*fixtures[s]["matrix"][i][j]*fixtures[s]["matrix"][k][l]
                    for s in states), g.ZERO) - mean_matrix[i][j]*mean_matrix[k][l]
    val = cov(a,b,c,d)-cov(a,c,b,d)+cov(a,d,b,c)
    assert connected.get(sum(1<<j for j in rows), g.ZERO) == val
    quartic_checks += 1

# Full unblocking recovers the original unsquared vacuum and top sources.
unblocking_coefficients = 0
for s in states:
    physical = g.scale(fixtures[s]["polynomial"], fixtures[s]["body"])
    unblocked = g.integrate_first_even(physical, 4)
    values = [F(1,4) if bit == 0 else F(1) for bit in s]
    invfine = kron([[F(i == j)/values[i] for j in range(2)] for i in range(2)], eye(4))
    rawcontact = mm(invfine, scale(charge, -1))
    expected = g.scale(pf_coefficients([[g.Qsqrt3(x) for x in row] for row in rawcontact]),
                       values[0]**2*values[1]**2)
    assert unblocked == expected
    assert unblocked.get(0, g.ZERO) == g.Qsqrt3(values[0]**2*values[1]**2)
    assert unblocked[(1<<8)-1] == g.ONE
    unblocking_coefficients += 1<<8

# Zero original-vacuum control, with all four zero modes saturated.
zero_inv = eye(4)
zero_retained = [[g.ZERO]*4 for _ in range(4)]
zero_joint = [[g.ZERO]*8 for _ in range(8)]
for i in range(4):
    for j in range(4):
        zero_joint[4+i][j] = g.SQRT3*F(i==j)
        zero_joint[j][4+i] = -zero_joint[4+i][j]
        zero_joint[4+i][4+j] = g.Qsqrt3(-C4[i][j])
zero_polynomial = g.scale(pf_coefficients(zero_joint), F(1,9))
zero_unblocked = g.integrate_first_even(zero_polynomial, 4)
assert zero_unblocked.get(0, g.ZERO) == g.ZERO
assert zero_unblocked == {(1<<4)-1: g.ONE}

# Incorrect normalization and contacts must change the full output.
wrong_prob = {s: activities[s]/sum(activities.values()) for s in states}
wrong_mixture = g.add(*(g.scale(fixtures[s]["polynomial"], wrong_prob[s]) for s in states))
assert wrong_mixture != mixture
assert g.scale(mixture, 9) != mixture
wrong_contact = [row[:] for row in fixtures[(0,0)]["matrix"]]
for i in range(4,12):
    for j in range(4,12):
        wrong_contact[i][j] = -wrong_contact[i][j]
assert pf_coefficients(wrong_contact) != fixtures[(0,0)]["polynomial"]

# Verify the complete remainder norm against the proved activation bound.
radius = F(1,1024)
assert F(160)*(12*radius)**2 <= F(1,4)
actual_norm_upper = coefficient_norm_bound(remainder, radius)
rhs = F(192,85)*156**4*26**2*delta*(12*radius)**4
assert actual_norm_upper <= rhs

# Exact constants and the geometric-grid estimate in the proof.
assert F(159,640) < F(1,4)
assert F(1,2)/(1-F(1,12)) == F(6,11)
assert F(6,11)/16 == F(3,88)
assert F(6,11)/(1-F(3,88)) == F(48,85)
assert F(48,85)*4 == F(192,85)
assert 4**2 * F(156**4*26**2,2) * 2 == 16*156**4*26**2
assert 2*1199 == 2398
assert 2*F(1,2**1152) == F(1,2**1151)
grid_checks = 0
for den in range(2,65):
    t = F(1,den)
    exact = ((1+t)/(1-t))**4-1
    assert exact == 8*t*(1+t*t)/(1-t)**4
    assert exact <= 160*t
    grid_checks += 1
for n in range(2,65):
    assert factorial(n) >= 2*3**(n-2)

# The existing all-source elementary fixtures retain every charge pair
# and their exact scalar normalization; these are independent controls.
prior_controls = [g.check_complete_fixture(F(0), F(1)),
                  g.check_complete_fixture(F(1,4), F(1))]

result = {
    "status": "PASS",
    "arithmetic": "exact rational and Q(sqrt(3)); no floating point",
    "pinned_inputs": len(manifest["inputs"]),
    "complete_four_state_histories": len(states),
    "complete_joint_tags_per_explicit_fixture": 12,
    "complete_coefficients_per_history": 1<<12,
    "connected_coefficients_checked_by_exact_reexponentiation": 1<<12,
    "connected_nonzero_degrees": sorted(set(k.bit_count() for k in connected)),
    "quartic_covariance_identity_checks": quartic_checks,
    "full_congruence_entries_checked": congruence_entries,
    "nonextensive_sensitivity_checks": sensitivity_checks,
    "conditional_dirichlet_checks": dirichlet_checks,
    "complete_unblocking_coefficients_checked": unblocking_coefficients,
    "zero_vacuum_saturation": "all four zero modes retained; original top source is exactly one",
    "negative_controls_detected": 6,
    "classical_covariance_resolvent_checks": covariance_checks,
    "remaining_conditional_mean_covariance": str(between),
    "geometric_grid_checks": grid_checks,
    "fixture_conditional_odds_upper": str(delta),
    "complete_remainder_norm_rational_upper": str(actual_norm_upper),
    "activation_bound_rational_rhs": str(rhs),
    "prior_complete_source_controls": prior_controls,
    "scope": "finite algebraic controls only; original conditional gauge law and uniform analytic bounds are proved in the note and pinned inputs",
}
print(json.dumps(result, indent=2, sort_keys=True))

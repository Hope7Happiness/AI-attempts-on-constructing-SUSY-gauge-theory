#!/usr/bin/env python3
"""Exact finite controls for actual_fiber_local_mass_connected.md.

Uses only the standard library and the pinned adjacent full-source checker.
The probability mixtures below are algebraic fixtures, not physical Haar
integrations. All finite identities are exact in Q(sqrt(3)).
"""
import argparse
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from math import comb, factorial
from pathlib import Path
import sys


parser = argparse.ArgumentParser()
parser.add_argument("--input-root", type=Path, default=Path(__file__).parent)
args = parser.parse_args()
manifest = json.loads((Path(__file__).parent /
                       "actual_fiber_local_mass_connected_inputs.json").read_text())
for item in manifest["inputs"]:
    source_path = args.input_root / Path(item["path"]).name
    source_bytes = source_path.read_bytes()
    source_hash = hashlib.sha1(b"blob " + str(len(source_bytes)).encode() +
                              b"\0" + source_bytes).hexdigest()
    assert source_hash == item["git_blob"], "Pinned input changed: " + item["path"]
input_path = args.input_root / "all_source_first_lift_envelope_check.py"
raw = input_path.read_bytes()
assert hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == \
    "544ed6d9f78a37e6d56772f15bcbb805ded9e26a", "Pinned input changed"
spec = importlib.util.spec_from_file_location("pinned_complete_source", input_path)
g = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = g
spec.loader.exec_module(g)


def ident(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def trans(a):
    return [list(row) for row in zip(*a)]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def ma(a, b):
    return [[x + y for x, y in zip(r, s)] for r, s in zip(a, b)]


def ms(a, s):
    return [[s * x for x in row] for row in a]


def inverse(a):
    n = len(a)
    out = [list(row) + eye for row, eye in zip(a, ident(n))]
    for k in range(n):
        pivot = next(i for i in range(k, n) if out[i][k])
        out[k], out[pivot] = out[pivot], out[k]
        v = out[k][k]
        out[k] = [x / v for x in out[k]]
        for i in range(n):
            if i != k:
                v = out[i][k]
                out[i] = [x - v * y for x, y in zip(out[i], out[k])]
    ans = [row[n:] for row in out]
    assert mm(a, ans) == ident(n)
    return ans


def pf4(a):
    assert ma(a, trans(a)) == [[F(0)] * 4 for _ in range(4)]
    return a[0][1]*a[2][3] - a[0][2]*a[1][3] + a[0][3]*a[1][2]


C = [[F(0), F(1), F(0), F(0)],
     [F(-1), F(0), F(0), F(0)],
     [F(0), F(0), F(0), F(1)],
     [F(0), F(0), F(-1), F(0)]]
Q = [[F(3, 5), F(0), F(4, 5), F(0)],
     [F(0), F(3, 5), F(0), F(4, 5)]]
J = [[F(0), F(1)], [F(-1), F(0)]]
P = mm(trans(Q), Q)
assert mm(Q, trans(Q)) == ident(2)
assert mm(Q, C) == mm(J, Q)


def half_circle(t):
    K = [[F(0), F(0), F(0), t],
         [F(0), F(0), t, F(0)],
         [F(0), -t, F(0), F(0)],
         [-t, F(0), F(0), F(0)]]
    out = inverse(ma(ident(4), K))
    assert ma(out, trans(out)) == ms(mm(trans(out), out), 2)
    assert mm(trans(out), C) == mm(C, out)
    chir = [[F(0)]*4 for _ in range(4)]
    for i, s in enumerate([1, -1, 1, -1]):
        chir[i][i] = F(s)
    assert trans(out) == mm(mm(chir, out), chir)
    return out


def profile(d, a, b):
    roots = [a, a, b, b]
    return [[(F(i == j) * (1 - roots[i]**2))
             + roots[i] * d[i][j] * roots[j]
             for j in range(4)] for i in range(4)]


def complete_gaussian(d):
    """Every coefficient in all 6 external tags, with all 4 fine fields."""
    chi = [g.generator(i) for i in range(2)]
    eta = [g.generator(2+i) for i in range(4)]
    lam = [g.generator(6+i) for i in range(4)]
    cd = mm(C, d)
    physical = g.add(*(g.scale(g.wedge(lam[i], lam[j]), cd[i][j])
                       for i in range(4) for j in range(i+1, 4)))
    original_sources = g.add(*(g.wedge(eta[i], lam[i]) for i in range(4)))
    mean = [g.scale(g.add(*(g.scale(lam[j], Q[i][j]) for j in range(4))),
                    g.ONE/g.SQRT3) for i in range(2)]
    centered = [g.add(chi[i], g.scale(mean[i], -1)) for i in range(2)]
    kernel = g.scale(g.wedge(centered[0], centered[1]), 3)
    direct = g.scale(g.integrate_last(g.exterior_exp(
        g.add(physical, original_sources, kernel), 10), 6, 4), F(1, 3))
    L = ma(d, P)
    G = inverse(L)
    p = pf4(mm(C, L))
    assert p > 0
    retained = ma(ident(2), ms(mm(mm(Q, G), trans(Q)), -1))
    retained_action = g.scale(g.wedge(chi[0], chi[1]),
                              3 * mm(J, retained)[0][1])
    mixed = mm(G, trans(Q))
    mixed_action = g.add(*(g.scale(g.wedge(eta[i], chi[j]),
                                    g.SQRT3*mixed[i][j])
                            for i in range(4) for j in range(2)))
    contact = mm(G, ms(C, -1))
    contact_action = g.add(*(g.scale(g.wedge(eta[i], eta[j]), contact[i][j])
                            for i in range(4) for j in range(i+1, 4)))
    source_action = g.add(retained_action, mixed_action, contact_action)
    complete = g.scale(g.exterior_exp(source_action, 6), p/F(3))
    for mask in range(64):
        assert direct.get(mask, g.ZERO) == complete.get(mask, g.ZERO)
    original = g.integrate_last(g.exterior_exp(g.add(physical, original_sources), 10), 6, 4)
    original = {mask >> 2: val for mask, val in original.items()}
    assert g.integrate_first_even(direct, 2) == original
    assert original.get(0, g.ZERO) == g.Qsqrt3(pf4(cd))
    assert original[(1 << 4)-1] == g.ONE
    assert direct[60] == g.Qsqrt3(F(1, 3))
    assert direct[63] == g.ONE
    assert g.scale(complete, 3) != direct
    wrong_contact = g.scale(g.exterior_exp(g.add(
        retained_action, mixed_action, g.scale(contact_action, -1)), 6), p/F(3))
    assert wrong_contact != direct
    wrong_mixed = g.scale(g.exterior_exp(g.add(
        retained_action, g.scale(mixed_action, -1), contact_action), 6), p/F(3))
    assert wrong_mixed != direct
    return {"body": p/F(3), "retained_pair": 3*mm(J, retained)[0][1],
            "physical_body": pf4(cd)}


def exterior_log(p, count):
    assert p.get(0) == g.ONE
    u = g.add(p, {0: -g.ONE})
    term = {0: g.ONE}
    out = {}
    for n in range(1, count+1):
        term = g.wedge(term, u)
        if not term:
            return out
        out = g.add(out, g.scale(term, F((-1)**(n+1), n)))
    assert not g.wedge(term, u)
    return out


fixtures = [half_circle(F(2, 3)), half_circle(F(3, 4)),
            [[F(i == j and i >= 2) for j in range(4)] for i in range(4)]]
results = []
base_outputs = []
for d in fixtures:
    base_outputs.append(complete_gaussian(d))
    for a, b in [(F(1), F(1)), (F(1), F(1, 2)), (F(3, 4), F(3, 4))]:
        p = profile(d, a, b)
        results.append(complete_gaussian(p))
    local_mark = [[F(i == j and i < 2) for j in range(4)] for i in range(4)]
    if d != fixtures[-1]:
        assert mm(d, local_mark) != mm(local_mark, d)
        assert profile(d, F(1, 2), F(1)) != ma(d, ms(local_mark, F(3, 4)))

# The two histories have six complete charge-pair factors. They therefore
# contain all 24 fine coordinates and all 12 retained coordinates. The common
# history weights use the sixth power of the exact normalized scalar body.
a, b = results[2], results[5]
prob = a["body"]**6 / (a["body"]**6 + 2*b["body"]**6)
aa, bb = a["retained_pair"], b["retained_pair"]
assert aa != bb and 0 < prob < 1
moments = [prob*aa**n + (1-prob)*bb**n for n in range(7)]
cumulants = [F(0)]*7
for n in range(1, 7):
    cumulants[n] = moments[n] - sum(F(comb(n-1, j-1))*cumulants[j]*moments[n-j]
                                   for j in range(1, n))
poly = {}
for subset in range(64):
    mask = sum(3 << (2*i) for i in range(6) if subset & (1 << i))
    poly[mask] = g.Qsqrt3(moments[subset.bit_count()])
connected = exterior_log(poly, 12)
for subset in range(1, 64):
    mask = sum(3 << (2*i) for i in range(6) if subset & (1 << i))
    assert connected.get(mask, g.ZERO) == g.Qsqrt3(cumulants[subset.bit_count()])
assert cumulants[2] == prob*(1-prob)*(aa-bb)**2 > 0
assert cumulants[3] == prob*(1-prob)*(1-2*prob)*(aa-bb)**3
assert cumulants[4] == prob*(1-prob)*(1-6*prob*(1-prob))*(aa-bb)**4
assert any(cumulants[k] for k in range(3, 7))

h = F(1, 64)
delta = 6*max(abs(aa-moments[1]), abs(bb-moments[1]))*h*h
assert delta <= F(1, 2)
remainder_norm = sum(F(comb(6, k))*abs(cumulants[k])*h**(2*k) for k in range(2, 7))
assert remainder_norm <= F(12, 17)*delta**2
exact_mean = g.add(*(g.scale(g.wedge(g.generator(2*i), g.generator(2*i+1)), moments[1])
                     for i in range(6)))
assert g.exterior_exp(exact_mean, 12) != poly, "Gaussian replacement must fail"
assert connected != g.add(connected, g.scale(exact_mean, -1)), "Mean subtraction matters"

# Full 12-coordinate-per-site local Pfaffian ratios, including a zero-mass
# original vacuum-null fixture. These are exact sample checks, not a proof
# of the polydisc inequalities.
ratio_checks = 0
for d in fixtures:
    for root in [F(1), F(3, 4)]:
        baseline = profile(d, root, root)
        p0 = pf4(mm(C, ma(baseline, P)))**6
        for marked in [1, 2]:
            n = 4096
            reduced = root*F(n*n-1, n*n+1)
            r = root*root-reduced*reduced
            assert r <= F(1, 2**20*marked)
            changed = profile(d, reduced, root if marked == 1 else reduced)
            p1 = pf4(mm(C, ma(changed, P)))**6
            assert abs(p1/p0-1) <= F(1, 127)
            ratio_checks += 1
    root = F(3, 4)
    m = 1-root*root
    baseline = profile(d, root, root)
    p0 = pf4(mm(C, baseline))**6
    assert p0 > 0
    for marked in [1, 2]:
        n = 256
        reduced = root*F(n*n-1, n*n+1)
        r = root*root-reduced*reduced
        assert r <= m/F(2**10*marked)
        changed = profile(d, reduced, root if marked == 1 else reduced)
        p1 = pf4(mm(C, changed))**6
        assert abs(p1/p0-1) <= F(1, 15)
        ratio_checks += 1

# Exact rational margins used in the analytic proof.
assert F(936, 2**20) <= F(1, 1024)
assert F(156*1024, 1023) < 157
assert F(156*72, 2)*(F(1024, 1023)) < 5632
assert F(5632, 2**20) < F(1, 128)
assert 157*6*156 == 146952
assert 4*146952 == 587808 < 2**20
assert F(128, 127)/F(126, 127) == F(64, 63)
assert F(64, 441)/(1-F(64, 441)) == F(64, 377)
assert 1/(1-F(64, 441)) == F(441, 377)
assert F(159, 1280) < F(1, 8)
assert F(159, 640) < F(1, 4)
assert F(12, 17)/16 == F(3, 68)
assert F(36*128, 127*1024) < F(1, 16)
assert F(6, 1024) <= F(1, 128)
assert F(16, 15)/F(14, 15) == F(8, 7)
assert F(8, 49)/(1-F(8, 49)) == F(8, 41)
assert F(12, 17)/64 == F(3, 272)
for n in range(2, 25):
    assert factorial(n) >= 2*3**(n-2)
    assert factorial(2*n) >= 2**n

receipt = {
    "status": "PASS",
    "arithmetic": "exact rational and Q(sqrt(3)); no floating point",
    "pinned_input_blob": "544ed6d9f78a37e6d56772f15bcbb805ded9e26a",
    "all_pinned_source_blobs_verified": len(manifest["inputs"]),
    "complete_gaussian_fixtures": 12,
    "all_external_coefficients_per_fixture": 64,
    "complete_gaussian_coefficients_checked": 768,
    "normalization_and_contact_negative_controls": 36,
    "full_site_multiplicity": "six charge pairs, 12 spin/color coordinates per site",
    "positive_common_history_mixture_coefficients": 64,
    "full_mixture_body": "sixth power of each original normalized lifted Pfaffian",
    "generated_even_degrees_checked": [2, 4, 6, 8, 10, 12],
    "complete_mixture_nongaussian_remainder_bound": "12 delta^2 / 17",
    "local_mass_pfaffian_ratio_checks": ratio_checks,
    "original_vacuum_null_fixture_retained": True,
    "all_source_saturation_and_normalized_kernel_retained": True,
    "first_fiber_mass_radius": "1/(2^20 |S|)",
    "physical_positive_mass_radius": "m/(2^10 |S|)",
    "first_fiber_connected_norm": "64/377",
    "first_fiber_nongaussian_norm": "3/68",
    "physical_positive_mass_connected_norm": "8/41",
    "physical_positive_mass_nongaussian_norm": "3/272",
    "scope": "Finite exact algebra and constant checks; no physical Haar integration, continuum proof, or grade change."
}
print(json.dumps(receipt, indent=2, sort_keys=True))

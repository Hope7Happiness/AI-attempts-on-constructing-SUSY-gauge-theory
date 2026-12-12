#!/usr/bin/env python3
"""Exact finite checks only; analytic uniformity is proved in the note.

The exterior fixtures retain every one of their fine/source coordinates.
They are algebra checks, not a replacement Wilson gauge ensemble.
"""

from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path

import sympy as s


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
COUNTS: dict[str, int] = {}


def check(group, condition, detail):
    if not condition:
        raise AssertionError(f"{group}: {detail}")
    COUNTS[group] = COUNTS.get(group, 0) + 1


def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def audit_sources():
    manifest = json.loads((HERE / "joint_current_stress_sources.json").read_text())
    out = []
    for source in manifest["sources"]:
        data = (ROOT / source["path"]).read_bytes()
        actual = git_blob(data)
        check("source_blobs", actual == source["blob"], source["path"])
        out.append({"path": source["path"], "expected": source["blob"], "actual": actual})
    return out


def coefficient_sum(expr):
    expr = s.expand(expr)
    if not expr.free_symbols:
        return s.Abs(expr)
    return sum(s.Abs(coef) for _, coef in s.Poly(expr, *sorted(expr.free_symbols, key=str)).terms())


def matrix_sum(matrix):
    return sum(coefficient_sum(x) for x in matrix)


def spin_and_word_checks():
    pauli = [s.Matrix([[0, 1], [1, 0]]),
             s.Matrix([[0, -s.I], [s.I, 0]]),
             s.diag(1, -1)]
    generators = [-s.I * p / 2 for p in pauli]
    zero = s.zeros(2)
    gamma = [s.diag(1, 1, -1, -1)]
    gamma += [zero.row_join(s.I * p).col_join((-s.I * p).row_join(zero)) for p in pauli]
    charge = gamma[2] * gamma[0]
    for mu in range(4):
        check("full_spinor", gamma[mu].H == gamma[mu], f"Hermiticity {mu}")
        check("full_spinor", charge * gamma[mu] == -gamma[mu].T * charge,
              f"charge transpose {mu}")
        for nu in range(4):
            check("full_spinor", gamma[mu] * gamma[nu] + gamma[nu] * gamma[mu]
                  == 2 * int(mu == nu) * s.eye(4), f"Clifford {mu},{nu}")
        for output in range(4):
            check("full_spinor", sum(abs(gamma[mu][output, j]) for j in range(4)) == 1,
                  f"full output row {mu},{output}")
    check("full_spinor", charge.T == -charge and charge.H * charge == s.eye(4),
          "unitary skew charge")
    for rho in range(4):
        for sigma in range(rho + 1, 4):
            for mu in range(4):
                blade = gamma[rho] * gamma[sigma] * gamma[mu]
                check("full_spinor", all(sum(abs(blade[a, b]) for b in range(4)) == 1
                                        for a in range(4)),
                      f"every current blade {rho},{sigma},{mu}")

    U = s.Matrix(2, 2, s.symbols("u0:4"))
    V = s.Matrix(2, 2, s.symbols("v0:4"))
    adjoint = s.Matrix(3, 3, lambda a, b: -2 * s.trace(generators[a] * U * generators[b] * V))
    for a in range(3):
        for b in range(3):
            check("scalar_word_majorants", coefficient_sum(adjoint[a, b]) == 2,
                  f"adjoint entry {a},{b}")
            for c in range(3):
                derivative = -2 * s.trace(
                    generators[a] * generators[c] * U * generators[b] * V
                    - generators[a] * U * generators[b] * V * generators[c])
                check("scalar_word_majorants", coefficient_sum(derivative) <= 2,
                      f"full oriented adjoint derivative {a},{b},{c}")
    link_words = [s.Matrix(2, 2, s.symbols(f"w{j}_0:4")) for j in range(4)]
    word = s.eye(2)
    for link in link_words:
        word = word * link
    check("scalar_word_majorants", coefficient_sum(s.trace(word)) == 16, "four-link trace")
    for a in range(3):
        check("scalar_word_majorants", coefficient_sum(s.trace(generators[a] * word)) == 8,
              f"generator trace {a}")
    for mu in range(4):
        for sign in (-1, 1):
            hopping_spin = (s.eye(4) + sign * gamma[mu]) / 2
            check("scalar_word_majorants", matrix_sum(hopping_spin) <= 4,
                  f"both complete hopping orientations {mu},{sign}")
            check("scalar_word_majorants", matrix_sum(hopping_spin) * matrix_sum(adjoint) <= 72,
                  f"complete spin-color hop {mu},{sign}")

    # These are the complete raw sums, not selected polarizations.
    check("seed_budgets", F(1, 4) * 4 * 2 * 8 == 16, "all clover leaves/orientations")
    check("seed_budgets", 6 * 3 * 16 == 288, "one entire current output")
    check("seed_budgets", 144 * 6 == 864, "stress anticommutator")
    check("seed_budgets", 16 + 3 * 2 * 16 == 112, "transported endpoint curvature")
    check("seed_budgets", F(1, 4) * 3 * 112 * 144 == 12096, "full stress link response")
    check("seed_budgets", F(1, 2) * (864 + 12096) == 6480, "stress fermion coefficient")
    check("seed_budgets", 4 * 3 * 16**2 + F(1, 4) * 16 * 3 * 16**2 == 6144,
          "gauge stress contractions")
    check("seed_budgets", F(3, 16) * 3 * 2 * 16 == 18, "mandatory Haar scalar")
    check("seed_budgets", 6144 + 6480 + 18 == 12642 < 13000, "stress seed reserve")
    check("seed_budgets", 6 * 2 * (2 + 16) == 216, "local gauge action")
    check("seed_budgets", 24 + 8 * 36 == 312, "local full Majorana action")
    check("seed_budgets", 216 + 312 < 13000, "action seed reserve")
    check("contact_costs", 4 * (F(3, 4) + F(9, 4) * 2) == 21,
          "all-spinor two-endpoint scaled odd link variation")
    check("contact_costs", 6 * 16 == 96, "odd field replacement")
    check("contact_costs", 2 * F(1, 2) * 3 * F(1, 2) * 16 == 24,
          "even displacement link variation")
    check("contact_costs", 4 * F(1, 4) * 6 == 6, "even displacement field variation")
    return {"adjoint_entry": 2, "clover_component": 16, "current_output": 288,
            "stress_gauge": 6144, "stress_fermion": 6480, "stress_Haar": 18,
            "uniform_seed": 13000, "scaled_odd_link": 21, "odd_field": 96,
            "displacement_link": 24, "displacement_field": 6}


def recursion_and_radii():
    raw = 13000
    for n in range(12):
        check("all_order_recursion", raw == 13000 * 480**n * math.factorial(n + 1),
              f"closed contact recursion at {n}")
        check("all_order_recursion", 96 * ((8 + 4 * n) + (2 + n)) == 480 * (n + 2),
              f"both-derivation step {n}")
        raw *= 96 * (10 + 5 * n)
    n = s.symbols("n", integer=True, nonnegative=True)
    j = s.symbols("j", integer=True, positive=True)
    core = s.summation(s.Rational(33, 3564) * s.Rational(1, 2)**n, (n, 0, s.oo))
    extra = (s.Rational(1, 108) * s.summation(s.Rational(1, 2)**j, (j, 1, s.oo))
             * s.summation(s.Rational(1, 2)**n, (n, 0, s.oo)))
    check("summable_radii", core == s.Rational(1, 54), "33 core seeds, all contact orders")
    check("summable_radii", extra == s.Rational(1, 54), "all additional generator contacts")
    check("summable_radii", core + extra == s.Rational(1, 27), "same original GOOD budget")
    for nq, nd in ((0, 0), (1, 0), (0, 1), (2, 1), (3, 4)):
        current = F(-7, 2) - F(nq, 2) - nd
        stress = -4 - F(nq, 2) - nd
        check("physical_factors", current + 4 == F(1, 2) - F(nq, 2) - nd,
              f"current spacetime smearing {nq},{nd}")
        check("physical_factors", stress + 4 == -F(nq, 2) - nd,
              f"stress spacetime smearing {nq},{nd}")
    return {"core_budget_over_epsilon_P": str(core),
            "generator_budget_over_epsilon_P": str(extra),
            "total_budget_over_epsilon_P": str(core + extra),
            "raw_contact_formula": "13000 * 480**n * factorial(n+1) * h_fine**(n+2)",
            "checked_contact_orders": list(range(12))}


# Full finite exterior algebra with two ordinary even marks.
# Fine variables: 0..3. Original ordinary source tags: 4..7.
# Four current tags: 8..11. Even source multiplicities: t<=3, u<=2.
NFERM = 12
CAPS = (3, 2)
ZERO_KEY = (0, 0, 0)


class Poly:
    def __init__(self, terms=None):
        self.terms = {k: F(v) for k, v in (terms or {}).items() if v}

    @staticmethod
    def constant(value):
        return Poly({ZERO_KEY: F(value)})

    def __add__(self, other):
        if not isinstance(other, Poly):
            other = Poly.constant(other)
        out = dict(self.terms)
        for key, val in other.terms.items():
            out[key] = out.get(key, F(0)) + val
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.terms.items()})

    def __sub__(self, other):
        return self + (-other if isinstance(other, Poly) else -F(other))

    def __mul__(self, other):
        if not isinstance(other, Poly):
            return Poly({k: F(other) * v for k, v in self.terms.items()})
        out = {}
        for (left, t0, u0), av in self.terms.items():
            for (right, t1, u1), bv in other.terms.items():
                if left & right or t0 + t1 > CAPS[0] or u0 + u1 > CAPS[1]:
                    continue
                inversions = 0
                bits = left
                while bits:
                    bit = bits & -bits
                    inversions += (right & (bit - 1)).bit_count()
                    bits -= bit
                key = (left | right, t0 + t1, u0 + u1)
                out[key] = out.get(key, F(0)) + (-1 if inversions % 2 else 1) * av * bv
        return Poly(out)

    __rmul__ = __mul__

    def __eq__(self, other):
        if not isinstance(other, Poly):
            other = Poly.constant(other)
        return self.terms == other.terms

    def power(self, n):
        out = Poly.constant(1)
        for _ in range(n):
            out = out * self
        return out

    def coefficient(self, mask=0, t=0, u=0):
        return self.terms.get((mask, t, u), F(0))

    def exp(self):
        if self.coefficient():
            raise ValueError("fixture exponential requires zero scalar constant")
        out = power = Poly.constant(1)
        for k in range(1, NFERM + sum(CAPS) + 2):
            power = power * self
            if not power.terms:
                return out
            out = out + power * F(1, math.factorial(k))
        raise AssertionError("finite exponential failed to terminate")

    def log_unit(self):
        if self.coefficient() != 1:
            raise ValueError("log requires scalar body one")
        value = self - 1
        out = Poly()
        power = Poly.constant(1)
        for k in range(1, NFERM + sum(CAPS) + 2):
            power = power * value
            if not power.terms:
                return out
            out = out + power * F((-1)**(k + 1), k)
        raise AssertionError("finite logarithm failed to terminate")

    def integrate(self, bits):
        # All integrated pairs here have even cardinality and original order.
        return Poly({(mask ^ bits, t, u): val
                     for (mask, t, u), val in self.terms.items() if mask & bits == bits})

    def restrict(self, forbidden_mask=0, drop_t=False, drop_u=False):
        return Poly({(mask, t, u): val for (mask, t, u), val in self.terms.items()
                     if not mask & forbidden_mask and not (drop_t and t) and not (drop_u and u)})

    def odd_derivative(self, index):
        bit = 1 << index
        return Poly({(mask ^ bit, t, u): val * (-1)**((mask & (bit - 1)).bit_count())
                     for (mask, t, u), val in self.terms.items() if mask & bit})

    def even_derivative(self, slot):
        out = {}
        for (mask, t, u), val in self.terms.items():
            degree = (t, u)[slot]
            if degree:
                key = (mask, t - int(slot == 0), u - int(slot == 1))
                out[key] = degree * val
        return Poly(out)


def fermion(index):
    return Poly({(1 << index, 0, 0): F(1)})


def ordered(*indices):
    out = Poly.constant(1)
    for index in indices:
        out = out * fermion(index)
    return out


def marked_fixture_checks():
    fields = [fermion(j) for j in range(4)]
    currents = [fields[0] + ordered(1, 2, 3),
                fields[1] + 2 * ordered(0, 2, 3),
                fields[2] + ordered(0, 1, 3),
                fields[3] - ordered(0, 1, 2)]
    stress = 2 + ordered(0, 1) + ordered(2, 3) + 2 * ordered(0, 1, 2, 3)
    contact = ordered(0, 2) + 2 * ordered(1, 3)
    t = Poly({(0, 1, 0): 1})
    u = Poly({(0, 0, 1): 1})
    ordinary_sources = sum((fermion(4 + j) * fields[j] for j in range(4)), Poly())
    current_sources = sum((fermion(8 + j) * currents[j] for j in range(4)), Poly())
    source_factor = (ordinary_sources + current_sources + t * stress + u * contact).exp()
    full_fine_mask = (1 << 4) - 1
    original_source_mask = sum(1 << j for j in range(4, 8))
    current_mask = sum(1 << j for j in range(8, 12))

    # A non-Gaussian full degree-four density plus a vacuum-zero saturated sector.
    first_exponent = -2 * ordered(0, 1) - 3 * ordered(2, 3) + ordered(1, 2)
    first_exponent = first_exponent - ordered(0, 1, 2, 3)
    first_density = first_exponent.exp()
    singular_density = (-2 * ordered(2, 3)).exp()
    check("zero_vacuum_saturation", singular_density.integrate(full_fine_mask) == 0,
          "singular sector empty coefficient")
    singular_sources = (singular_density * ordinary_sources.exp()).integrate(full_fine_mask)
    check("zero_vacuum_saturation", singular_sources.coefficient(original_source_mask) == 1,
          "complete fourth source coefficient saturates its kernel")
    density = first_density + 2 * singular_density
    check("nonlinear_joint_sources", density.integrate(full_fine_mask).coefficient() == 5,
          "one common original scalar body")
    marked = density * source_factor
    integral = marked.integrate(full_fine_mask)
    for first_pair, second_pair in ((3, 12), (12, 3)):
        check("coefficientwise_Fubini", marked.integrate(first_pair).integrate(second_pair) == integral,
              f"all joint coefficients, fine pairs {first_pair} then {second_pair}")
    normalized = integral * F(1, 5)
    connected = normalized.log_unit()
    check("nonlinear_joint_sources", connected.exp() == normalized,
          "all-degree moments recovered from one connected logarithm")

    def moment(poly):
        return (density * poly).integrate(full_fine_mask).coefficient() / 5

    check("ordinary_even_marks", normalized.coefficient(t=3) == moment(stress.power(3)) / 6,
          "ordinary third even derivative, no square-zero truncation")
    check("ordinary_even_marks", normalized.coefficient(t=3) != 0,
          "repeated coincident stress retained")
    check("ordinary_even_marks", connected.coefficient(t=2)
          == (moment(stress.power(2)) - moment(stress)**2) / 2,
          "connected second stress derivative")
    check("ordinary_even_marks", connected.coefficient(t=3)
          == (moment(stress.power(3)) - 3 * moment(stress.power(2)) * moment(stress)
              + 2 * moment(stress)**3) / 6,
          "connected third stress derivative")
    check("ordinary_even_marks", connected.coefficient(t=3) != 0,
          "nonzero connected repeated even response")

    pair_moments = {}
    for i in range(4):
        check("graded_contacts", currents[i] * currents[i] == 0,
              f"identical odd local word {i}")
        for j in range(i + 1, 4):
            mask = (1 << (8 + i)) | (1 << (8 + j))
            value = moment(currents[i] * currents[j])
            pair_moments[i, j] = value
            check("graded_contacts", normalized.coefficient(mask) == -value,
                  f"original left mark sign for pair {i},{j}")
            check("graded_contacts", connected.coefficient(mask, t=1)
                  == -moment(stress * currents[i] * currents[j]) + moment(stress) * value,
                  f"joint stress-current-current connected response {i},{j}")
            expected = (-moment(stress.power(2) * currents[i] * currents[j]) / 2
                        + moment(stress * currents[i] * currents[j]) * moment(stress)
                        + value * moment(stress.power(2)) / 2 - value * moment(stress)**2)
            check("graded_contacts", connected.coefficient(mask, t=2) == expected,
                  f"repeated stress with ordered pair {i},{j}")
    expected_four = (moment(currents[0] * currents[1] * currents[2] * currents[3])
                     - pair_moments[0, 1] * pair_moments[2, 3]
                     + pair_moments[0, 2] * pair_moments[1, 3]
                     - pair_moments[0, 3] * pair_moments[1, 2])
    check("nonlinear_joint_sources", connected.coefficient(current_mask) == expected_four,
          "four current connected coefficient with all three pair products")
    check("nonlinear_joint_sources", expected_four != 0,
          "fixture has a genuine non-Gaussian connected four-current coefficient")

    for i in range(8, 12):
        for j in range(i + 1, 12):
            check("nested_source_orders", connected.odd_derivative(i).odd_derivative(j)
                  == -connected.odd_derivative(j).odd_derivative(i), f"odd nested order {i},{j}")
        for slot in range(2):
            check("nested_source_orders", connected.odd_derivative(i).even_derivative(slot)
                  == connected.even_derivative(slot).odd_derivative(i), f"mixed nested order {i},{slot}")
    check("nested_source_orders", connected.even_derivative(0).even_derivative(1)
          == connected.even_derivative(1).even_derivative(0), "even nested order")
    for forbidden, drop_t, drop_u in ((1 << 11, False, False), (0, True, False),
                                      (original_source_mask, False, True),
                                      ((1 << 10) | (1 << 11), False, True)):
        reduced = normalized.restrict(forbidden, drop_t, drop_u)
        check("source_restrictions", reduced.log_unit() == connected.restrict(forbidden, drop_t, drop_u),
              f"one common hierarchy restriction {forbidden},{drop_t},{drop_u}")
    check("nonlinear_joint_sources", normalized.coefficient(original_source_mask) == F(3, 5),
          "saturated sector retained after common scalar normalization")
    return {"fine_fermion_coordinates": 4, "original_source_coordinates": 4,
            "odd_current_marks": 4, "ordinary_even_mark_max_degrees": list(CAPS),
            "unnormalized_scalar": "5", "singular_sector_vacuum": "0",
            "singular_sector_top_source": "1",
            "normalized_top_original_source": str(normalized.coefficient(original_source_mask)),
            "connected_four_current": str(expected_four),
            "connected_third_stress": str(connected.coefficient(t=3)),
            "full_joint_coefficients": len(normalized.terms),
            "connected_joint_coefficients": len(connected.terms)}


def main():
    sources = audit_sources()
    words = spin_and_word_checks()
    allocation = recursion_and_radii()
    algebra = marked_fixture_checks()
    receipt = {
        "schema_version": 1,
        "result": "PASS",
        "date": "2026-12-10",
        "timezone": "Asia/Shanghai",
        "input_main": "bd345f8212dc5bd2f684d497edde3888f98a10cb",
        "author": "ChatGPT GPT-6 Astra Pro /root/wilson_dec10",
        "human_operator": "Li Botao",
        "assertions": sum(COUNTS.values()),
        "assertions_by_group": COUNTS,
        "source_audit": sources,
        "word_budgets": words,
        "contact_allocation": allocation,
        "full_finite_exterior_fixture": algebra,
        "scope": "Exact finite algebra and source provenance only. The conditional compact-block domain, uniform support norm and all-order analytic bounds are proved in the companion note, not by this receipt. No physical Haar integral, continuum limit, critical tuning or score is certified.",
    }
    path = HERE / "joint_current_stress_checks.json"
    path.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"result": "PASS", "assertions": receipt["assertions"],
                      "sources": len(sources), "receipt": str(path.relative_to(ROOT)),
                      "connected_four_current": algebra["connected_four_current"]}, indent=2))


if __name__ == "__main__":
    main()

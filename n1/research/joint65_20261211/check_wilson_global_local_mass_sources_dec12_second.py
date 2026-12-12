"""Exact finite diagnostics for the joint global/local Wilson mass domain.

These full finite matrices test coefficient algebra and constants. They do
not integrate physical gauge fields or establish uniform analytic estimates.
"""

from collections import Counter
from fractions import Fraction
from hashlib import sha1, sha256
from itertools import product
from math import comb, factorial
from pathlib import Path
import json


COUNTS = Counter()
ZERO = (0, 0)
ONE = (1, 0)
PHASES = ((1, 0), (0, 1), (-1, 0), (0, -1))


def require(tag, condition):
    if not condition:
        raise AssertionError(tag)
    COUNTS[tag] += 1


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def mul(a, b):
    return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])


def conjugate(a):
    return (a[0], -a[1])


def power(a, n):
    out = ONE
    for _ in range(n):
        out = mul(out, a)
    return out


def modulus_squared(a):
    return a[0]**2 + a[1]**2


def zeros():
    return ((ZERO, ZERO), (ZERO, ZERO))


def identity():
    return ((ONE, ZERO), (ZERO, ONE))


def m_add(a, b):
    return tuple(tuple(add(a[i][j], b[i][j]) for j in range(2))
                 for i in range(2))


def m_scale(a, c):
    return tuple(tuple(mul(c, a[i][j]) for j in range(2))
                 for i in range(2))


def m_mul(a, b):
    return tuple(tuple(add(mul(a[i][0], b[0][j]),
                           mul(a[i][1], b[1][j])) for j in range(2))
                 for i in range(2))


def m_adjoint(a):
    return tuple(tuple(conjugate(a[j][i]) for j in range(2))
                 for i in range(2))


def real_matrix(a, b, c, d):
    return (((a, 0), (b, 0)), ((c, 0), (d, 0)))


def gram(seed, i, j=0):
    v = real_matrix(1+(seed+2*i+j)%5, (seed+i+3*j)%5-2,
                    (2*seed+3*i+j)%5-2, 1+(3*seed+i+2*j)%5)
    return m_add(m_mul(v, m_adjoint(v)), identity())


def real_positive(a):
    return (a == m_adjoint(a) and a[0][0][0] >= 0
            and a[1][1][0] >= 0
            and a[0][0][0]*a[1][1][0] >= modulus_squared(a[0][1]))


def inner(u, a, v):
    out = ZERO
    for i in range(2):
        for j in range(2):
            out = add(out, mul(conjugate(u[i]), mul(a[i][j], v[j])))
    return out


def coefficient_forms():
    # Every degree 0,...,6 of two local scalar sites is retained.
    vectors = (((1, 0), (0, 0)), ((0, 0), (1, 0)),
               ((1, 1), (-2, 1)), ((2, -1), (1, 2)))
    for seed in range(1, 5):
        coefficients = {(i, j): gram(seed, i, j)
                        for i in range(7) for j in range(7)}
        require("noncommuting_positive_coefficients",
                m_mul(coefficients[0, 1], coefficients[1, 0])
                != m_mul(coefficients[1, 0], coefficients[0, 1]))
        for x in (1, 2, 3):
            base = zeros()
            for (i, j), a in coefficients.items():
                base = m_add(base, m_scale(a, (x**(i+j), 0)))
            for k, ell in product(range(7), repeat=2):
                real = zeros()
                complex_values = [zeros() for _ in PHASES]
                for (i, j), a in coefficients.items():
                    if i < k or j < ell:
                        continue
                    degree = i+j-k-ell
                    weight = comb(i, k)*comb(j, ell)*x**degree
                    real = m_add(real, m_scale(a, (weight, 0)))
                    for p in range(4):
                        phase = PHASES[(p*degree)%4]
                        complex_values[p] = m_add(complex_values[p],
                            m_scale(a, (weight*phase[0], weight*phase[1])))
                # Clear the sole x denominator before testing matrix order.
                upper_minus_lower = m_add(
                    m_scale(base, (comb(6,k)*comb(6,ell), 0)),
                    m_scale(real, (-x**(k+ell), 0)))
                require("complete_coefficient_positive", real_positive(real))
                require("local_six_mode_order_bound",
                        real_positive(upper_minus_lower))
                for a in complex_values:
                    for u in vectors:
                        for v in vectors:
                            left = modulus_squared(inner(u, a, v))
                            uu, vv = inner(u, real, u), inner(v, real, v)
                            require("complex_coefficient_form_domination",
                                    uu[1] == vv[1] == 0 and left <= uu[0]*vv[0])


def polynomial_add(poly, key, value):
    poly[key] = m_add(poly.get(key, zeros()), value)


def polynomial_evaluate(poly, x, deltas):
    total = zeros()
    for (degree, *ks), a in poly.items():
        weight = power(x, degree)
        for delta, k in zip(deltas, ks):
            weight = mul(weight, power(delta, k))
        total = m_add(total, m_scale(a, weight))
    return total


def ordered_polynomials():
    # Complete two-state positive transfer fixtures, with each of three
    # independent local sources retaining saturation degree six. The full
    # source polynomial is independently expanded and evaluated.
    degrees = (0, 1, 2, 6)
    for seed in range(1, 5):
        coefficients = [{j: gram(seed+t, j, t) for j in degrees}
                        for t in range(3)]
        full = {}
        for js in product(degrees, repeat=3):
            ordered = identity()
            for t, j in enumerate(js):
                ordered = m_mul(ordered, coefficients[t][j])
            for ks in product(*(range(j+1) for j in js)):
                weight = 1
                for j, k in zip(js, ks):
                    weight *= comb(j, k)
                polynomial_add(full, (sum(js)-sum(ks), *ks),
                               m_scale(ordered, (weight, 0)))
        require("all_three_saturated_sources_retained", (0,6,6,6) in full)
        for x in ((1,0), (2,0), (0,1), (1,1)):
            for deltas in (((0,0),(0,0),(0,0)),
                           ((1,0),(-1,0),(0,1)),
                           ((1,1),(2,-1),(-1,2))):
                direct = identity()
                for t in range(3):
                    transfer = zeros()
                    for j, a in coefficients[t].items():
                        transfer = m_add(transfer,
                            m_scale(a, power(add(x,deltas[t]),j)))
                    direct = m_mul(direct, transfer)
                require("entire_ordered_polynomial_evaluation",
                        polynomial_evaluate(full,x,deltas) == direct)
        # At delta=0, independently differentiate local coefficients and
        # the global logarithmic mass. No common-time order is exchanged.
        for ks in product(range(7), repeat=3):
            for derivative in range(3):
                by_full = zeros()
                for key, a in full.items():
                    degree, *local = key
                    if tuple(local) == ks:
                        by_full = m_add(by_full,
                            m_scale(a, (degree**derivative,0)))
                by_original = zeros()
                for js in product(degrees, repeat=3):
                    if any(j<k for j,k in zip(js,ks)):
                        continue
                    ordered = identity()
                    weight = (sum(js)-sum(ks))**derivative
                    for t,(j,k) in enumerate(zip(js,ks)):
                        weight *= comb(j,k)
                        ordered = m_mul(ordered,coefficients[t][j])
                    by_original = m_add(by_original,
                        m_scale(ordered,(weight,0)))
                require("all_mixed_global_local_coefficients",
                        by_full == by_original)


def rational_constants():
    require("local_exponential_budget", Fraction(6,96) == Fraction(1,16))
    require("local_nonzero_source_excess", Fraction(16,15)-1 == Fraction(1,15))
    require("joint_centered_deviation",
            Fraction(1,6)+Fraction(8,7)*Fraction(1,15) == Fraction(17,70))
    require("joint_partition_lower", 1-Fraction(17,70) == Fraction(53,70))
    require("joint_numerator_upper", Fraction(8,7)*Fraction(16,15) == Fraction(128,105))
    require("joint_normalized_operator_constant",
            Fraction(128,105)/Fraction(53,70) == Fraction(256,159))
    require("normalized_constant_below_two", Fraction(256,159) < 2)
    # Finite terms of the exp <= geometric comparison. The written proof
    # supplies the all-order sum, not a numerical exponential evaluation.
    for denominator in (8,16):
        for n in range(81):
            require("exponential_coefficient_majorization",
                    Fraction(1,denominator**n*factorial(n))
                    <= Fraction(1,denominator**n))
    for ks in product(range(1,5), repeat=3):
        total = sum(ks)
        radii = [Fraction(k,96*total) for k in ks]
        require("mixed_cauchy_radius_budget", sum(radii)==Fraction(1,96))
        left = Fraction(1)
        for radius,k in zip(radii,ks):
            left *= radius**(-k)
        right = Fraction(96**total*total**total)
        for k in ks:
            right /= k**k
        require("mixed_cauchy_optimized_radius_identity", left==right)


def provenance():
    root = Path(__file__).resolve().parents[3]
    inputs = {
      "n1/research/joint65_20261211/wilson_centered_mass_disk_20261212.md": "4b4053f32db8fa50b692eb76d80e076ee1838327",
      "n1/research/intrinsic_covariance_20261125/local_mass_sources.md": "e6b20fe67c6b3eb77cd533cd5a42bbae62d88544",
      "n1/research/intrinsic_covariance_20261125/reviews/mass_source_scope_review.md": "982d5903b7f56336d99625e2e8771f666948e48d",
      "n1/research/team_20261124/b08/mass_convexity.md": "fff2a65b9b06e07de6a0fae4e316beab04e764ea",
      "n1/research/joint65_20261211/thermal_mass_response_dec12.md": "8ce6b397e8c87036f9fdb1c252c96a0a04980f4c",
    }
    verified = {}
    for name, expected in inputs.items():
        data = (root/name).read_bytes()
        actual = sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
        require("immutable_source_blob", actual==expected)
        verified[name] = actual
    return verified


if __name__ == "__main__":
    coefficient_forms()
    ordered_polynomials()
    rational_constants()
    inputs = provenance()
    here = Path(__file__).resolve().parent
    proof = here/"wilson_global_local_mass_sources_dec12_second.md"
    output = {
      "input_main": "ed62429208e2c7aa478ad453887eff4bdad61bb3",
      "author": "ChatGPT GPT-6 Astra Pro /root; operator Li Botao",
      "exact_assertions": sum(COUNTS.values()),
      "counts": dict(sorted(COUNTS.items())),
      "input_blobs": inputs,
      "proof_sha256": sha256(proof.read_bytes()).hexdigest(),
      "checker_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
      "scope": "Full finite diagnostic matrices and exact coefficient/constants. No physical Haar integral, Lean replay, or uniform analytic certification.",
    }
    (here/"wilson_global_local_mass_sources_dec12_second_checks.json").write_text(
        json.dumps(output,indent=2,sort_keys=True)+"\n")
    print(json.dumps(output,indent=2,sort_keys=True))

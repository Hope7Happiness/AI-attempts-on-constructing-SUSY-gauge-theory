#!/usr/bin/env python3
"""Exact finite checks for the supported-tail logarithm and all source degrees.

This program checks rational matrix/exterior-algebra identities, not interacting
gauge integrals, analytic locality, RG admission, or a continuum limit.
Run: python3 -I -B verify_supported_tail_log.py [--json]
"""
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import sys


ORDER = 10
CHECKS = {}


def check(group, condition):
    if not condition:
        raise AssertionError(group)
    CHECKS[group] = CHECKS.get(group, 0) + 1


def zero(n):
    return [[F(0) for _ in range(n)] for _ in range(n)]


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def add(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def scale(c, a):
    return [[c * x for x in row] for row in a]


def mul(a, b):
    return [[sum((x * y for x, y in zip(row, col)), F(0))
             for col in zip(*b)] for row in a]


def transpose(a):
    return [list(row) for row in zip(*a)]


def trace(a):
    return sum((a[i][i] for i in range(len(a))), F(0))


def row_norm(a):
    return max(sum(map(abs, row), F(0)) for row in a)


def inverse(a):
    n = len(a)
    work = [list(row) + ident for row, ident in zip(a, eye(n))]
    for col in range(n):
        pivot = next(i for i in range(col, n) if work[i][col])
        work[col], work[pivot] = work[pivot], work[col]
        p = work[col][col]
        work[col] = [x / p for x in work[col]]
        for i in range(n):
            if i != col:
                p = work[i][col]
                work[i] = [x - p * y for x, y in zip(work[i], work[col])]
    return [row[n:] for row in work]


def determinant(a):
    work = [list(row) for row in a]
    out = F(1)
    for col in range(len(a)):
        candidates = [i for i in range(col, len(a)) if work[i][col]]
        if not candidates:
            return F(0)
        pivot = candidates[0]
        if pivot != col:
            work[col], work[pivot] = work[pivot], work[col]
            out = -out
        p = work[col][col]
        out *= p
        for i in range(col + 1, len(a)):
            ratio = work[i][col] / p
            work[i] = [x - ratio * y for x, y in zip(work[i], work[col])]
    return out


def pconst(value):
    return (F(value),) + (F(0),) * ORDER


def padd(a, b):
    return tuple(x + y for x, y in zip(a, b))


def pscale(c, a):
    return tuple(c * x for x in a)


def pmul(a, b):
    out = [F(0)] * (ORDER + 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[:ORDER + 1 - i]):
                if y:
                    out[i + j] += x * y
    return tuple(out)


def pexp(a):
    assert a[0] == 0
    out = [F(1)] + [F(0)] * ORDER
    for n in range(1, ORDER + 1):
        out[n] = sum((j * a[j] * out[n - j]
                      for j in range(1, n + 1)), F(0)) / n
    return tuple(out)


def pfaffian_table(a, polynomial=False):
    plus, times = (padd, pmul) if polynomial else (
        lambda x, y: x + y, lambda x, y: x * y)
    unit, nil = (pconst(1), pconst(0)) if polynomial else (F(1), F(0))

    @lru_cache(None)
    def pf(mask):
        if not mask:
            return unit
        if mask.bit_count() % 2:
            return nil
        indices = [i for i in range(len(a)) if mask >> i & 1]
        first = indices[0]
        answer = nil
        for position, j in enumerate(indices[1:]):
            value = times(a[first][j], pf(mask ^ (1 << first) ^ (1 << j)))
            if position % 2:
                value = pscale(-1, value) if polynomial else -value
            answer = plus(answer, value)
        return answer

    return pf


def source_minor_sign(mask, n):
    selected = [i for i in range(n) if mask >> i & 1]
    complement = [i for i in range(n) if not (mask >> i & 1)]
    return (-1) ** sum(i > j for i in selected for j in complement)


def exterior_mul(left, right):
    out = {}
    for lm, lc in left.items():
        for rm, rc in right.items():
            if lm & rm:
                continue
            inversions = sum((rm & ((1 << i) - 1)).bit_count()
                             for i in range(lm.bit_length()) if lm >> i & 1)
            mask = lm | rm
            out[mask] = out.get(mask, F(0)) + (-1) ** inversions * lc * rc
    return {mask: value for mask, value in out.items() if value}


def check_complete_source_pullback(full, s):
    """Independent Berezin-minor pullback versus all 10-source coefficients.

    The exact Gaussian shift is eta - L^(-1/2) R chi. Use the odd test
    ratio L=9 so its square root is rational. This is an algebraic fixture,
    not a claim about the physical level's numerical block coefficients.
    """
    n, retained, block_ratio = len(full), 2, 9
    root_ratio = F(1, 3)
    r = [[F((i + 1) * (j + 2), 17 + 2 * i + j)
          for j in range(retained)] for i in range(n)]
    b = [eye(n)[i] + [-root_ratio * x for x in r[i]] for i in range(n)]
    quadratic = scale(-1, mul(mul(transpose(b), s), b))
    direct_pf = pfaffian_table(full)
    pulled = {}
    for internal in range(1 << n):
        if internal.bit_count() % 2:
            continue
        amplitude = source_minor_sign(internal, n) * direct_pf(((1 << n) - 1) ^ internal)
        polynomial = {0: amplitude}
        for i in range(n):
            if internal >> i & 1:
                polynomial = exterior_mul(polynomial, {1 << j: value
                    for j, value in enumerate(b[i]) if value})
        for mask, value in polynomial.items():
            pulled[mask] = pulled.get(mask, F(0)) + value
    source_pf = pfaffian_table(quadratic)
    for mask in range(1 << (n + retained)):
        check('complete_mixed_coarse_source_pullback',
              direct_pf((1 << n) - 1) * source_pf(mask) == pulled.get(mask, F(0)))
    sr = mul(s, r)
    rtsr = mul(transpose(r), sr)
    for i in range(n):
        for j in range(n):
            check('three_source_exponent_blocks', quadratic[i][j] == -s[i][j])
        for j in range(retained):
            check('three_source_exponent_blocks', quadratic[i][n + j] == root_ratio * sr[i][j])
    for i in range(retained):
        for j in range(retained):
            check('three_source_exponent_blocks', quadratic[n + i][n + j] == -rtsr[i][j] / block_ratio)


def models():
    n = 8
    c = zero(n)
    for site in range(4):
        c[2 * site][2 * site + 1] = F(1)
        c[2 * site + 1][2 * site] = F(-1)
    m0 = zero(n)
    for site, mass in enumerate([3, 4, 5, 6]):
        for spin in range(2):
            m0[2 * site + spin][2 * site + spin] = F(mass)
    for left, right, value in [(0, 1, F(1, 7)), (1, 2, F(-1, 11)),
                               (2, 3, F(1, 13)), (3, 0, F(-1, 17))]:
        for spin in range(2):
            m0[2 * left + spin][2 * right + spin] = value
            m0[2 * right + spin][2 * left + spin] = value
    a0 = mul(c, m0)
    tail = zero(n)
    for i, j, value in [(0, 4, F(1, 19)), (1, 5, F(1, 23)),
                         (0, 5, F(1, 29)), (1, 4, F(-1, 31)),
                         (2, 6, F(-1, 37)), (3, 7, F(1, 41)),
                         (2, 7, F(1, 43)), (3, 6, F(1, 47))]:
        tail[i][j], tail[j][i] = value, -value
    return c, m0, a0, tail


def check_gaussian_tail():
    c, m0, a0, tail = models()
    n, all_mask = len(a0), (1 << len(a0)) - 1
    s0 = inverse(a0)
    delta_m = mul(scale(-1, c), tail)
    k = mul(s0, tail)
    check('noncommuting_skew_model', transpose(a0) == scale(-1, a0))
    check('noncommuting_skew_model', transpose(tail) == scale(-1, tail))
    check('noncommuting_skew_model', mul(m0, delta_m) != mul(delta_m, m0))
    check('noncommuting_skew_model', k == mul(inverse(m0), delta_m))
    check('noncommuting_skew_model', mul(c, add(m0, delta_m)) == add(a0, tail))
    q = row_norm(k)
    check('tail_admission', 0 < q < F(1, 3))

    powers = [eye(n)]
    for _ in range(ORDER):
        powers.append(mul(powers[-1], k))
    log_coeff = (F(0),) + tuple((-1) ** (j + 1) * trace(powers[j]) / (2 * j)
                              for j in range(1, ORDER + 1))
    ratio = pexp(log_coeff)
    a_poly = [[(a0[i][j], tail[i][j]) + (F(0),) * (ORDER - 1)
               for j in range(n)] for i in range(n)]
    direct_pf = pfaffian_table(a_poly, polynomial=True)
    pf0 = pfaffian_table(a0)(all_mask)
    for j in range(ORDER + 1):
        check('half_trace_log_coefficients', pf0 * ratio[j] == direct_pf(all_mask)[j])
    check('omit_tail_log_negative_control', any(ratio[j] for j in range(1, 5)))
    check('majorana_half_factor_negative_control',
          pexp(pscale(2, log_coeff)) != ratio)

    s_coeff = [scale((-1) ** j, mul(powers[j], s0)) for j in range(ORDER + 1)]
    minus_s_poly = [[tuple(-s_coeff[j][r][col] for j in range(ORDER + 1))
                     for col in range(n)] for r in range(n)]
    source_pf = pfaffian_table(minus_s_poly, polynomial=True)
    with_log = pscale(pf0, ratio)
    for mask in range(1 << n):
        generated = pmul(with_log, source_pf(mask))
        if mask.bit_count() % 2:
            expected = pconst(0)
        else:
            expected = pscale(source_minor_sign(mask, n), direct_pf(all_mask ^ mask))
        for coefficient, wanted in zip(generated, expected):
            check('all_source_formal_coefficients', coefficient == wanted)

    full = add(a0, tail)
    s = inverse(full)
    full_pf = pfaffian_table(full)
    minus_s_pf = pfaffian_table(scale(-1, s))
    check('pfaffian_determinant', full_pf(all_mask) ** 2 == determinant(full))
    check('exact_inverse_resolvent', s == add(s0, scale(-1, mul(mul(s0, tail), s))))
    for mask in range(1 << n):
        expected = F(0) if mask.bit_count() % 2 else (
            source_minor_sign(mask, n) * full_pf(all_mask ^ mask))
        check('all_source_exact_coefficients', full_pf(all_mask) * minus_s_pf(mask) == expected)
    check_complete_source_pullback(full, s)
    # F=+eta^T S eta/2; the source exponential is exp(-F).
    check('contact_sign_negative_control',
          full_pf(all_mask) * s[0][1] != full_pf(all_mask ^ 3))
    check('omit_contact_correction_negative_control',
          full_pf(all_mask) * (-s0[0][1]) != full_pf(all_mask ^ 3))
    partial = zero(n)
    for order in range(ORDER + 1):
        partial = add(partial, s_coeff[order])
        error = row_norm(add(s, scale(-1, partial)))
        bound = q ** (order + 1) * row_norm(s0) / (1 - q)
        check('rational_covariance_remainders', error <= bound)
        if order:
            check('rooted_trace_majorant',
                  abs(trace(powers[order])) / (2 * order) <= n * q ** order / (2 * order))
    return {'dimension': n, 'source_masks': 1 << n, 'formal_order': ORDER,
            'tail_row_bound': str(q), 'pfaffian_at_zero': str(pf0),
            'pfaffian_at_one': str(full_pf(all_mask)),
            'note': 'Finite skew matrices; not a Wilson gauge ensemble.'}


def check_saturation_and_support():
    # At a singular endpoint the inverse logarithm is inadmissible, but the
    # original unnormalized source minors still retain a saturated amplitude.
    singular = zero(4)
    singular[0][1], singular[1][0] = F(2), F(-2)
    pf = pfaffian_table(singular)
    check('singular_source_control', pf(15) == 0)
    check('singular_source_control', source_minor_sign(12, 4) * pf(3) == 2)
    # Exactly diagonal endpoint locality is not gauge-read support locality.
    # The value at site 0 below reads the remote gauge mark at site 7.
    def endpoint_local(remote_mark):
        a = eye(8)
        a[0][0] += F(remote_mark, 100)
        return a
    check('gauge_read_support_negative_control',
          all(endpoint_local(1)[i][j] == 0
              for i in range(8) for j in range(8) if i != j))
    check('gauge_read_support_negative_control',
          endpoint_local(1)[0][0] != endpoint_local(0)[0][0])
    # Trace-root accounting must use the rank of the actual root projection.
    check('small_torus_rank_negative_control', 12 * (5 ** 4) > 12 * (2 ** 4))
    # A long atom has to include its gauge path, not only its two endpoints.
    supports = [{0, 1, 2}, {2, 3, 4}, {0, 4, 5}]
    joined = set().union(*supports)
    check('connected_support_retention', joined == {0, 1, 2, 3, 4, 5})
    check('connected_support_retention', {0, 2, 4} != joined)


def check_budget_algebra():
    for gamma, upper in [(F(1, 3), F(7)), (F(2), F(5)), (F(1), F(1))]:
        c = 2 * upper ** 2 / gamma
        expanded = 1 - 2 * gamma / c + upper ** 2 / c ** 2
        check('corrected_contraction_algebra', expanded == 1 - 3 * gamma ** 2 / (4 * upper ** 2))
        check('corrected_contraction_algebra', expanded <= 1 - gamma ** 2 / (4 * upper ** 2))
    # Use g=s^5 so all fractional exponents are exact rational powers.
    for denominator in [2, 4, 8, 16]:
        s = F(1, denominator)
        g = s ** 5
        allowance = s ** 11
        check('corrected_weak_coupling_budget', g ** 3 / allowance == s ** 4)
        check('invalid_middle_budget_negative_control', g > allowance / 4)
        check('corrected_weak_coupling_budget', g ** 3 <= allowance / 4)
    # For x=log beta, a subpower monitor exp((log x)^2) cannot be
    # bounded by x^q uniformly: at x=exp(q+1) its logarithmic ratio is q+1.
    for q in [0, 1, 2, 5, 10]:
        check('false_polylog_monitor_negative_control', (q + 1) ** 2 - q * (q + 1) == q + 1)
    check('noncircular_bridge_constants', 81 * 16 * F(4, 3) == 1728)
    check('noncircular_bridge_constants', 4 * 1728 == 6912)
    check('explicit_monitor_threshold', 48 ** 2 * 2 == F(4, 25) * 28800)


def main():
    model = check_gaussian_tail()
    check_saturation_and_support()
    check_budget_algebra()
    receipt = {
        'task': 'cliff40-07', 'issue': 141,
        'human_operator': 'Li Botao', 'authoring_system': 'ChatGPT, GPT-6 Astra Pro',
        'method': 'Python standard-library exact fractions; no floating-point arithmetic',
        'scope': 'Finite algebra and negative controls only; no milestone credit',
        'groups': CHECKS, 'total_checks': sum(CHECKS.values()), 'model': model,
        'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    if '--json' in sys.argv:
        print(json.dumps(receipt, indent=2, sort_keys=True))
    else:
        print('PASS:', receipt['total_checks'], 'exact checks in', len(CHECKS), 'groups')
        print('256 source masks through order 10; 1024 mixed/coarse masks; finite scope only.')


if __name__ == '__main__':
    main()

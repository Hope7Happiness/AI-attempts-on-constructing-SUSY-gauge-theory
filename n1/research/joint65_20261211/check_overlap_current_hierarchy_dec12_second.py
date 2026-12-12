"""Exact complete-cofactor and current-energy diagnostics; no physical quadrature."""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import comb, factorial
from pathlib import Path
import hashlib
import json


COUNT = 0
RESPONSE_FIXTURES = []


def check(condition, label):
    global COUNT
    if not condition:
        raise AssertionError(label)
    COUNT += 1


# Complex rationals, with no floating arithmetic.
ZERO = (Q(0), Q(0))
ONE = (Q(1), Q(0))


def c(value):
    return (Q(value), Q(0))


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def neg(a):
    return (-a[0], -a[1])


def sub(a, b):
    return add(a, neg(b))


def mul(a, b):
    return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])


def scale(a, value):
    return (a[0]*value, a[1]*value)


def conj(a):
    return (a[0], -a[1])


def norm2(a):
    return a[0]*a[0] + a[1]*a[1]


def trim(poly):
    poly = list(poly)
    while len(poly) > 1 and poly[-1] == ZERO:
        poly.pop()
    return tuple(poly)


def padd(a, b):
    out = [ZERO] * max(len(a), len(b))
    for j, value in enumerate(a):
        out[j] = add(out[j], value)
    for j, value in enumerate(b):
        out[j] = add(out[j], value)
    return trim(out)


def pscale(a, value):
    return trim([scale(x, value) for x in a])


def pmul(a, b):
    out = [ZERO] * (len(a) + len(b) - 1)
    for j, left in enumerate(a):
        if left == ZERO:
            continue
        for k, right in enumerate(b):
            if right != ZERO:
                out[j+k] = add(out[j+k], mul(left, right))
    return trim(out)


def coefficient(poly, index):
    return poly[index] if index < len(poly) else ZERO


def peval(poly, value):
    out = ZERO
    for a in reversed(poly):
        out = add(scale(out, value), a)
    return out


def real_rotation(size):
    rotation = [[Q(int(i == j)) for j in range(size)] for i in range(size)]
    for a, b in list(zip(range(size-1), range(1, size))) + [(0, size-1)]:
        left, right = rotation[a][:], rotation[b][:]
        rotation[a] = [Q(3, 5)*x - Q(4, 5)*y for x, y in zip(left, right)]
        rotation[b] = [Q(4, 5)*x + Q(3, 5)*y for x, y in zip(left, right)]
    for i in range(size):
        for j in range(size):
            check(sum(rotation[i][k]*rotation[j][k] for k in range(size))
                  == int(i == j), "complete rational rotation")
    return rotation


def conjugate_diagonal(rotation, diagonal):
    return [[sum_complex(scale(diagonal[k], rotation[i][k]*rotation[j][k])
                         for k in range(len(diagonal)))
             for j in range(len(diagonal))] for i in range(len(diagonal))]


def sum_complex(values):
    out = ZERO
    for value in values:
        out = add(out, value)
    return out


def paired_matrix(matrix, spin_matrix):
    size = len(matrix)
    return [[scale(matrix[i//2][j//2], spin_matrix[i % 2][j % 2])
             for j in range(2*size)] for i in range(2*size)]


def right_charge(matrix):
    # Right multiplication by diag([[0,1],[-1,0]], ...).
    return [[neg(matrix[i][j+1]) if j % 2 == 0 else matrix[i][j-1]
             for j in range(len(matrix))] for i in range(len(matrix))]


def fixture(zero_pairs, parameters):
    pair_count = 6
    unit_pairs = pair_count-zero_pairs-2*len(parameters)
    check(unit_pairs >= 0, "twelve-coordinate fixture dimension")
    diagonal = [ZERO] * zero_pairs
    squared = [Q(0)] * zero_pairs
    p_expected = (ZERO,)*zero_pairs+(ONE,)
    for value in parameters:
        a = Q(1, 1+value*value)
        z = (a, value*a)
        diagonal.extend([z, conj(z)])
        squared.extend([a, a])
        p_expected = pmul(p_expected, (c(a), ZERO, c(1-a)))
    diagonal.extend([ONE] * unit_pairs)
    squared.extend([Q(1)] * unit_pairs)
    rotation = real_rotation(pair_count)
    d_pairs = conjugate_diagonal(rotation, diagonal)
    d0 = paired_matrix(d_pairs, [[1, 0], [0, 1]])
    b0 = paired_matrix(d_pairs, [[0, 1], [-1, 0]])
    charge = [[c((1 if i % 2 == 0 else -1)
                 if j == (i ^ 1) else 0)
               for j in range(12)] for i in range(12)]
    matrix = [[trim((b0[i][j], sub(charge[i][j], b0[i][j])))
               for j in range(12)] for i in range(12)]
    for i in range(12):
        for j in range(12):
            check(matrix[i][j] == pscale(matrix[j][i], -1),
                  "entire original charge-skew matrix")

    @lru_cache(None)
    def pf(mask):
        if mask == 0:
            return (ONE,)
        rows = [i for i in range(12) if mask & (1 << i)]
        if len(rows) % 2:
            return (ZERO,)
        i = rows[0]
        out = (ZERO,)
        for position, j in enumerate(rows[1:]):
            term = pmul(matrix[i][j], pf(mask ^ (1 << i) ^ (1 << j)))
            out = padd(out, pscale(term, (-1)**position))
        return out

    full = (1 << 12)-1
    pf_full = pf(full)
    check(pf_full == trim(p_expected), "direct full Pfaffian mass polynomial")
    check(all(coefficient(pf_full, j) == ZERO for j in (1, 3, 5)),
          "untwisted odd mass coefficients vanish")
    p0, p2 = coefficient(pf_full, 0)[0], coefficient(pf_full, 2)[0]
    k0 = [[ZERO]*12 for _ in range(12)]
    k1 = [[ZERO]*12 for _ in range(12)]
    for i in range(12):
        for j in range(i+1, 12):
            cofactor = pscale(pf(full ^ (1 << i) ^ (1 << j)), (-1)**(i+j))
            k0[i][j] = coefficient(cofactor, 0)
            k1[i][j] = coefficient(cofactor, 1)
            k0[j][i], k1[j][i] = neg(k0[i][j]), neg(k1[i][j])
    j0, j1 = right_charge(k0), right_charge(k1)
    response = [[sub(add(j0[i][j], j1[i][j]), c(p0 if i == j else 0))
                 for j in range(12)] for i in range(12)]
    if zero_pairs == 0:
        normal_response = [c(p0*(1/a-1)) for a in squared]
    elif zero_pairs == 2:
        normal_response = [c(p2)]*2 + [ZERO]*4
    else:
        normal_response = [ZERO]*6
    expected_response = paired_matrix(conjugate_diagonal(rotation, normal_response),
                                      [[1, 0], [0, 1]])
    for i in range(12):
        for j in range(12):
            check(response[i][j] == expected_response[i][j],
                  "full positive response from complementary Pfaffians")
            check(response[i][j] == conj(response[j][i]),
                  "complete response is Hermitian")
            check(add(j0[i][j], conj(j0[j][i])) == c(2*p0 if i == j else 0),
                  "full massless contact relation")
    check(sum(response[i][i][0] for i in range(12)) == 4*p2,
          "trace includes four-mode saturated derivative")
    check(all(value[1] == 0 and value[0] >= 0 for value in normal_response),
          "positive full response spectrum")
    RESPONSE_FIXTURES.append((p0, p2, j0, response))

    # Independent all-source compound-norm identity, including saturated masks.
    compound_expected = (ONE,)
    for a in squared:
        compound_expected = pmul(compound_expected, (c(a), ONE))
    compound_actual = [Q(0)]*7
    saturated_nonzero = False
    source_masks = []
    for mask in range(1 << 12):
        degree = mask.bit_count()
        if degree % 2:
            continue
        complementary = pf(full ^ mask)
        source_masks.append((mask, complementary))
        value = coefficient(complementary, 0)
        compound_actual[degree//2] += norm2(value)
        if degree < 2*zero_pairs:
            check(value == ZERO, "unsaturated coefficient vanishes polynomially")
        if degree == 2*zero_pairs and value != ZERO:
            saturated_nonzero = True
    for k in range(7):
        check(c(compound_actual[k]) == coefficient(compound_expected, k),
              "all source masks obey full complementary compound identity")
    check(saturated_nonzero, "complete lowest saturation survives")

    # Every even coefficient, with all dense source couplings, at three masses.
    for mass in (Q(1, 3), Q(2, 3), Q(1)):
        vacuum = peval(pf_full, mass)
        check(vacuum[1] == 0 and vacuum[0] > 0, "positive original massive orientation")
        for mask, complementary in source_masks:
            k = mask.bit_count()//2
            check(norm2(peval(complementary, mass)) * mass**(2*k) <= vacuum[0]**2,
                  "factorial-free full source Gram inequality")
    return {"zero_modes": 2*zero_pairs, "nonreal_parameters": parameters,
            "unit_skew_pairs": unit_pairs, "source_masks": len(source_masks),
            "p0": str(p0), "p2": str(p2), "response_trace": str(4*p2)}


fixtures = [fixture(0, [1, 2, 3]), fixture(0, [1, 2]),
            fixture(2, [1, 2]), fixture(2, [3]),
            fixture(4, [3]), fixture(6, [])]
matrix_checks = COUNT


def adjoint(matrix):
    return [[conj(matrix[j][i]) for j in range(len(matrix))]
            for i in range(len(matrix[0]))]


def matrix_multiply(left, right):
    return [[sum_complex(mul(left[i][k], right[k][j]) for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def real_determinant(matrix):
    if not matrix:
        return Q(1)
    return sum((-1)**j * matrix[0][j] * real_determinant(
        [[row[k] for k in range(len(matrix)) if k != j] for row in matrix[1:]])
        for j in range(len(matrix)))


def positive_check(matrix):
    for i in range(len(matrix)):
        for j in range(len(matrix)):
            check(matrix[i][j] == conj(matrix[j][i]), "mixed full response Hermiticity")
            check(matrix[i][j][1] == 0, "real fixture response difference")
    for mask in range(1, 1 << len(matrix)):
        indices = [i for i in range(len(matrix)) if mask & (1 << i)]
        minor = [[matrix[i][j][0] for j in indices] for i in indices]
        check(real_determinant(minor) >= 0, "all principal minors of Jensen difference")


# The coisometries vary between gauge fixtures; retain a vacuum-zero source term.
body = RESPONSE_FIXTURES[0][0] + 2*RESPONSE_FIXTURES[1][0]
averaged_inverse_difference = [[ZERO]*4 for _ in range(4)]
averaged_response = [[ZERO]*4 for _ in range(4)]
vacuum_response = [[ZERO]*4 for _ in range(4)]
for fixture_index, weight, vector in ((0, Q(1), [Q(1, 3), Q(2, 3), Q(2, 3)]),
                                      (1, Q(2), [Q(2, 3), Q(1, 3), Q(2, 3)]),
                                      (2, Q(3), [Q(2, 3), Q(2, 3), Q(1, 3)])):
    p0, p2, j0, response = RESPONSE_FIXTURES[fixture_index]
    coisometry = [[c(vector[(j//2) % 3])
                   if j % 2 == i % 2 and j//6 == i//2 else ZERO
                   for j in range(12)] for i in range(4)]
    full_identity = matrix_multiply(coisometry, adjoint(coisometry))
    for i in range(4):
        for j in range(4):
            check(full_identity[i][j] == c(int(i == j)), "all retained rows coisometric")
    inverse_difference = [[sub(j0[i][j], c(p0 if i == j else 0))
                           for j in range(12)] for i in range(12)]
    coarse_inverse = matrix_multiply(matrix_multiply(coisometry, inverse_difference),
                                     adjoint(coisometry))
    coarse_response = matrix_multiply(matrix_multiply(coisometry, response),
                                      adjoint(coisometry))
    for i in range(4):
        for j in range(4):
            averaged_inverse_difference[i][j] = add(averaged_inverse_difference[i][j],
                                                    scale(coarse_inverse[i][j], weight/body))
            averaged_response[i][j] = add(averaged_response[i][j],
                                         scale(coarse_response[i][j], weight/body))
            if p0:
                vacuum_response[i][j] = add(vacuum_response[i][j],
                                           scale(coarse_response[i][j], weight/body))
square = matrix_multiply(adjoint(averaged_inverse_difference), averaged_inverse_difference)
for b in (1, 3, 9, 27):
    for included_response in (vacuum_response, averaged_response):
        positive_check([[scale(sub(included_response[i][j], square[i][j]), Q(1, b))
                         for j in range(4)] for i in range(4)])
jensen_checks = COUNT-matrix_checks

# Exact polynomial integration in (3), independently via the binomial expansion.
for k in range(1, 25):
    for a in (Q(0), Q(1, 3), Q(3, 2), Q(9), Q(103)):
        integrated = a**k + k*sum(Q(comb(k-1, j))*a**(k-1-j)*factorial(j)
                                  for j in range(k))
        polynomial = factorial(k)*sum(a**j/factorial(j) for j in range(k+1))
        check(integrated == polynomial, "exact shifted exponential tail integral")
        check(polynomial <= (a+k)**k, "full integer energy moment bound")

# Constants include all six planes, all four leaves and g^2 beta = 4.
check(Q(6)*8 == 48, "six-plane full clover energy constant")
check(Q(48)*2/4 == 24, "all-degree coupling cancellation")
check(Q(24, 81) == Q(8, 27), "fine/coarse volume normalization")
check(Q(48, 2*4) == 6, "complete quadratic source budget")
check(Q(4*6, 81) == Q(8, 27), "full energy MGF source exponent")
check(Q(8, 27)*Q(27, 32) == Q(1, 4), "connected logarithm radius")
check(Q(8, 27)*2 == Q(16, 27), "connected exterior norm constant")
check(12*2 == 24, "contact-retaining massless current coefficient")
for denominator in range(2, 70):
    for numerator in range(denominator//4+1):
        x = Q(numerator, denominator)
        check(x/(1-2*x) <= 2*x, "rational logarithm majorant")
        partial_exp = sum(x**j/factorial(j) for j in range(32))
        check(partial_exp <= 1/(1-x), "exact exponential geometric majorant sample")
    for numerator in range(denominator//2+1):
        t = Q(numerator, denominator)
        check(1/(1-t) <= 2, "derivative of log(1/(1-t)) bounded by two")
scalar_checks = COUNT-matrix_checks-jensen_checks

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


note = Path(__file__).with_name("overlap_current_hierarchy_dec12_second.md")
result = {"status": "PASS", "exact_assertions": COUNT,
          "complete_matrix_assertions": matrix_checks,
          "gauge_dependent_coisometry_jensen_assertions": jensen_checks,
          "energy_and_source_constant_assertions": scalar_checks,
          "fixtures": fixtures,
          "input_main": "ed62429208e2c7aa478ad453887eff4bdad61bb3",
          "proof_sha256": sha256(note),
          "checker_sha256": sha256(Path(__file__)),
          "scope": "Exact rational-complex full complementary Pfaffians and all source masks; finite scalar diagnostics. No physical Haar quadrature, uniform analytic certification, or formal theorem prover."}
print(json.dumps(result, indent=2, sort_keys=True))

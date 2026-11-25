"""Recover and certify all exact rational Gaussian quartic coefficients.

Modular reconstruction only proposes fractions. Exact integer residuals of
the original complete linear systems certify the reconstructed solution.
No denominator bound, floating-point comparison, or unverified reconstruction
is used to claim exactness. The physical fields are identical to the companion
modular program, including every color and spinor coordinate.
"""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations
from math import gcd, isqrt, lcm
from pathlib import Path
import hashlib
import json
import runpy

import numpy as np
from sympy import nextprime

HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / "verify_actual_gaussian_quartic.py"))
SITES, EDGES, FREE = BASE["SITES"], BASE["EDGES"], BASE["FREE"]
SITE_INDEX, shifted = BASE["SITE_INDEX"], BASE["shifted"]
spin_pairs = list(combinations_with_replacement(range(4), 2))
spin_pair_index = {x: i for i, x in enumerate(spin_pairs)}


def reconstruct(value, modulus):
    if value == 0:
        return Fraction(0)
    limit = isqrt(modulus // 2)
    r0, r1, t0, t1 = modulus, int(value), 0, 1
    while abs(r1) > limit:
        quotient = r0 // r1
        r0, r1 = r1, r0 - quotient * r1
        t0, t1 = t1, t0 - quotient * t1
    if t1 and abs(t1) <= limit and gcd(r1, t1) == 1:
        answer = Fraction(r1, t1)
        if (answer.numerator - value * answer.denominator) % modulus == 0:
            return answer
    raise ValueError("modulus not yet sufficient for rational candidate")


def reconstruct_array(values, modulus):
    out = np.empty(values.shape, dtype=object)
    for index in np.ndindex(values.shape):
        out[index] = reconstruct(int(values[index]), modulus)
    return out


def join_crt(old, modulus, new, prime):
    return old + modulus * ((new.astype(object) - old) * pow(modulus, -1, prime) % prime)


def verify_integer_residual(matrix, solution, right):
    """Check matrix * solution == right with integer arithmetic, per column."""
    matrix = matrix.astype(object)
    for column in range(solution.shape[1]):
        denominator = lcm(*(x.denominator for x in solution[:, column]),
                          *(x.denominator for x in right[:, column]))
        integer_solution = np.array([int(x * denominator) for x in solution[:, column]], dtype=object)
        integer_right = np.array([int(x * denominator) for x in right[:, column]], dtype=object)
        if np.any(matrix @ integer_solution - integer_right):
            return False
    return True


def gamma_parts():
    zero2 = np.zeros((2, 2), dtype=np.int64)
    pauli_real = [np.array([[0, 1], [1, 0]]), zero2, np.diag([1, -1])]
    pauli_imag = [zero2, np.array([[0, -1], [1, 0]]), zero2]
    real = [np.diag([1, 1, -1, -1])]
    imag = [np.zeros((4, 4), dtype=np.int64)]
    for sr, si in zip(pauli_real, pauli_imag):
        real.append(np.block([[zero2, -si], [si, zero2]]))
        imag.append(np.block([[zero2, sr], [-sr, zero2]]))
    epsilon = np.array([[0, 1], [-1, 0]], dtype=np.int64)
    charge = np.block([[zero2, epsilon], [epsilon, zero2]])
    return real, imag, charge


def exact_fermion_input():
    real_gamma, imag_gamma, charge = gamma_parts()
    identity = np.eye(4, dtype=np.int64)
    real = 648 * np.eye(324, dtype=np.int64)
    imag = np.zeros((324, 324), dtype=np.int64)
    for x, mu in EDGES:
        y = shifted(x, mu)
        a = slice(4 * SITE_INDEX[x], 4 * SITE_INDEX[x] + 4)
        b = slice(4 * SITE_INDEX[y], 4 * SITE_INDEX[y] + 4)
        sign = -1 if mu == 0 and x[mu] == 2 else 1
        real[a, b] -= sign * 81 * (identity - real_gamma[mu])
        real[b, a] -= sign * 81 * (identity + real_gamma[mu])
        imag[a, b] += sign * 81 * imag_gamma[mu]
        imag[b, a] -= sign * 81 * imag_gamma[mu]
    uniform = np.tile(identity, (1, 81))
    real += 2 * uniform.T @ uniform
    right = np.array([[Fraction(int(x)) for x in row] for row in 18 * uniform.T], dtype=object)
    zeros = np.full((324, 4), Fraction(0), dtype=object)
    values = None
    modulus = 1
    primes = []
    prime = 65537
    for attempt in range(12):
        while prime % 4 != 1:
            prime = int(nextprime(prime))
        data = BASE["run"](prime, return_linear_data=True)
        candidate_modular = np.concatenate((data["inverse_rows"], data["left"].T), axis=1)
        values = candidate_modular.astype(object) if values is None else join_crt(values, modulus, candidate_modular, prime)
        modulus *= prime
        primes.append(prime)
        try:
            candidate = reconstruct_array(values, modulus)
        except ValueError:
            candidate = None
        if candidate is not None:
            inverse_rows, left_transpose = candidate[:, :4], candidate[:, 4:]
            if (verify_integer_residual(real, inverse_rows, right)
                and verify_integer_residual(imag, inverse_rows, zeros)
                and verify_integer_residual(real.T, left_transpose, right)
                and verify_integer_residual(imag.T, left_transpose, zeros)):
                return inverse_rows, left_transpose.T, real_gamma, imag_gamma, charge, primes
        prime = int(nextprime(prime))
    raise RuntimeError("fermion reconstruction was not certified")


def exact_responses(inverse_rows, left, gamma_real, gamma_imag, charge):
    real = np.empty((244, 10), dtype=object)
    imag = np.empty((244, 10), dtype=object)
    identity = np.eye(4, dtype=np.int64)
    for e, (x, mu) in enumerate(FREE):
        y = shifted(x, mu)
        a = slice(4 * SITE_INDEX[x], 4 * SITE_INDEX[x] + 4)
        b = slice(4 * SITE_INDEX[y], 4 * SITE_INDEX[y] + 4)
        sign = -1 if mu == 0 and x[mu] == 2 else 1
        real_matrix = Fraction(3 * sign, 2) * charge @ (
            -left[:, a] @ (identity - gamma_real[mu]) @ inverse_rows[b]
            +left[:, b] @ (identity + gamma_real[mu]) @ inverse_rows[a])
        imag_matrix = Fraction(3 * sign, 2) * charge @ (
            left[:, a] @ gamma_imag[mu] @ inverse_rows[b]
            +left[:, b] @ gamma_imag[mu] @ inverse_rows[a])
        assert np.array_equal(real_matrix, real_matrix.T)
        assert np.array_equal(imag_matrix, imag_matrix.T)
        real[e] = [real_matrix[x] for x in spin_pairs]
        imag[e] = [imag_matrix[x] for x in spin_pairs]
    return real, imag


def modular_array(array, prime):
    return np.array([[x.numerator * pow(x.denominator, -1, prime) % prime
                      for x in row] for row in array], dtype=np.int64)


def exact_gauge_solve(real_response, imag_response):
    curl, block = BASE["geometry"]()
    integer_hessian = 6561 * (curl.T @ curl) + block.T @ block
    right = 6561 * np.concatenate((real_response, imag_response), axis=1)
    values, modulus, primes = None, 1, []
    prime = 65537
    for attempt in range(40):
        modular_right = modular_array(right, prime)
        solved, determinant = BASE["solve_mod"](integer_hessian % prime, modular_right, prime)
        assert determinant
        values = solved.astype(object) if values is None else join_crt(values, modulus, solved, prime)
        modulus *= prime
        primes.append(prime)
        try:
            candidate = reconstruct_array(values, modulus)
        except ValueError:
            candidate = None
        if candidate is not None and verify_integer_residual(integer_hessian, candidate, right):
            return candidate[:, :10], candidate[:, 10:], primes
        prime = int(nextprime(prime))
    raise RuntimeError("gauge reconstruction was not certified")


def complex_product(first, second):
    return first[0] * second[0] - first[1] * second[1], first[0] * second[1] + first[1] * second[0]


def verify_color_ward(coefficients):
    generators = [[[0 for _ in range(3)] for _ in range(3)] for _ in range(3)]
    for ordering in permutations(range(3)):
        inversions = sum(ordering[i] > ordering[j] for i in range(3) for j in range(i + 1, 3))
        a, c, b = ordering
        generators[a][b][c] = -1 if inversions % 2 else 1
    for generator in generators:
        result = {}
        for entry in coefficients:
            indices = entry["coordinates"]
            coefficient = Fraction(entry["real"]), Fraction(entry["imaginary"])
            for slot, original in enumerate(indices):
                spin, color = divmod(original, 3)
                for replacement_color in range(3):
                    factor = generator[color][replacement_color]
                    if not factor:
                        continue
                    altered = indices.copy()
                    altered[slot] = 3 * spin + replacement_color
                    if len(set(altered)) != 4:
                        continue
                    inversions = sum(altered[i] > altered[j] for i in range(4) for j in range(i + 1, 4))
                    sign = factor * (-1 if inversions % 2 else 1)
                    key = tuple(sorted(altered))
                    previous = result.get(key, (Fraction(0), Fraction(0)))
                    result[key] = tuple(previous[k] + sign * coefficient[k] for k in range(2))
        assert all(value == (0, 0) for value in result.values())


def main():
    rows, left, gamma_real, gamma_imag, charge, fermion_primes = exact_fermion_input()
    real, imag = exact_responses(rows, left, gamma_real, gamma_imag, charge)
    solved_real, solved_imag, gauge_primes = exact_gauge_solve(real, imag)
    covariance_real = real.T @ solved_real - imag.T @ solved_imag
    covariance_imag = real.T @ solved_imag + imag.T @ solved_real
    assert np.array_equal(covariance_real, covariance_real.T)
    assert np.array_equal(covariance_imag, covariance_imag.T)

    def covariance(a, b, c, d):
        sa, ca = divmod(a, 3)
        sb, cb = divmod(b, 3)
        sc, cc = divmod(c, 3)
        sd, cd = divmod(d, 3)
        color = int(ca == cc and cb == cd) - int(ca == cd and cb == cc)
        p = spin_pair_index[tuple(sorted((sa, sb)))]
        q = spin_pair_index[tuple(sorted((sc, sd)))]
        return color * covariance_real[p, q], color * covariance_imag[p, q]

    coefficients = []
    for a, b, c, d in combinations(range(12), 4):
        first, second, third = covariance(a, b, c, d), covariance(a, c, b, d), covariance(a, d, b, c)
        coefficient = tuple(-first[i] + second[i] - third[i] for i in range(2))
        coefficients.append({"coordinates": [a, b, c, d],
                             "real": str(coefficient[0]), "imaginary": str(coefficient[1])})
    modular = json.loads((HERE / "actual_gaussian_quartic_certificate.json").read_text())
    for check in modular["checks"]:
        prime, imaginary_unit = check["prime"], check["imaginary_unit_residue"]
        for exact, residue in zip(coefficients, check["complete_quartic_coefficients"]):
            real_part, imag_part = Fraction(exact["real"]), Fraction(exact["imaginary"])
            computed = (real_part.numerator * pow(real_part.denominator, -1, prime)
                       + imaginary_unit * imag_part.numerator * pow(imag_part.denominator, -1, prime)) % prime
            assert computed == residue["residue"]
    nonzero = [x for x in coefficients if x["real"] != "0" or x["imaginary"] != "0"]
    verify_color_ward(coefficients)
    result = {
        "status": "passed",
        "human_operator": "Li Botao",
        "ai_author": "GPT-6 Astra Pro, quartic subagent",
        "scope": "Exact complete finite-lattice leading Gaussian quartic; no full compact clustering inference.",
        "fine_majorana_coordinates": 972,
        "nonforest_gauge_coordinates": 732,
        "retained_majorana_coordinates": 12,
        "exact_full_linear_system_residuals": {"fermion_real": 0, "fermion_imaginary": 0, "gauge": 0},
        "full_polynomial_color_ward_residuals": [0, 0, 0],
        "rational_reconstruction": "Candidates verified by exact integer residuals, not accepted from agreement of modular values.",
        "fermion_reconstruction_primes": fermion_primes,
        "gauge_reconstruction_primes": gauge_primes,
        "quartic_count": 495,
        "nonzero_quartic_count": len(nonzero),
        "first_nonzero": nonzero[0],
        "coefficient_sha256": hashlib.sha256(json.dumps(coefficients, separators=(",", ":")).encode()).hexdigest(),
        "complete_quartic_coefficients": coefficients,
    }
    destination = HERE / "rational_quartic_certificate.json"
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": "passed", "certificate": str(destination),
                      "first_nonzero": nonzero[0], "nonzero_count": len(nonzero),
                      "fermion_primes": len(fermion_primes), "gauge_primes": len(gauge_primes)}))


if __name__ == "__main__":
    main()

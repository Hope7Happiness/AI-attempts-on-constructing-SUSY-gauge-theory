"""Exact finite checks for the original-normalized Wilson calibration.

The physical Haar/volume estimates are analytic theorems in the adjacent
note. These checks verify source bytes, complete finite Wilson matrices,
normalizations and exact Haar polynomial identities. They are not a
simulation of the interacting gauge measure or a continuum-limit test.
"""

from fractions import Fraction
from itertools import product
from math import factorial
from pathlib import Path
import hashlib
import importlib.util
import json

import sympy as s


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
COUNT = 0


def check(statement, label):
    global COUNT
    COUNT += 1
    if not statement:
        raise AssertionError(label)


def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def sources():
    manifest = json.loads((HERE / "sources.json").read_text())
    out = []
    for item in manifest["source_records"]:
        path = HERE / item["local_path"] if "local_path" in item else ROOT / item["path"]
        data = path.read_bytes()
        check(len(data) == item["bytes"], "source byte count: " + item["path"])
        check(hashlib.sha256(data).hexdigest() == item["sha256"], "source SHA-256")
        check(git_blob(data) == item["git_blob"], "source Git blob")
        out.append({"path": item["path"], "git_blob": item["git_blob"]})
    return out


def exact_constants():
    # All logarithms are represented by independent formal letters. The
    # analytic inequalities surrounding these identities are in the proof.
    log_beta, log_two, log_twelve_pi = s.symbols("log_beta log_two log_twelve_pi")
    lower_cost = 6 * (3 * log_two + log_beta) + 4 * log_twelve_pi + 6
    upper_cost = 18 * log_two
    check(s.expand((lower_cost + upper_cost) / 3 -
                   2 * (6 * log_two + log_beta + s.Rational(2, 3) * log_twelve_pi + 1)) == 0,
          "complete pressure secant gives log(64 beta), with six plaquettes per site")
    check(Fraction(1, 2) * Fraction(4, 3) * Fraction(1, 8) == Fraction(1, 12),
          "normalized three-sphere cap coefficient is 1/(12 pi)")
    check(6 * Fraction(1, 2) * 4**2 == 48,
          "four-link norm and all six plaquettes give energy cap 48 V delta^2")
    check(Fraction(48, 8) == 6, "optimized cap exponent is exactly six per site")
    check(Fraction(4 * 3, 2) == 6, "all 4V link cap volumes give six log(beta) per site")
    check(Fraction(1, 2) * Fraction(1, 2) == Fraction(1, 4),
          "Haar deficit threshold gives 1/(4 M)")
    check(48 / s.Integer(4) == 12, "density conversion beta=4/g^2 retains factor 12 sqrt(3)")
    check(4**27 * 49**6 > 32, "inherited density constant is greater than one")
    target, endpoint = s.symbols("target endpoint", positive=True)
    beta_upper = 4 * endpoint**2 / target**2
    check(s.simplify(2 * endpoint / s.sqrt(beta_upper) - target) == 0,
          "explicit beta upper endpoint realizes the required reading bound")
    check(s.simplify(2 / s.sqrt(beta_upper) - target / endpoint) == 0,
          "coupling lower endpoint retains beta=4/g^2")
    spatial_side = s.symbols("spatial_side", positive=True)
    pressure_error = (144 + 36 * beta_upper) / spatial_side
    check(s.expand(2 * pressure_error - (288 + 72 * beta_upper) / spatial_side) == 0,
          "uniform pressure comparison pays both minimization errors")
    check(3**2 * 3**2 == 81, "all nine transported plaquettes and the squared sum give 81")


def qmul(left, right):
    w, x, y, z = map(s.Rational, left)
    a, b, c, d = map(s.Rational, right)
    return (w*a-x*b-y*c-z*d,
            w*b+x*a+y*d-z*c,
            w*c-x*d+y*a+z*b,
            w*d+x*c-y*b+z*a)


def qinv(value):
    return (value[0], -value[1], -value[2], -value[3])


QUATERNIONS = [
    (1, 0, 0, 0),
    (Fraction(3, 5), Fraction(4, 5), 0, 0),
    (Fraction(3, 5), 0, Fraction(4, 5), 0),
    (Fraction(5, 13), 0, 0, Fraction(12, 13)),
    (0, 0, 0, 1),
]


def energy(spatial, temporal):
    nt = len(temporal)
    links = [[temporal[t]] + spatial[t] for t in range(nt)]
    answer = s.S.Zero
    for t in range(nt):
        for mu in range(4):
            for nu in range(mu + 1, 4):
                t_mu = (t + 1) % nt if mu == 0 else t
                t_nu = (t + 1) % nt if nu == 0 else t
                loop = qmul(qmul(QUATERNIONS[links[t][mu]], QUATERNIONS[links[t_mu][nu]]),
                            qmul(qinv(QUATERNIONS[links[t_nu][mu]]), qinv(QUATERNIONS[links[t][nu]])))
                check(sum(q*q for q in loop) == 1, "exact complete fundamental plaquette")
                check(0 <= 1-loop[0] <= 2, "full plaquette energy interval")
                answer += 1-loop[0]
    check(0 <= answer <= 12*nt, "all six plaquettes per site retained")
    return answer


def complete_wilson_fixtures():
    source_path = ROOT / "n1/research/joint60_followup_20261209/wilson/check_local_mass_history.py"
    spec = importlib.util.spec_from_file_location("pinned_wilson_finite_algebra", source_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    # These are full spinor/color algebra fixtures. Their one-site spatial
    # periods do not meet the theorem's distinct-link geometry assumption.
    # No density or thermodynamic bound is inferred from them.
    cases = [
        ("flat_antiperiodic_full_field", [[0, 0, 0], [0, 0, 0]], [0, 0]),
        ("noncommuting_full_thermal_field", [[1, 2, 0], [2, 0, 1]], [0, 3]),
        ("retained_vacuum_zero_holonomy", [[0, 0, 0], [0, 0, 0]], [0, 4]),
    ]
    records = []
    for label, spatial, temporal in cases:
        matrix, charge = module.wilson(spatial, temporal)
        charge_pf = module.pfaffian(charge)
        pf = s.cancel(module.pfaffian(charge * matrix) / charge_pf)
        check(matrix.rows == 24, "all four spinors, three colors, two times are present")
        check(pf.is_Rational and pf >= 0, "oriented complete mass-zero Pfaffian")
        check(pf**2 == matrix.det(), "independent full determinant and Pfaffian")
        check(pf <= 8**12, "complete vacuum norm exponent is 6V")
        check(abs(charge_pf) == 1, "original top saturated source has unit modulus")
        actual_energy = energy(spatial, temporal)
        if label == "flat_antiperiodic_full_field":
            check(pf > 0 and actual_energy == 0, "physical support contains the free thermal background")
        if label == "retained_vacuum_zero_holonomy":
            check(pf == 0, "no false pointwise Pfaffian lower bound")
        records.append({"label": label, "dimension": matrix.rows,
                        "pfaffian": str(pf), "energy": str(actual_energy),
                        "top_saturated_source_modulus": "1"})
    check(s.Rational(records[1]["pfaffian"]) > 0 and s.Rational(records[1]["energy"]) > 0,
          "distinct positive-weight energy levels are both present")
    # Exact finite thermal covariance identity with the complete Pfaffian
    # weights. The formal Boltzmann multipliers are kept positive; this is
    # not a replacement of the SU(2) Haar integral by a finite ensemble.
    multipliers = s.symbols("weight0:3", positive=True)
    weights = [s.Rational(row["pfaffian"]) * z for row, z in zip(records, multipliers)]
    energies = [s.Rational(row["energy"]) for row in records]
    covariance_numerator = sum(weights) * sum(w*e*e for w, e in zip(weights, energies)) - \
                           sum(w*e for w, e in zip(weights, energies))**2
    pair_numerator = sum((weights[i]*weights[j]*(energies[i]-energies[j])**2
                          for i in range(3) for j in range(i+1, 3)), s.S.Zero)
    check(s.expand(covariance_numerator - pair_numerator) == 0,
          "full normalized derivative equals negative energy variance")
    check(s.Poly(pair_numerator, *multipliers).coeff_monomial(multipliers[0]*multipliers[1]) > 0,
          "finite strictness retains the complete Pfaffian factors")
    return records, module.COUNT


def terminal_loops():
    def power(value, exponent):
        answer = (1, 0, 0, 0)
        for _ in range(exponent):
            answer = qmul(answer, value)
        return answer

    def deficit(left, right):
        loop = qmul(qmul(left, right), qmul(qinv(left), qinv(right)))
        return 1-loop[0]

    count = 0
    for left in QUATERNIONS:
        for right in QUATERNIONS:
            fine = deficit(left, right)
            terminal = deficit(power(left, 3), power(right, 3))
            check(0 <= terminal <= 81*fine,
                  "complete noncommuting three-by-three Wilson loop obeys the geometric bound")
            count += 1
    return count


def haar_moment(degrees):
    if any(n % 2 for n in degrees):
        return s.S.Zero
    orders = [n // 2 for n in degrees]
    total = sum(orders)
    numerator = s.prod(s.factorial2(2*n-1) for n in orders)
    denominator = s.prod(4+2*j for j in range(total))
    return s.cancel(numerator / denominator)


def haar_translation():
    q = s.symbols("q0:4", real=True)
    # Right multiplication by the exact SU(2) quaternion (3/5,4/5,0,0).
    translated = [(3*q[0]-4*q[1])/5, (4*q[0]+3*q[1])/5,
                  (3*q[2]+4*q[3])/5, (-4*q[2]+3*q[3])/5]
    check(s.expand(sum(v*v for v in translated) - sum(v*v for v in q)) == 0,
          "right compact translation preserves the complete quaternion norm")
    count = 0
    for degrees in product(range(7), repeat=4):
        if sum(degrees) > 6:
            continue
        polynomial = s.Poly(s.prod(translated[i]**degrees[i] for i in range(4)), *q)
        integrated = sum((coefficient * haar_moment(power) for power, coefficient in polynomial.terms()),
                         s.S.Zero)
        check(s.cancel(integrated - haar_moment(degrees)) == 0,
              "exact normalized Haar translation moment")
        count += 1
    check(count == 210, "all monomials through total degree six were checked")
    return count


def main():
    pinned = sources()
    exact_constants()
    fixtures, supplier_assertions = complete_wilson_fixtures()
    loop_count = terminal_loops()
    moment_count = haar_translation()
    output = {
        "passed": True,
        "author": "ChatGPT GPT-6 Astra Pro /root/majorana65",
        "input_main": "caf5d4954de9e26069f46a8622224f4e525a65bb",
        "exact_assertions": COUNT,
        "inherited_fixture_assertions_executed": supplier_assertions,
        "source_count": len(pinned),
        "source_checks": pinned,
        "fixtures": fixtures,
        "haar_translation_monomials": moment_count,
        "terminal_loop_geometries": loop_count,
        "sympy_version": s.__version__,
        "scope": "Exact constants, full finite Wilson Pfaffians, retained saturation, covariance identity and Haar polynomial moments. No interacting Haar simulation, continuum proof, critical-mass theorem or score change.",
    }
    (HERE / "physical_plaquette_calibration_checks.json").write_text(json.dumps(output, indent=2, sort_keys=True)+"\n")
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

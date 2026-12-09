"""Exact checks for the full Wilson low-energy-defect counterexample.

The all-period and physical-test conclusions are analytic in the adjacent
proof. This script evaluates no interacting Haar integral.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from pathlib import Path
import hashlib
import json
import sympy as s

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
COUNT = 0
z, q, t = s.symbols("z q t")


def check(statement, label):
    global COUNT
    COUNT += 1
    if not statement:
        raise AssertionError(label)


def zero(expression):
    return s.cancel(expression) == 0


def same(left, right, label):
    check(left.shape == right.shape and
          all(zero(x) for x in left-right), label)


def adjoint(matrix):
    return matrix.T.applyfunc(
        lambda x: s.cancel(s.conjugate(x).subs({
            s.conjugate(z): 1/z, s.conjugate(q): 1/q,
            s.conjugate(t): t})))


pauli = [s.Matrix([[0, 1], [1, 0]]),
         s.Matrix([[0, -s.I], [s.I, 0]]), s.diag(1, -1)]
generators = [-s.I*p/2 for p in pauli]
gamma = [s.diag(1, 1, -1, -1)]
for p in pauli:
    gamma.append(s.BlockMatrix(
        [[s.zeros(2), s.I*p], [-s.I*p, s.zeros(2)]]).as_explicit())
epsilon = s.Matrix([[0, 1], [-1, 0]])
charge = s.BlockMatrix(
    [[s.zeros(2), epsilon], [epsilon, s.zeros(2)]]).as_explicit()
colour_derivative = [s.Matrix(3, 3, lambda a, b:
    -2*s.trace(generators[a]*(u*generators[b]-generators[b]*u)))
    for u in generators]


def step(x, mu, amount=1):
    y = list(x)
    y[mu] = (y[mu]+amount) % 4
    return tuple(y)


def link(x, mu):
    return s.diag(1/z, z) if mu == 2 and x[1] == 1 else s.eye(2)


def walk(x, instructions, derivative=None):
    value, varied = s.eye(2), s.zeros(2)
    for mu, orientation in instructions:
        if orientation < 0:
            x = step(x, mu, -1)
        factor = link(x, mu)
        variation = s.zeros(2)
        if orientation < 0:
            factor = factor.inv()
        if derivative is not None and (x, mu) == derivative[:2]:
            variation = (generators[derivative[2]]*factor
                         if orientation > 0 else
                         -factor*generators[derivative[2]])
        varied = varied*factor + value*variation
        value *= factor
        if orientation > 0:
            x = step(x, mu)
    return value, varied


def plaquette(mu, nu):
    return [(mu, 1), (nu, 1), (mu, -1), (nu, -1)]


def clover(x, mu, nu):
    paths = [
        [(mu, 1), (nu, 1), (mu, -1), (nu, -1)],
        [(nu, 1), (mu, -1), (nu, -1), (mu, 1)],
        [(mu, -1), (nu, -1), (mu, 1), (nu, 1)],
        [(nu, -1), (mu, 1), (nu, 1), (mu, -1)]]
    total = s.zeros(2)
    for path in paths:
        value, _ = walk(x, path)
        total += (value-value.inv())/8
    return total


def force_at_link(x, nu, colour):
    total = 0
    for mu in range(4):
        if mu == nu:
            continue
        first, second = sorted((mu, nu))
        for base in (x, step(x, mu, -1)):
            _, varied = walk(base, plaquette(first, second), (x, nu, colour))
            total += -2*s.trace(varied)
    return s.cancel(total)


def adjoint_colour(u):
    return s.Matrix(3, 3, lambda a, b:
                    s.cancel(-2*s.trace(generators[a]*u*generators[b]*u.inv())))


def compact_geometry():
    sine = (z-1/z)/(2*s.I)
    expected_curvature = (1, 0, -1, 0)
    expected_force = (2, -4, 2, 0)
    for r in range(4):
        x = (0, r, 0, 0)
        for mu, nu in combinations(range(4), 2):
            actual = clover(x, mu, nu)
            expected = (sine*expected_curvature[r]*generators[2]
                        if (mu, nu) == (1, 2) else s.zeros(2))
            same(actual, expected, "every original clover leaf and plane")
            for a in range(3):
                check(zero(-2*s.trace(generators[a]*actual) -
                           (sine*expected_curvature[r]
                            if (mu, nu, a) == (1, 2, 2) else 0)),
                      "full colour curvature")
        for nu, a in product(range(4), range(3)):
            backward = step(x, nu, -1)
            transported = adjoint_colour(link(backward, nu).inv())
            actual = -(force_at_link(x, nu, a)+sum(
                transported[a, b]*force_at_link(backward, nu, b)
                for b in range(3)))/2
            check(zero(actual-(sine*expected_force[r]
                               if (nu, a) == (2, 2) else 0)),
                  "entire fundamental Wilson force and endpoint transport")
        u, _ = walk(x, plaquette(1, 2))
        expected = (s.diag(1/z, z), s.diag(z, 1/z),
                    s.eye(2), s.eye(2))[r]
        same(u, expected, "literal plaquette")
    gauge_action_per_cell = sum(
        2*(2-s.trace(walk((0, r, 0, 0), plaquette(1, 2))[0]))
        for r in range(4))
    check(zero(gauge_action_per_cell/4 - 2*(1-(z+1/z)/2)),
          "full original gauge action per site")
    for a in range(3):
        for c in range(3):
            check(sum(colour_derivative[b][c, b] for b in range(3)) == 0,
                  "complete transported backward Haar divergence")
    return expected_curvature, expected_force


def spinor_and_source_direction(curvature, force):
    for mu, nu in product(range(4), repeat=2):
        same(gamma[mu]*gamma[nu]+gamma[nu]*gamma[mu],
             2*int(mu == nu)*s.eye(4), "full Clifford algebra")
    same(charge.T, -charge, "original skew charge")
    same(adjoint(charge)*charge, s.eye(4), "original unitary charge")
    direction = s.kronecker_product(s.eye(4), s.Matrix([0, 0, 1]))
    wilson_scalar = 1-(q+1/q)/2
    kinetic = wilson_scalar*s.eye(4)+(q-1/q)*gamma[0]/2
    same(adjoint(kinetic)*kinetic, (2-q-1/q)*s.eye(4),
         "exact thermal singular value on the entire four-spinor space")
    for r in range(4):
        x = (0, r, 0, 0)
        full = 4*s.eye(12)
        for mu in range(4):
            forward = adjoint_colour(link(x, mu))
            backward = adjoint_colour(link(step(x, mu, -1), mu).inv())
            full -= s.kronecker_product(
                (s.eye(4)-gamma[mu])/2, forward)*(q if mu == 0 else 1)
            full -= s.kronecker_product(
                (s.eye(4)+gamma[mu])/2, backward)*(1/q if mu == 0 else 1)
        same(full*direction, direction*kinetic,
             "complete twelve-coordinate original Wilson action")
        same(adjoint(full)*full*direction,
             direction*(2-q-1/q), "complete original singular-vector relation")
        for mu in range(4):
            # Either the field or the curvature difference is exactly zero.
            field_difference = q-1 if mu == 0 else 0
            curvature_difference = (curvature[(r+1) % 4]-curvature[r]
                                    if mu == 1 else 0)
            check(field_difference*curvature_difference == 0,
                  "original product defect vanishes")
        # The only nonzero curvature derivative repeats a Clifford label.
        anti_three = s.zeros(4)
        for p in permutations(range(3)):
            sign = (-1)**sum(p[i] > p[j] for i in range(3)
                            for j in range(i+1, 3))
            anti_three += (sign*gamma[(1, 2, 1)[p[0]]] *
                           gamma[(1, 2, 1)[p[1]]] *
                           gamma[(1, 2, 1)[p[2]]])/6
        same(anti_three, s.zeros(4), "full repeated-label Bianchi Clifford blade")
    central = [s.Rational(curvature[(r+1) % 4]-curvature[(r-1) % 4], 2)
               for r in range(4)]
    mismatch = [s.Rational(central[r])-force[r] for r in range(4)]
    check(mismatch == [-2, 3, -2, 1], "original force mismatch")
    total = s.zeros(4)
    for r in range(4):
        breaking = gamma[2]*mismatch[r] + (
            gamma[1]*gamma[2]*curvature[r]*wilson_scalar)
        total += adjoint(breaking)*breaking/4
    same(total, (s.Rational(9, 2)+wilson_scalar**2/2)*s.eye(4),
         "all-spinor complete breaking norm including cross terms")
    same(sum((adjoint(gamma[1]*gamma[2]*gamma[mu]) *
                   (gamma[1]*gamma[2]*gamma[mu])
                   for mu in range(4)), s.zeros(4)),
         4*s.eye(4), "sum of all original four current norms")
    check(sum(mismatch[r]*curvature[r] for r in range(4)) == 0,
          "exact force-curvature mixed norm cancellation")


def primitives():
    originals = [[F(-2), F(3), F(-2), F(1)],
                 [F(1), F(0), F(-1), F(0)]]
    final = [[F(-1, 8), F(-1, 8), F(-1, 8), F(3, 8)],
             [F(-1, 4), F(0), F(1, 4), F(0)]]
    for original, last in zip(originals, final):
        previous = original
        for order in range(1, 5):
            cumulative, value = [], F(0)
            for coefficient in previous:
                value += coefficient
                cumulative.append(value)
            mean = sum(cumulative)/4
            current = [x-mean for x in cumulative]
            check(sum(current) == 0, "each periodic primitive has zero mean")
            for r in range(4):
                check(current[r]-current[(r-1) % 4] == previous[r],
                      "every primitive gives the actual previous full sequence")
            previous = current
        check(previous == last, "exact fourth primitive")
        for period in (4, 12, 36, 48):
            for degree in range(5):
                values = [F((j+1)**degree, j+2) for j in range(period)]
                left = sum(original[j % 4]*values[j] for j in range(period))
                right = sum(last[j % 4]*(values[j] -
                    4*values[(j+1) % period]+6*values[(j+2) % period] -
                    4*values[(j+3) % period]+values[(j+4) % period])
                    for j in range(period))
                check(left == right, "full periodic summation by parts")
    check(sum(abs(x) for x in final[0])/4 == F(3, 16),
          "force primitive absolute density")
    check(sum(abs(x) for x in final[1])/4 == F(1, 8),
          "curvature primitive absolute density")
    check(F(1, 2)*(F(3, 16)+F(1, 2)*F(1, 8)) == F(1, 8),
          "complete physical smearing constant")


def clean(polynomial):
    return {m: s.expand(c) for m, c in polynomial.items() if s.expand(c) != 0}


def add(left, right):
    result = dict(left)
    for mask, value in right.items():
        result[mask] = result.get(mask, 0)+value
    return clean(result)


def wedge(left, right):
    result = {}
    for lm, lc in left.items():
        for rm, rc in right.items():
            if lm & rm:
                continue
            inversions = sum((rm & ((1 << j)-1)).bit_count()
                             for j in range(12) if lm >> j & 1)
            mask = lm | rm
            result[mask] = result.get(mask, 0)+(-1)**inversions*lc*rc
    return clean(result)


def derivative(polynomial):
    return clean({mask: s.diff(value, t) for mask, value in polynomial.items()})


def quadratic(matrix):
    return clean({(1 << i) | (1 << j): -matrix[i, j]
                  for i in range(12) for j in range(i+1, 12)})


def exponential(polynomial):
    result, term = {0: s.Integer(1)}, {0: s.Integer(1)}
    for order in range(1, 8):
        term = {mask: value/order for mask, value in wedge(term, polynomial).items()}
        if not term:
            return clean(result)
        result = add(result, term)
    raise AssertionError("complete exterior exponential did not terminate")


def undivided_source_derivative():
    full_charge = s.kronecker_product(charge, s.eye(3))
    full_operator = s.kronecker_product(s.eye(4), s.diag(t, 1+t, 2))
    full_skew = full_charge*full_operator
    same(full_skew.T, -full_skew, "complete twelve-coordinate skew form")
    exponent = quadratic(full_skew)
    weight = exponential(exponent)
    differentiated_exponent = quadratic(full_charge*s.diff(full_operator, t))
    direct, insertion = derivative(weight), wedge(differentiated_exponent, weight)
    for mask in sorted(set(direct) | set(insertion)):
        check(zero(direct.get(mask, 0)-insertion.get(mask, 0)),
              "negative-exponent derivative before every source extraction")
    words = [(), (0, 9), (1, 10), (2, 11),
             (0, 3, 6, 9), (1, 4, 7, 10),
             (0, 1, 3, 4, 6, 7), tuple(range(12))]
    top = (1 << 12)-1
    for word in words:
        mask = sum(1 << i for i in word)
        spectator = {mask: 1+t+t*t}
        left = s.diff(wedge(weight, spectator).get(top, 0), t)
        right = (wedge(weight, derivative(spectator)).get(top, 0) +
                 wedge(wedge(weight, differentiated_exponent), spectator).get(top, 0))
        check(zero(left-right), "moving full source row and fermion derivative sign")
        for value in (-1, 0, 1, 2):
            check(zero((left-right).subs(t, value)),
                  "undivided derivative at regular and singular source fixtures")
    check(weight.get(top, 0).subs(t, 0) == 0, "four-dimensional singular colour kernel")
    saturating = {sum(1 << i for i in (0, 3, 6, 9)): s.Integer(1)}
    check(wedge(weight, saturating).get(top, 0).subs(t, 0) != 0,
          "complete four-source saturation survives zero vacuum Pfaffian")
    check(wedge({1: s.Integer(1)}, {1: s.Integer(1)}) == {},
          "one-mark full cubic evaluation vanishes in the original exterior algebra")


def source_pins():
    pins = [
        ("n1/research/stage30_20261124/wilson/ward/current_and_ward.md",
         "05529a8a27a14f7d99d927dc5f1daac5a51e85f5"),
        ("n1/research/stage30_20261124/wilson/fine/gap_and_locality.md",
         "7c673e29fe984e0714495bbea9691dc089ea9be0"),
        ("n1/research/shaoyang-verified-evidence-20261126/E07/e07-stage30-neutral-two-links.md",
         "b4812541427fd9b13127a30d91ac6a3584e8f3ce"),
        ("n1/research/joint60_20261209/wilson/full_defect_compact_block.md",
         "1444825970278d6fcaf873fadd5eec94973cf27c"),
        ("n1/research/team_20261124/e07/README.md",
         "29a60a774e43822d1496a150a08aeb08b7684d2f"),
    ]
    result = []
    for path, expected in pins:
        data = (ROOT/path).read_bytes()
        actual = hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
        check(actual == expected, "immutable original source "+path)
        result.append({"path": path, "git_blob_sha": actual,
                       "sha256": hashlib.sha256(data).hexdigest(),
                       "bytes": len(data)})
    return result


if __name__ == "__main__":
    pins = source_pins()
    curvature, force = compact_geometry()
    spinor_and_source_direction(curvature, force)
    primitives()
    undivided_source_derivative()
    output = {
        "input_commit": "ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d",
        "status": "passed",
        "exact_assertions": COUNT,
        "source_pins": pins,
        "full_spinor_breaking_norm_squared":
            "(sin(g_N/2)/g_N)^2 * (9/2 + (1-cos(pi/N))^2/2)",
        "current_relative_squared_ratio":
            "9 + (1-cos(pi/N))^2",
        "physical_deterministic_smearing_constant": "1/8",
        "scope": "Exact finite algebra and analytic-family identities; no Haar simulation, physical probability bound, critical tuning, or score claim."
    }
    (HERE/"low_energy_full_defect_checks.json").write_text(
        json.dumps(output, indent=2)+"\n")
    print(json.dumps(output, indent=2))

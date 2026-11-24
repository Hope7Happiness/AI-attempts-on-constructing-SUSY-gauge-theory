"""Exact filtered Majorana source, singular endpoint and valence-mass checks."""

from fractions import Fraction
from itertools import product
from math import prod
from pathlib import Path
from random import Random
from runpy import run_path

from sympy import I, Matrix, Rational, Symbol, atan, conjugate, diag, diff, eye, factor, integrate, oo, pi, simplify, zeros


pfaffian_minors = run_path(str(Path(__file__).with_name("fermion_refinement.py")))["pfaffian_minors"]


def pfaffian(matrix):
    return pfaffian_minors(matrix)(tuple(range(matrix.rows)))


def quaternion(alpha, beta):
    return Matrix([[alpha, beta], [-conjugate(beta), conjugate(alpha)]])


def chiral_matrix(upper):
    return zeros(upper.rows).row_join(upper).col_join((-upper.H).row_join(zeros(upper.cols)))


def unitary_mixing(cosine, sine, phase):
    diagonal = cosine * eye(2)
    return diagonal.row_join(-sine * phase.H).col_join((sine * phase).row_join(diagonal))


def check_projected_source():
    scalar = eye(2)
    first = quaternion(I, 0)
    second = quaternion(0, 1)
    assert first * second == -second * first
    left = unitary_mixing(Rational(3, 5), Rational(4, 5), first)
    right = unitary_mixing(Rational(4, 5), Rational(3, 5), second)
    assert left.H * left == right.H * right == eye(4)

    charge = diag(second, second, -second, -second)
    average = diag(scalar, scalar/2, scalar, scalar/2)
    row = (3*scalar/5).row_join(4*scalar/5)
    coarse = diag(row, row)
    assert coarse * coarse.H == eye(4)
    inverse_block = left * diag(2*scalar, scalar/2) * right.H
    contact_removed = chiral_matrix(inverse_block)
    fine = average.H * contact_removed.inv() * average
    site = 2*eye(8) - 4*average * (fine + 2*average.H*average).inv() * average.H
    assert site.inv() - eye(8)/2 == contact_removed
    assert (site.T * charge - charge * site).applyfunc(simplify) == zeros(8)
    assert (site*average - 2*average*(fine + 2*average.H*average).inv()*fine).applyfunc(simplify) == zeros(8)

    low = diag(scalar, zeros(2))
    projector = diag(left * low * left.H, right * low * right.H)
    assert projector**2 == projector == projector.H
    square = (site.H * site).applyfunc(simplify)
    assert square == Rational(4, 17)*projector + 2*(eye(8)-projector)
    assert projector.T * charge == charge * projector
    assert projector * average != average * projector
    assert projector * coarse.H * coarse != coarse.H * coarse * projector

    # Absorb the two factors of 1/sqrt(b) together at b=3.
    rows = coarse * projector * average
    source = rows.H * rows / 3
    compressed = (rows * fine.inv() * rows.H / 3).applyfunc(simplify)
    upper = compressed[:2, 2:]
    assert compressed == chiral_matrix(upper)
    expected = Rational(2, 3) * (9*scalar + 16*first) * (12*scalar - 12*second) / 625
    assert upper == expected and upper * first != first * upper
    norm_squared = Rational(43136, 390625)
    assert (upper.H * upper).applyfunc(simplify) == norm_squared * scalar
    assert source.T * charge == charge * source
    original_pfaffian = pfaffian((charge*fine).applyfunc(simplify))
    z = Symbol("z", real=True)
    assert factor((eye(4) + z*compressed).det() - (1 + norm_squared*z**2)**2) == 0
    relative_pfaffian = pfaffian((charge*(fine + z*source)).applyfunc(simplify)) / original_pfaffian
    assert factor(relative_pfaffian - 1 - z**2*norm_squared) == 0

    # Turn the same low quartet into an exact kernel and select the other quartet.
    # The inverse of chiral_matrix(M) has upper block -(M.H)^(-1).
    regular_inverse = chiral_matrix(left * diag(zeros(2), -2*scalar) * right.H)
    singular_fine = average.H * regular_inverse * average
    singular_site = 2*eye(8) - 4*average * (singular_fine + 2*average.H*average).inv() * average.H
    assert (singular_site.H * singular_site).applyfunc(simplify) == 2*(eye(8)-projector)
    regular_rows = coarse * (eye(8) - projector) * average
    assert regular_rows.rank() == 4
    null_columns = Matrix.hstack(*singular_fine.nullspace())
    assert null_columns.cols == 4 and (regular_rows * null_columns).applyfunc(simplify) == zeros(4)
    lifted = singular_fine + z * regular_rows.H * regular_rows / 3
    assert (lifted * null_columns).applyfunc(simplify) == zeros(8, 4)
    assert factor(pfaffian((charge*lifted).applyfunc(simplify))) == 0

    # Two complete quaternionic lines, with no truncation of either block.
    full = contact_removed / 3
    multi = (1 + 4*z**2/9) * (1 + z**2/36)
    assert factor((eye(8) + z*full).det() - multi**2) == 0
    assert factor(multi.expand().coeff(z, 2) - ((inverse_block.H*inverse_block).trace()/18)) == 0


def check_valence_mass():
    x = Symbol("x", positive=True)
    gap = atan(x) - x**2 / (1+x**2)
    assert factor(diff(gap, x) - (x-1)**2 / (1+x**2)**2) == 0
    assert gap.subs(x, 0) == 0
    assert atan(x).limit(x, 0) == 0 and atan(x).limit(x, "oo") == pi/2
    energy, mass = Symbol("r", positive=True), Symbol("m", positive=True)
    assert simplify(diff(atan(mass/energy), mass) - energy/(energy**2+mass**2)) == 0
    assert simplify(1/energy - energy/(energy**2+mass**2) -
                    mass**2/(energy*(energy**2+mass**2))) == 0
    assert simplify(mass**2/energy**2 - mass**2/(energy**2+mass**2) -
                    mass**4/(energy**2*(energy**2+mass**2))) == 0
    assert factor(mass/2 - mass**2*energy/(mass**2+energy**2) -
                  mass*(mass-energy)**2/(2*(mass**2+energy**2))) == 0

    # The original constant-profile force has a positive Hermitian mass derivative.
    kinetic = chiral_matrix(diag(eye(2), 3*eye(2)))
    squared = kinetic.H * kinetic
    positive = (3*eye(2)/5).row_join(4*eye(2)/5)
    negative = (4*eye(2)/5).row_join(-3*eye(2)/5)
    curvature = diag(positive, negative).H
    assert curvature.H * curvature == eye(4)
    for value in (Rational(0), Rational(2, 3), Rational(2)):
        force = (kinetic*curvature).H * (value*eye(8) + kinetic).inv() * curvature
        expected = -curvature.H * squared * (squared + value**2*eye(8)).inv() * curvature
        assert (force + force.H)/2 == expected
        contact_change = value**2 * curvature.H * (squared + value**2*eye(8)).inv() * curvature
        assert expected + eye(4) == contact_change
        band_floor = value**2 / (9 + value**2)
        assert (contact_change - band_floor*eye(4)).is_positive_semidefinite
    response = 2*x/(1+x**2)**2
    assert factor(diff(-1/(1+x**2), x)-response) == 0
    assert integrate(response, (x, 0, oo)) == 1
    assert integrate(x*response, (x, 0, oo)) == pi/2
    assert integrate(response, (x, Rational(1, 2), 2)) == Rational(3, 5)


def rooted_path(point, side):
    steps = []
    while side > 1:
        side //= 3
        for axis, coordinate in enumerate(point):
            digit = (coordinate // side) % 3
            steps.extend([axis] * (digit*side))
    return steps


def check_rooted_weights():
    offsets = ((1, 0, 0, 0), (1, -2, 3, 0), (-3, 2, 1, -1))
    side = 9
    for offset in offsets:
        counts = {3: 0, 9: 0, None: 0}
        for site in product(range(side), repeat=4):
            other = tuple(x + step for x, step in zip(site, offset))
            ancestor = next((scale for scale in (3, 9)
                             if all(x//scale == y//scale for x, y in zip(site, other))), None)
            counts[ancestor] += 1
        previous = 0
        for scale in (3, 9):
            same = prod(Fraction(max(0, scale-abs(step)), scale) for step in offset)
            assert counts[scale] == (same-previous)*side**4
            assert same-previous <= Fraction(3*sum(map(abs, offset)), scale)
            previous = same
        assert counts[None] == (1-previous)*side**4

    group_code = run_path(str(Path(__file__).with_name("sector_normalization.py")))
    group = group_code["check_group"]()
    identity, multiply, inverse = (group_code[name] for name in ("IDENTITY", "multiply", "inverse"))
    rng = Random(8327)
    links = {}

    def transport(start, word):
        position = list(start)
        value = identity
        for axis in word:
            edge = (tuple(position), axis)
            if edge not in links:
                links[edge] = rng.choice(group)
            value = multiply(value, links[edge])
            position[axis] += 1
        return tuple(position), value

    point, neighbor = (35, 34, 31, 36), (36, 32, 32, 36)
    ancestor = tuple(x-x%27 for x in point)
    trunk = rooted_path(ancestor, 81)
    origin = (0, 0, 0, 0)
    end, prefix = transport(origin, trunk)
    assert end == ancestor and prefix != identity
    tails, rooted = [], []
    for site in (point, neighbor):
        path = rooted_path(site, 81)
        assert path[:len(trunk)] == trunk and len(path)-len(trunk) <= 4*(27-1)
        end, whole = transport(origin, path)
        assert end == site
        end, suffix = transport(ancestor, path[len(trunk):])
        assert end == site and whole == multiply(prefix, suffix)
        rooted.append(whole)
        tails.append(suffix)
    assert any(multiply(prefix, tail) != multiply(tail, prefix) for tail in tails)
    assert multiply(inverse(rooted[0]), rooted[1]) == multiply(inverse(tails[0]), tails[1])

    weights = (Rational(1, 2), Rational(1, 3), Rational(1, 6))
    frames = (eye(2), quaternion(I, 0), quaternion(0, 1))
    mean = sum((weight*frame for weight, frame in zip(weights, frames)), zeros(2))
    loss = zeros(2)
    for wi, ui in zip(weights, frames):
        for wj, uj in zip(weights, frames):
            loss += wi*wj*(ui-uj).H*(ui-uj)/2
    assert (eye(2)-mean.H*mean-loss).applyfunc(simplify) == zeros(2)
    assert loss.applyfunc(simplify) == Rational(11, 18)*eye(2)


if __name__ == "__main__":
    check_projected_source()
    check_valence_mass()
    check_rooted_weights()
    print("Fine Majorana Pfaffian: 1 + (43136/390625) z^2; noncommuting quaternionic projection.")
    print("Exact zero quartet survives the nonzero filtered source; two-line determinant coefficients verified.")
    print("Valence-mass integral pi/2, positive infrared majorant and endpoint error checked exactly.")
    print("Hermitian supercurrent force: moments 1 and pi*r/2, band fraction 3/5, quadratic mass subtraction.")
    print("Triadic overlap counts, noncommuting common-root transport and exact Gram loss 11I/18.")

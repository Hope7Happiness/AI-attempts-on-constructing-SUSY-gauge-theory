"""Exact physical source readings from universal and field-dependent reference planes."""

from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path

from sympy import I, Matrix, Poly, Rational, binomial, diag, expand, eye, jacobi, zeros
from sympy.abc import t


def occupation_fixture():
    path = Path(__file__).with_name("check_chiral_occupation_source.py")
    spec = spec_from_file_location("occupation_fixture", path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


fixture = occupation_fixture()
unit_i = diag(I, -I)
unit_j = Matrix([[0, 1], [-1, 0]])
unit_k = unit_i * unit_j


def jacobi_test():
    count = 0
    for q in range(9):
        for n in range(q + 1):
            expected = sum(binomial(q, j) * binomial(q, n-j) * t**j for j in range(n+1))
            transformed = (1-t)**n * jacobi(n, q-n, q-n, (1+t)/(1-t))
            assert (transformed - expected).cancel() == 0
            if n:
                roots = Poly(expected, t).intervals(inf=-q*q-1, sup=0)
                assert len(roots) == n and all(mult == 1 for _, mult in roots)
            count += 1
    return count


def det(matrix):
    return matrix.det(method="domain-ge").expand()


def reference(frame, plus, minus, rank, slopes, signs):
    m = max(rank-2, 0)
    columns = []
    for pos in range(m):
        for line in (plus[pos], minus[pos]):
            columns.append(frame[:, fixture.coordinates([line])])
    for pos, slope in enumerate(slopes, start=m):
        positive = frame[:, fixture.coordinates([plus[pos]])]
        negative = frame[:, fixture.coordinates([minus[pos]])]
        columns.append(positive + signs[pos-m] * slope * negative)
    return Matrix.hstack(*columns) if columns else zeros(8, 0)


def universal(frame, rank):
    # At neutral rank x^2=t=2-sqrt(3). The two unnormalized slopes are
    # 1 and t because their squared odds are t(2+sqrt(3)), t(2-sqrt(3)).
    n = min(rank, 4-rank)
    x = Rational(2, 5)
    slopes = ([1, t] if n == 2 else [x]*n)
    strength_squared = t if n == 2 else x*x
    normalization = 1
    for slope in slopes:
        normalization *= 1+slope**2
    weight_sum = sum(comb(2, j)*comb(2, n-j)*strength_squared**j for j in range(n+1))
    counts = 0
    rotated = 0
    for plus, minus in product(permutations((0, 1)), permutations((2, 3))):
        for signs in product((-1, 1), repeat=n):
            reading = reference(eye(8), plus, minus, rank, slopes, signs)
            rotated += det(reading.H.xreplace({t.conjugate(): t}) * frame)
            counts += 1
    # The common factor x^|q-k| cancels before evaluating the polynomial.
    exact = 0
    for selected in combinations(range(4), rank):
        j = len(set(selected) & {2, 3}) - max(rank-2, 0)
        exact += strength_squared**j * det(frame[fixture.coordinates(selected), :])
    difference = expand(rotated*weight_sum - counts*normalization*exact)
    if n == 2:
        assert Poly(difference, t).rem(Poly(t**2-4*t+1, t)).is_zero
    else:
        assert difference == 0
    return counts


def adaptive(chiral_frame, rank, components):
    x = Rational(2, 5)
    m = max(rank-2, 0)
    conditions, readings = [], []
    for pos in range(m):
        for line in (pos, pos+2):
            pair = chiral_frame[:, fixture.coordinates([line])]
            conditions.append(pair)
            readings.append(pair)
    gram_weight = 1
    for pos, (positive, negative) in enumerate(components, start=m):
        u = chiral_frame[:, fixture.coordinates([pos])]
        v = chiral_frame[:, fixture.coordinates([pos+2])]
        conditions.append(u*positive+v*negative)
        readings.append(u+x*v*unit_i)
        gram_weight *= positive**2 + x*x*negative**2
    plane = Matrix.hstack(*conditions) if conditions else zeros(8, 0)
    probe = Matrix.hstack(*readings) if readings else zeros(8, 0)
    assert plane.H*plane == eye(2*rank)
    assert det(probe.H*plane) == gram_weight
    expected = sum(x**len(set(rows) ^ {0, 1}) * det(plane[fixture.coordinates(rows), :])
                   for rows in combinations(range(4), rank))
    assert expected == x**abs(2-rank)*gram_weight


def main():
    jacobi_cases = jacobi_test()
    mixed = fixture.rotate(0, 2, unit_i)*fixture.rotate(0, 3, unit_j)
    mixed *= fixture.rotate(1, 2, unit_k)*fixture.rotate(1, 3, unit_i)
    chiral = fixture.rotate(0, 1, unit_j)*fixture.rotate(2, 3, unit_k)
    angle_cases = [(1, 0), (0, 1), (Rational(3, 5), Rational(4, 5))]
    counts = adaptive_checks = 0
    for rank in range(5):
        for basis in (eye(8), mixed):
            counts += universal(basis[:, :2*rank], rank)
        for components in product(angle_cases, repeat=min(rank, 4-rank)):
            adaptive(chiral, rank, components)
            adaptive_checks += 1
    print(f"PASS: {jacobi_cases} Jacobi polynomials, {counts} rotated minors, "
          f"{adaptive_checks} adaptive source identities including singular and charged planes")


if __name__ == "__main__":
    main()

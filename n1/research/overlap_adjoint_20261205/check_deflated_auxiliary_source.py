"""Exact small quaternionic-line models for the physical low-mode correction."""

from sympy import Matrix, Poly, Rational, diag, eye, symbols, zeros


def rotate(size, i, j):
    rotation = eye(size)
    rotation[i, i] = rotation[j, j] = Rational(3, 5)
    rotation[i, j] = Rational(4, 5)
    rotation[j, i] = -Rational(4, 5)
    return rotation


def bounded(matrix, bound):
    return (bound**2 * eye(matrix.cols) - matrix.T * matrix).is_positive_semidefinite


def protected_words():
    # Independent six-line fixture. The marked rows see a chiral zero and
    # an invertible mixed pair. Two further hard lines carry bulk weight.
    chir = diag(1, -1, 1, -1, 1, -1)
    low = diag(1, 1, 0, 0, 0, 0)
    hard = eye(6)-low
    basis = rotate(6, 2, 3)*rotate(6, 4, 5)
    signs = diag(-1, 1, 1, -1, 1, -1)
    exact = (eye(6)+chir*basis*signs*basis.T)/2
    basis *= rotate(6, 2, 4)*rotate(6, 3, 5)
    values = (-2, 3, 2, -4, 4, -3)
    smoothed = [Rational((8+v)**12-(8-v)**12, (8+v)**12+(8-v)**12)
                for v in values]
    finite = (eye(6)+chir*basis*diag(*smoothed)*basis.T)/2
    rows = Matrix([[Rational(3, 5), 0, Rational(4, 5), 0, 0, 0],
                   [0, Rational(4, 5), 0, Rational(3, 5), 0, 0]])
    hard_responses = (exact+low).inv()*hard*rows.T
    independent = Matrix.hstack(hard_responses, chir*hard_responses).columnspace()
    columns = Matrix.hstack(*independent)
    protected = columns*(columns.T*columns).inv()*columns.T
    residual = hard-protected
    modified = exact+residual*(finite-exact)*residual
    assert (modified+low).inv()*hard*rows.T == hard_responses
    scalar = (modified+low).det()/(exact+low).det()
    assert scalar > 0 and scalar != 1 and modified.T*chir == chir*modified
    checks = 0
    for lift in (0, 1):
        for positive in (-2, 0, 1):
            for negative in (-3, 0, 2):
                source = rows.T*diag(positive, negative)*rows+lift*low
                assert (modified+source).det() == scalar*(exact+source).det()
                checks += 1
    return checks


def massive_trace_and_chiral_coefficients():
    # Complex quaternionic multiplicity doubles the trace of these line matrices.
    chir = diag(1, -1, 1, -1)
    basis = rotate(4, 0, 1)*rotate(4, 2, 3)
    free = (eye(4)+chir*basis*chir*basis.T)/2
    inv_free = free.inv()
    free_shift = inv_free-eye(4)
    assert free_shift.T == -free_shift
    marker = symbols("s")
    checked = 0
    for wilson_sign in (chir, -chir, diag(-1, -1, 1, 1)):
        operator = (eye(4)+chir*wilson_sign)/2
        increment = (operator-free)*inv_free
        for mass in (0, Rational(1, 16), Rational(2, 5), 1):
            massive = mass*eye(4)+(1-mass)*operator
            difference = massive*inv_free-eye(4)
            assert difference == (1-mass)*increment+mass*free_shift
            assert difference.trace() == (1-mass)*increment.trace()
        for tested in (operator, (eye(4)+Rational(7, 8)*chir*wilson_sign)/2):
            plus = (eye(4)+chir)/2
            centered = tested+marker*plus*(eye(4)-tested)
            additive = Poly((tested+marker*plus).det(), marker)
            restored = sum(additive.nth(i)*marker**i*(1-marker)**(2-i)
                           for i in range(3))
            assert Poly(centered.det()-restored, marker).is_zero
            checked += 1
    return checked


def main():
    # Each real matrix entry acts as that scalar on a full quaternionic line.
    # Doubling all rows and columns in the paired complex frame gives the
    # complex determinant squared, so the oriented Pfaffian here is det(D).
    chirality = diag(1, -1, 1, -1)
    chiral_rows = Matrix([[Rational(3, 5), 0, Rational(4, 5), 0],
                          [0, Rational(4, 5), 0, Rational(3, 5)]])
    assert chiral_rows * chiral_rows.T == eye(2)
    layers = 12
    delta = Rational(3, 5)**layers
    c = Rational(1, 4) - delta
    eta = 4*delta/c
    assert eta < 1
    cases = resolved = schur = noncommuting = 0
    for signs in ((-1, 1, 1, -1), (-1, -1, 1, -1),
                  (1, 1, 1, -1), (1, -1, 1, -1)):
        basis = rotate(4, 2, 3)
        exact_sign = basis * diag(*signs) * basis.T
        for left in range(2):
            partner = next(i for i in (2, 3) if signs[i] == signs[left])
            basis *= rotate(4, left, partner)
        assert basis * diag(*signs) * basis.T == exact_sign
        values = [s*a for s, a in zip(signs, (2, 3, 4, 2))]
        smoothed = [Rational((8+v)**layers-(8-v)**layers,
                             (8+v)**layers+(8-v)**layers) for v in values]
        finite = (eye(4)+chirality*basis*diag(*smoothed)*basis.T)/2
        exact = (eye(4)+chirality*exact_sign)/2
        assert (exact+exact.T)/2 == exact.T*exact
        projection = diag(*(int(exact[:, i] == zeros(4, 1)) for i in range(4)))
        high = eye(4)-projection
        assert (exact.T*exact - high/4).is_positive_semidefinite
        corrected = projection*exact*projection + high*finite*high
        assert corrected.T*chirality == chirality*corrected
        assert (corrected-finite).rank() <= 2*projection.rank()
        assert bounded(high*(finite-exact)*high, delta)
        if finite*projection != projection*finite:
            noncommuting += 1
        for u, v in ((0, 0), (1, 0), (0, 1), (2, 3)):
            source = chiral_rows.T * diag(u, v) * chiral_rows
            old, new = (exact+source).det(), (corrected+source).det()
            assert (1-eta)*old <= new and (1-eta)*new <= old
            if old == 0 and (finite+source).det() > 0:
                resolved += 1
            cases += 1
        for strength in (Rational(1, 3), Rational(3, 2)):
            source = strength*chiral_rows.T*chiral_rows
            for epsilon in (0, Rational(1, 7)):
                original = (exact+source+epsilon*eye(4)).inv()
                hybrid = (corrected+source+epsilon*eye(4)).inv()
                difference = strength*chiral_rows*(hybrid-original)*chiral_rows.T
                assert bounded(difference, delta/(4*c))
                assert bounded(high*original*high, 1/c)
                assert bounded(eye(2)-strength*chiral_rows*hybrid*chiral_rows.T, 1)
                schur += 1
    assert noncommuting and resolved
    protected = protected_words()
    mass_checks = massive_trace_and_chiral_coefficients()
    print(f"PASS: {cases} vacuum and additive-source comparisons, {resolved} exact zeros "
          f"lifted by the plain rational operator, {schur} terminal Schur comparisons, "
          f"{noncommuting} noncommuting low projections, {protected} protected source readings, "
          f"{mass_checks} exact and rational chiral polynomials")


if __name__ == "__main__":
    main()

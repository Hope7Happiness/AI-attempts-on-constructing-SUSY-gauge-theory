"""Exact algebra for the full Wilson current-pair contact note.

Run with Python 3 and SymPy. Every check uses integers, rationals, and
Gaussian rationals. No numerical lattice or gauge integral is evaluated.
"""
from collections import Counter
from itertools import combinations, product
import json

import sympy as s


axes = range(4)
planes = list(combinations(axes, 2))
zero = s.zeros(4)
unit = s.eye(4)
pauli = [s.Matrix([[0, 1], [1, 0]]),
         s.Matrix([[0, -s.I], [s.I, 0]]), s.diag(1, -1)]
gamma = [s.diag(1, 1, -1, -1)] + [
    s.zeros(2).row_join(s.I*p).col_join(
        (-s.I*p).row_join(s.zeros(2))) for p in pauli]
eps = s.Matrix([[0, 1], [-1, 0]])
charge = s.zeros(2).row_join(eps).col_join(eps.row_join(s.zeros(2)))
blade = {(a, b): gamma[a]*gamma[b] for a, b in planes}
x = s.symbols("x0:4", real=True)
square = sum(z*z for z in x)
counts = Counter()


def slash(v):
    return sum((a*g for a, g in zip(v, gamma)), zero)


def equal(label, left, right):
    difference = left-right
    if isinstance(difference, s.MatrixBase):
        difference = difference.applyfunc(s.expand)
        passed = difference == s.zeros(*difference.shape)
    else:
        difference = s.expand(difference)
        passed = difference == 0
    if not passed:
        raise AssertionError((label, difference))
    counts[label] += 1


def lap(poly):
    return sum(s.diff(poly, coordinate, 2) for coordinate in x)


def third_operator(mu, nu, v):
    norm = sum(a*a for a in v)
    return ((int(mu == nu)*unit-gamma[mu]*gamma[nu]/3)*norm*slash(v)
            -s.Rational(2, 3)*v[mu]*v[nu]*slash(v)
            +(gamma[mu]*v[nu]-gamma[nu]*v[mu])*norm/3)


def charge_and_clifford():
    equal("charge", charge.T, -charge)
    equal("charge", charge*charge, -unit)
    for mu, nu in product(axes, repeat=2):
        equal("Clifford", gamma[mu]*gamma[nu]+gamma[nu]*gamma[mu],
              2*int(mu == nu)*unit)
    for mu in axes:
        equal("charge", gamma[mu].T*charge, -charge*gamma[mu])
        for pair in planes:
            equal("ordered current transpose",
                  charge.inv()*(blade[pair]*gamma[mu]).T,
                  gamma[mu]*blade[pair]*charge.inv())
    equal("full bivector sum", sum((b*b for b in blade.values()), zero),
          -6*unit)
    for pair in planes:
        equal("full bivector sum",
              sum((b*blade[pair]*b for b in blade.values()), zero),
              2*blade[pair])


def full_pair_contraction():
    """All six planes and all spin entries; three color copies explicit."""
    vector = slash(x)
    for mu, nu in product(axes, repeat=2):
        total = zero.copy()
        for (r, t), (u, v) in product(planes, repeat=2):
            identity = int(r == u)*int(t == v)-int(r == v)*int(t == u)
            quadratic = (int(t == v)*x[r]*x[u]-int(t == u)*x[r]*x[v]
                         -int(r == v)*x[t]*x[u]+int(r == u)*x[t]*x[v])
            total += s.Rational(3, 2)*(square*identity-2*quadratic)*(
                blade[r, t]*gamma[mu]*vector*gamma[nu]*blade[u, v])
        expected = 3*(square*gamma[mu]*vector*gamma[nu]
                      +4*square*int(mu == nu)*vector
                      -8*x[mu]*x[nu]*vector)
        equal("full ordered Wick contraction", total, expected)
        equal("Majorana exchange", expected*charge.inv(),
              (3*(square*gamma[nu]*vector*gamma[mu]
                  +4*square*int(mu == nu)*vector
                  -8*x[mu]*x[nu]*vector)*charge.inv()).T)


def four_leaf_phases():
    """Original four leaves, with potential coordinates at edge midpoints."""
    phases = s.symbols("z0:4", nonzero=True)
    for r, t in planes:
        mean = (1+phases[r]**-2)*(1+phases[t]**-2)/4
        for first, second in ((r, t), (t, r)):
            actual = mean*(phases[first]**2-1)*phases[second]
            expected = ((phases[first]-1/phases[first])
                        *(phases[first]+1/phases[first])
                        *(phases[second]+1/phases[second])/4)
            equal("four clover leaf phases", s.cancel(actual-expected), 0)


def differential_identities():
    """The exact cubic operator, including all four output directions."""
    for nu in axes:
        equal("left divergence", sum((x[mu]*third_operator(mu, nu, x)
                                      for mu in axes), zero), zero)
        equal("left gamma trace", sum((gamma[mu]*third_operator(mu, nu, x)
                                       for mu in axes), zero), zero)
    for mu in axes:
        equal("right divergence", sum((third_operator(mu, nu, x)*x[nu]
                                       for nu in axes), zero), zero)
        equal("right gamma trace", sum((third_operator(mu, nu, x)*gamma[nu]
                                        for nu in axes), zero), zero)

    # These scalar derivatives are computed by SymPy from |x|^{-4};
    # multiplying by |x|^{10} leaves polynomial matrix identities.
    scalar = square**-2
    scalar_lap = lap(scalar)
    for mu, nu in product(axes, repeat=2):
        first = sum((gamma[rho]*s.diff(scalar_lap, x[rho])
                     for rho in axes), zero)
        second = sum((gamma[rho]*s.diff(scalar, x[mu], x[nu], x[rho])
                      for rho in axes), zero)
        actual = (int(mu == nu)*unit-gamma[mu]*gamma[nu]/3)*first
        actual -= s.Rational(2, 3)*second
        actual += (gamma[mu]*s.diff(scalar_lap, x[nu])
                   -gamma[nu]*s.diff(scalar_lap, x[mu]))/3
        actual = (square**5*actual).applyfunc(s.cancel)
        expected = -16*(square*gamma[mu]*slash(x)*gamma[nu]
                        +4*square*int(mu == nu)*slash(x)
                        -8*x[mu]*x[nu]*slash(x))
        equal("differential kernel", actual, expected)


def scalar_log_ball_integral(polynomial):
    """Integral of log(|x|^2)/|x|^2 times a polynomial, divided by pi^2."""
    value = s.S.Zero
    for powers, coefficient in s.Poly(s.expand(polynomial), *x).terms():
        if any(power % 2 for power in powers):
            continue
        halves = [power//2 for power in powers]
        total = sum(halves)
        numerator = s.prod(s.factorial(2*a)/(4**a*s.factorial(a))
                           for a in halves)
        value -= coefficient*numerator/(s.factorial(total+1)*(total+1)**2)
    return s.factor(value)


def independent_contact_integrals():
    """Direct polynomial differentiation and exact ball integration.

    Rotational covariance reconstructs the complete tensor from these
    scalar coefficients. No value is inferred from the final matrix formulas.
    """
    cutoff = (1-square)**8
    values = {}
    for name, test in (("linear", cutoff*(1+8*square)*x[0]),
                       ("cubic", cutoff*x[0]**3)):
        once = lap(test)
        twice = lap(once)
        first = scalar_log_ball_integral(s.diff(twice, x[0]))
        mixed = scalar_log_ball_integral(s.diff(once, x[1], x[1], x[0]))
        triple = scalar_log_ball_integral(s.diff(once, x[0], x[0], x[0]))
        values[name] = (first, mixed, triple-3*mixed)
    equal("linear radial integral", values["linear"][0], s.Integer(432))
    equal("linear radial integral", values["linear"][1], s.Integer(72))
    equal("linear radial integral", values["linear"][2], s.Integer(0))
    equal("cubic radial integral", values["cubic"][0], s.Rational(4663, 35))
    equal("cubic radial integral", values["cubic"][1], s.Integer(3))
    equal("cubic radial integral", values["cubic"][2], s.Rational(4033, 35))

    for name in ("linear", "cubic"):
        first, mixed, cubic = values[name]
        factor = 1 if name == "linear" else square
        for mu, nu in product(axes, repeat=2):
            integral = ((int(mu == nu)*unit-gamma[mu]*gamma[nu]/3)
                        *first*factor*slash(x))
            integral -= s.Rational(2, 3)*(
                cubic*x[mu]*x[nu]*slash(x)
                +mixed*factor*(int(mu == nu)*slash(x)
                                +gamma[mu]*x[nu]+gamma[nu]*x[mu]))
            integral += first*factor*(gamma[mu]*x[nu]-gamma[nu]*x[mu])/3
            actual = -s.Rational(3, 64)*integral
            if name == "linear":
                expected = (-s.Rational(27, 4)*gamma[mu]*slash(x)*gamma[nu]
                            -18*int(mu == nu)*slash(x)
                            +9*(gamma[mu]*x[nu]+gamma[nu]*x[mu]))
            else:
                # The cubic polarization has third derivative 6 v*v*v.
                expected = s.Rational(6, 13440)*(
                    -4663*square*gamma[mu]*slash(x)*gamma[nu]
                    -13779*int(mu == nu)*square*slash(x)
                    +4873*square*(gamma[mu]*x[nu]+gamma[nu]*x[mu])
                    +8066*x[mu]*x[nu]*slash(x))
            equal(name+" contact matrix", actual, expected)
    return {name: [str(value) for value in row] for name, row in values.items()}


def all_taylor_jets():
    cutoff = (1-square)**8
    for powers in product(range(4), repeat=4):
        degree = sum(powers)
        if degree > 3:
            continue
        monomial = s.prod(coordinate**power for coordinate, power in zip(x, powers))
        subtraction = cutoff*(1+8*square)*monomial if degree <= 1 else cutoff*monomial
        remainder = s.Poly(s.expand(monomial-subtraction), *x)
        low_degree = sum(coefficient*s.prod(coordinate**power
                         for coordinate, power in zip(x, exponents))
                         for exponents, coefficient in remainder.terms()
                         if sum(exponents) <= 3)
        equal("all degree-three test monomials", low_degree, 0)


if __name__ == "__main__":
    charge_and_clifford()
    four_leaf_phases()
    full_pair_contraction()
    differential_identities()
    radial = independent_contact_integrals()
    all_taylor_jets()
    receipt = {
        "status": "passed",
        "arithmetic": "exact SymPy integers, rationals, and Gaussian rationals",
        "groups": dict(sorted(counts.items())),
        "assertions": sum(counts.values()),
        "independent_radial_coefficients": radial,
        "spinor_outputs": 4,
        "color_multiplicity": 3,
        "curvature_planes": 6,
        "claim": "Full current-pair Clifford contraction, conserved differential extension, and exact local contact coefficients",
        "excluded": "No physical gauge integration, interacting continuum claim, or milestone completion",
    }
    print(json.dumps(receipt, indent=2, sort_keys=True))

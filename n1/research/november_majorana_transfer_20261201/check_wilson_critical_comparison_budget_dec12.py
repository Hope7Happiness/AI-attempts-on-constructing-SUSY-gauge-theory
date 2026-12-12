"""Exact checks of the comparison budget and the one-loop rational margin."""
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
from math import comb
from pathlib import Path
import json
import sympy as s

spec = spec_from_file_location("cofactor_fixture", Path(__file__).with_name(
    "check_wilson_signed_source_moments_dec12.py"))
fixture = module_from_spec(spec)
spec.loader.exec_module(fixture)
counts = Counter()


def check(group, condition):
    if not condition:
        raise AssertionError(group)
    counts[group] += 1


def mass_lowering():
    charge = s.kronecker_product(s.diag(fixture.charge4, fixture.charge4), s.eye(3))
    lifted = s.kronecker_product(fixture.base8, s.eye(3))
    lower = s.diag(*([1]*12+[0]*12))
    vacuum = fixture.pf(-charge*lifted)
    # For h=t-1/t, the exact shear norm is t. At the singular h=2,
    # the stronger rational fixture bound with t=2 is verified instead.
    for h, shear in ((s.Integer(0), s.Integer(1)),
                     (s.Rational(3, 2), s.Integer(2)),
                     (s.Integer(2), s.Integer(2)),
                     (s.Rational(8, 3), s.Integer(3)),
                     (s.Rational(15, 4), s.Integer(4)),
                     (s.Rational(24, 5), s.Integer(5))):
        target = lifted-h*lower
        skew = -charge*target
        factor = max(1, h-1)
        if h != 2:
            check("exact shear norm", s.factor(shear-1/shear-h) == 0)
        check("full vacuum penalty", abs(fixture.pf(skew)/vacuum) <= factor**6)
        for degree in range(0, 25, 2):
            k = degree//2
            for rows in {tuple(range(degree)), tuple(range(24-degree, 24))}:
                rest = [i for i in range(24) if i not in rows]
                coefficient = (-1)**sum(i-j for j, i in enumerate(rows))*fixture.pf(skew.extract(rest, rest))
                bound = shear**k*factor**(min(12, 24-degree)//2)
                check("full source penalty", abs(coefficient/vacuum) <= bound)
                if h == 2 and degree < 12:
                    check("singular subdegree", coefficient == 0)
                elif h == 2 and rows == tuple(range(12)):
                    check("singular saturated degree", coefficient != 0)
        # The vacuum-rank penalty is sharp in the abstract accretive class.
        if h > 2:
            scalar_target = s.eye(24)-h*lower
            check("sharp vacuum exponent", abs(fixture.pf(-charge*scalar_target)
                    /fixture.pf(-charge)) == factor**6)


def one_loop():
    u = s.symbols("u0:4")
    hats = 2*sum(u)
    pairs = sum(u[i]*u[j] for i in range(4) for j in range(i))
    wilson = hats+2*pairs
    numerator = 4*hats-wilson
    denominator = 2*hats*wilson

    def average(poly):
        return sum(c*s.prod(s.Rational(comb(2*n, n), 2**n) for n in powers)
                   for powers, c in s.Poly(s.expand(poly), *u).terms())

    check("numerator nonnegative decomposition", s.expand(numerator
        -2*sum(u[i]+u[j]-u[i]*u[j] for i in range(4) for j in range(i))) == 0)
    for poly, expected in ((sum(u)**3, 88),
                           (sum(u)**2*pairs, 159),
                           (sum(u)*pairs**2, 312),
                           (numerator, 12),
                           (numerator*denominator, 4320)):
        check("exact Brillouin moments", average(poly) == expected)
    check("moment assembly", 16*(3*88+2*159-312) == 4320)
    check("weighted Cauchy margin", s.Rational(2*12**2, 4320) == s.Rational(1, 15))
    # Distinct denominator values on numerator-positive points make
    # equality in weighted Cauchy impossible by continuity.
    p = {ui: 1 for ui in u}
    q = {ui: s.Rational(1, 2) for ui in u}
    check("strict Cauchy numerator", numerator.subs(p) > 0 and numerator.subs(q) > 0)
    check("strict Cauchy denominator", denominator.subs(p) != denominator.subs(q))


if __name__ == "__main__":
    mass_lowering()
    one_loop()
    print(json.dumps({"checks": dict(sorted(counts.items())),
                      "total": sum(counts.values()),
                      "scope": "Finite full-spinor-color cofactors and exact one-loop polynomial moments only."},
                     indent=2))

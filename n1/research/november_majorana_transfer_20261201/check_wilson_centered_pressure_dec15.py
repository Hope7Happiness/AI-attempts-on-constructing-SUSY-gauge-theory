"""Exact diagnostics for the centered signed Wilson comparison, issue 270."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

checks = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError((label, checks))
    checks[label] += 1


def floor_test():
    # Direct sums of real skew pairs. Pair order and orientation are arbitrary.
    for a, b, c in product(range(-3, 4), repeat=3):
        vals = [F(a, 5), F(b, 3), F(c, 7)]
        for t in [F(1, 32), F(1, 4), F(1, 2)]:
            floor = prod(max(t, abs(x)) for x in vals)
            regular = prod(x*x+t*t for x in vals)
            check('oriented', prod(vals) <= abs(prod(vals)) <= floor)
            check('pair square', floor**2 <= regular)
            if all(abs(x) >= t for x in vals):
                check('reverse without floor', floor == abs(prod(vals)))
                check('regularization ratio', regular/floor**2 ==
                      prod(1+(t/x)**2 for x in vals))
            for d in [F(-2), F(0), t, F(7)]:
                changed = vals[:-1]+[d]
                other = prod(max(t, abs(x)) for x in changed)
                other2 = prod(x*x+t*t for x in changed)
                check('seam floor rank', t/7 <= other/floor <= 7/t)
                check('seam trace rank', (t/8)**2 <= other2/regular <= (8/t)**2)


def anchor_test():
    # Rational probabilities in positive-anchor units. Work also in pure
    # units by dividing the weights by the anchor before normalization.
    for anchor, leading, loss, w, sign in product(
            [(F(1, 3), F(7, 5), F(11, 2)), (F(4), F(1, 8), F(5, 9))],
            [F(1, 8), F(1), F(9, 4)], [F(6, 5), F(2), F(7, 2)],
            [F(1, 8), F(4, 7), F(1)], [-1, 0, 1]):
        weights = (F(4, 5), F(19, 100), F(1, 100))
        raw = [x/y for x, y in zip(weights, anchor)]
        pure = [z/sum(raw) for z in raw]
        tilted = [x*y for x, y in zip(pure, anchor)]
        z = sum(tilted)
        check('positive probability', [x/z for x in tilted] == list(weights))
        # The restricted law has no contribution from the last two points.
        cut = [w, F(0), F(0)]
        scaled = [loss, 1/loss, F(3)]
        upper = [x*y*leading for x, y in zip(anchor, scaled)]
        signed = upper[:2]+[upper[-1]*sign]
        signed_ratio = sum(x*y for x, y in zip(pure, signed))/z
        restricted = sum(x*y*t for x, y, t in zip(pure, signed, cut))/z
        mass = sum(x*y for x, y in zip(weights, cut))
        check('integrated comparison fixture', signed_ratio >= restricted > 0)
        check('restricted lower', restricted >= mass*leading/loss)
        check('exception retained', mass-weights[2] >= mass/2)
        for p in range(6):
            rare = weights[2]*scaled[2]**p
            adj = [x**(1-p)*(y/leading)**p for x, y in zip(anchor, upper)]
            check('pure change', pure[2]*adj[2]/z == rare)
            check('Cauchy exceptional', rare**2 <=
                  pure[2]*sum(x*y*y for x, y in zip(pure, adj))/z**2)
            mom = sum(x*y**p for x, y in zip(weights, scaled))
            actual = sum(x*(y/(a*signed_ratio))**p
                         for x, y, a in zip(weights, upper, anchor))
            check('exact cancellation', actual == mom/(signed_ratio/leading)**p)
            check('positive normalized bound', actual <=
                  (loss**p+rare)*(2*loss/mass)**p)
        if sign < 0:
            check('unrestricted deletion fails', signed_ratio <
                  sum(x*y for x, y in zip(pure[:2], signed[:2]))/z)


def rates():
    for j in range(1, 80):
        u = F(3*j, 8*79)
        s = 1+F(1, 2000)+u
        check('height', 2 > s)
        check('support', 1-2*u >= F(1, 4))
        check('inverse square', F(8, 5)-2*u > 0)
        check('rare cost', s > 1 > F(4, 5))
        v = [F(2**i, 2**j) for i in range(j+4)]
        check('dyadic sum', sum(x*x for x in v) <= F(4, 3)*v[-1]**2)
        check('dyadic bottom', sum(1/(x*x) for x in v) <= F(4, 3)/v[0]**2)
    for side, a, sign in product(range(9, 105), range(-4, 5), [-1, 1]):
        n = 8*((side+7)//8)
        delta = F((1-sign)*a, 183)
        base = F(8, 63)
        pressure = lambda l: l**4*(base+delta)+l**3
        check('common density', pressure(side)/side**4-pressure(n)/n**4 ==
              F(1, side)-F(1, n))
        check('surface transfer', abs(pressure(n)/n**4-base-delta) <=
              F(1, side))


floor_test()
anchor_test()
rates()
print(dict(checks))
print(sum(checks.values()), "exact checks passed")

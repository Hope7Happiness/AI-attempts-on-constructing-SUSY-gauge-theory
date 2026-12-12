"""Enumerate every quartet mask in a rational finite-mass sector mixture."""

from fractions import Fraction as F
from itertools import product
from math import prod


def mask_probabilities(squares, mass, threshold, charge):
    weights = [u+mass**2*(1-u) for u in squares]
    chances = [mass**2*(1-u)/weight for u, weight in zip(squares, weights)]
    event, no_hard, total = F(0), F(0), F(0)
    for mask in product((0, 1), repeat=len(squares)):
        chance = prod(p if mark else 1-p for p, mark in zip(chances, mask))
        total += chance
        if sum(mark for mark, u in zip(mask, squares) if u < threshold) == abs(charge):
            event += chance
            if all(not mark for mark, u in zip(mask, squares) if u >= threshold):
                no_hard += chance
    assert total == 1
    return prod(weights), event, no_hard


def check(mass):
    threshold = F(1, 4)  # Squared singular-value threshold, with equality in the hard band.
    # Each field has four quartet slots. The last two fields have excess nullity.
    fields = (
        (0, F(2), (F(1, 12), F(1, 4), F(1, 3), F(1))),
        (0, F(3), (F(1, 5), F(1, 4), F(2, 3), F(1))),
        (1, F(5), (F(0), F(1, 8), F(1, 4), F(1))),
        (1, F(7), (F(0), F(1, 7), F(3, 4), F(1))),
        (-1, F(11), (F(0), F(1, 12), F(2, 3), F(1))),
        (0, F(13), (F(0), F(1, 5), F(1, 4), F(1))),
        (1, F(17), (F(0), F(0), F(1, 6), F(1, 4))),
    )
    reduced = dict.fromkeys((-1, 0, 1), F(0))
    soft_events, all_events, dressed = reduced.copy(), reduced.copy(), reduced.copy()
    sea = F(0)
    for charge, gauge_weight, squares in fields:
        pf, event, no_hard = mask_probabilities(squares, mass, threshold, charge)
        sea += gauge_weight*pf
        residue = prod(u for u in squares if u) if squares.count(0) == abs(charge) else F(0)
        hard = prod(1+mass**2*(1/u-1) for u in squares if u >= threshold)
        power = mass**(2*abs(charge))
        assert pf*event == power*residue*hard and pf*no_hard == power*residue
        reduced[charge] += gauge_weight*residue
        dressed[charge] += gauge_weight*residue*hard
        soft_events[charge] += gauge_weight*pf*event
        all_events[charge] += gauge_weight*pf*no_hard

    for k in (-1, 0, 1):
        assert 0 < all_events[k]/sea < soft_events[k]/sea < 1
        odds = (soft_events[k]/sea)/(soft_events[0]/sea)
        undressed = mass**(2*abs(k))*reduced[k]/reduced[0]
        # Full-law finite-cutoff ratio is the ratio of the two sector hard means.
        assert odds/undressed == (dressed[k]/reduced[k])/(dressed[0]/reduced[0])
        if k:
            assert odds != undressed


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    for mass in (F(1, 6), F(1, 11)):
        check(mass)
    print("PASS: all quartet masks at two masses, both charge signs, hard-band threshold equality,")
    print("two accidental-nullity strata, and the integrated charged-to-neutral odds.")

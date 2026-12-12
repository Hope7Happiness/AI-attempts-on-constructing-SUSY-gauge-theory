"""Finite rational product checks for radius.md, independent of gauge sampling."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement as spectra
from math import prod

counts = Counter()


def check(what, condition):
    if not condition:
        raise AssertionError(what)
    counts[what] += 1


# Square singular values. The transition need only lie between 0 and 1.
def mass(squared, scale):
    if squared <= scale:
        weight = 1
    elif squared >= 4*scale:
        weight = 0
    else:
        weight = (4*scale-squared)/(3*scale)
    return squared+scale*weight**2*(1-squared)


for v2 in (F(1, 16), F(1, 64)):
    for eta in (F(1, 2), F(1, 7), F(1, 16)):
        u2 = v2*eta/5
        grid = [F(0), u2/2, u2, 3*u2/2, 4*u2, 5*u2, v2, 3*v2, 4*v2, F(1)]
        mixtures = [[], [], []]
        for j, row in enumerate(spectra(grid, 4)):
            vacuum = prod(row)
            low = sum(x <= 4*u2 for x in row)
            fu = prod(mass(x, u2) for x in row)
            fv = prod(mass(x, v2) for x in row)
            clipped = prod(max(x, u2) for x in row)
            high = prod(max(x, 5*u2) for x in row)
            W = [prod(row[k:]) for k in range(5)]
            check("hard gap maximum", clipped == max(u2**k*w for k, w in enumerate(W)))
            check("no rank factor", vacuum <= clipped <= fu <= high <= fv)
            check("count transfer", low*fu <= eta*fv)
            check("good event", low > 0 or fu == vacuum)
            check("nonzero at charged saturation", fu > 0)
            check("even degrees", all(u2**k*w <= fu for k, w in enumerate(W)))
            check("odd degrees squared", all(u2**(2*k+1)*W[k]*W[k+1] <= fu**2
                                                for k in range(4)))
            mixtures[j % len(mixtures)].append((vacuum, fu, fv, low, W))
        for rows in mixtures:
            z0 = sum(r[0] for r in rows)
            zu = sum(r[1] for r in rows)
            zv = sum(r[2] for r in rows)
            good = sum(r[1] for r in rows if r[3] == 0)
            numerator = sum(r[1]*r[3] for r in rows)
            check("tilted probability", 0 < good <= z0 <= zu <= zv)
            check("tilted mean", 1-good/zu <= numerator/zu <= eta*zv/z0)
            for k in range(5):
                check("integrated exterior", u2**k*sum(r[4][k] for r in rows) <= zu)

print(sum(counts.values()), "checks passed", dict(counts))

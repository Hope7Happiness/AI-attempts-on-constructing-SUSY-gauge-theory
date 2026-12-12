"""Enclose the two massless compact current residues at t=N/4 and N/3."""

from argparse import ArgumentParser
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import factorial, prod

from flint import arb, ctx


def mixing_residues(period):
    if period < 12 or period % 12:
        raise ValueError("The two separated integer probes require a multiple of twelve.")
    centers = (period // 4, period // 3)
    slices = sorted({s for t in centers for s in (t - 1, t + 1)})
    totals = {s: [arb(0), arb(0)] for s in slices}

    @lru_cache(maxsize=None)
    def trig(index):
        return (arb(index) / period).sin_cos_pi()

    ap = [trig(2 * j + 1) for j in range(period)]
    phases = {
        s: [
            (trig((2 * j + 1) * s)[0] * sine / period,
             trig((2 * j + 1) * s)[1] / period)
            for j, (sine, _) in enumerate(ap)
        ] for s in slices
    }
    pairs = tuple(combinations(range(3), 2))
    for modes in combinations_with_replacement(range(period // 2 + 1), 3):
        if not any(modes):
            # At k=0 both undifferenced terms are constant on every selected slice.
            continue
        multiplicity = (6 // prod(factorial(modes.count(j)) for j in set(modes))
                        * 2 ** sum(j not in (0, period // 2) for j in modes))
        h2 = [trig(j)[1]**2 for j in modes]
        x = [4 * trig(j)[0]**2 for j in modes]
        vv = [trig(2 * j)[0]**2 for j in modes]
        a = sum(x) / 2
        ub = 1 + a
        electric = 3 * (1 + ub) * sum(h * (2*a - d) for h, d in zip(h2, x)) / 4
        magnetic = 3 * sum(h2[i] * h2[j] * (x[i] + x[j]) for i, j in pairs) / 2
        mixed = 3 * sum(h2[i] * vv[j] + h2[j] * vv[i] for i, j in pairs) / 2
        sinh_b = (a * (2 + a)).sqrt()
        decay = 1 / (ub + sinh_b)
        image_denominator = 1 - decay**period
        q2 = 1 + sum(vv)
        inverse = [1 / ((a*a + q2 - 2*a*z).sqrt() + a - z) for _, z in ap]
        for s in slices:
            forward, backward = decay**s, decay**(period - s)
            G = (forward + backward) / (sinh_b * image_denominator)
            V = (forward - backward) / image_denominator
            U = sum(sine * f for (sine, _), f in zip(phases[s], inverse))
            H = sum(cosine * f for (_, cosine), f in zip(phases[s], inverse))
            totals[s][0] += multiplicity * 4 * (electric - magnetic) * G * U
            totals[s][1] -= multiplicity * 4 * (electric * G * U + mixed * V * H)

    # N^5 times the centered difference, including the spatial N^-3.
    return [tuple(period**2*(right-left)/2
                  for right, left in zip(totals[t+1], totals[t-1])) for t in centers]


def outward(value):
    return (int(value.lower().floor().unique_fmpz()),
            int(value.upper().ceil().unique_fmpz()))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("periods", nargs="*", type=int, default=[12, 24, 96])
    args = parser.parse_args()
    ctx.prec = 156
    for period in args.periods:
        first, second = mixing_residues(period)
        for t, (s1, tau1) in zip((period//4, period//3), (first, second)):
            if not (s1 < 0 and tau1 > 0):
                raise ArithmeticError("Current signs unresolved.")
            print(period, t, "s1", outward(s1), "tau1", outward(tau1),
                  "1000000 A", outward(-10**6*s1/tau1), flush=True)
        cross = first[0]*second[1] - second[0]*first[1]
        print(period, "cross", outward(cross), flush=True)
        if period in (12, 24, 96) and not cross < 0:
            raise ArithmeticError("Two-distance obstruction unresolved.")

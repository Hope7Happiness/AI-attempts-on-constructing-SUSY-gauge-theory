"""Finite checks for the hard spectral bands. Standard library, no field sampling."""

from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import exp, expm1, fsum, prod, sqrt


def marginals():
    # Compare an uncompressed polynomial expansion against the exact
    # conditional factor and retention of every low label.
    threshold = F(1, 4)
    values = (F(0), F(1, 16), threshold, F(1, 3), F(1, 2), F(1))
    cases = 0
    for spectrum in combinations_with_replacement(values, 4):
        for y, d in product((F(0), F(1, 3), F(2)), (F(1, 16), F(1, 7))):
            marked = [y*d**4*(1-v)**2/(v+d*d*(1-v)) for v in spectrum]
            low = [i for i, v in enumerate(spectrum) if v <= threshold]
            high = [i for i in range(len(spectrum)) if i not in low]
            odds = [marked[i]/spectrum[i] for i in high]
            factor = prod(1+r for r in odds)
            assert sum(odds) <= len(high)*y*d**4/threshold**2
            groups = {}
            for bits in product((0, 1), repeat=4):
                key = tuple(bits[i] for i in low)
                weight = prod(marked[i] if flag else spectrum[i]
                              for i, flag in enumerate(bits))
                retain = prod(marked[i] if bits[i] and i in low else spectrum[i]
                              for i in range(4))
                if any(not bits[i] and not spectrum[i] for i in low):
                    assert weight == retain == 0
                assert weight == retain*prod(r for i, r in zip(high, odds) if bits[i])
                groups[key] = groups.get(key, 0) + weight
            for key, actual in groups.items():
                labels = dict(zip(low, key))
                low_value = prod(marked[i] if labels.get(i, 0) else spectrum[i]
                                 for i in range(4))
                assert actual == factor*low_value
                cases += 1
            assert sum(groups.values()) == prod(v+m for v, m in zip(spectrum, marked))
    return cases


def jumps():
    # Test both sides of each discrete jump, including ties and empty intervals.
    cases = 0
    for sites in combinations_with_replacement(range(1, 6), 4):
        for rates in product((0, 1, 3), repeat=4):
            for slope in (1, 2, 4):
                ends = [(sum(r for x, r in zip(sites, rates) if x < i),
                         sum(r for x, r in zip(sites, rates) if x <= i))
                        for i in range(1, 6)]
                error = max(abs(c - slope*i) for i, pair in enumerate(ends, start=1)
                            for c in pair)
                common = min(5*slope, sum(rates))
                for k in range(1, 2*common + 1):
                    pos = next(i for i, pair in enumerate(ends, start=1)
                               if 2*pair[1] >= k)
                    assert abs(2*slope*pos-k) <= 2*error
                    cases += 1
    return cases


def variation():
    # Double precision only. Direct common probability masses test the
    # exact Bernoulli/Poisson distance and the Poisson affinity bound.
    cases = 0
    for i in range(81):
        r = i/4
        common = min(1/(1+r), exp(-r)) + min(r/(1+r), r*exp(-r))
        assert abs(common - (1+r)*exp(-r)) <= 5e-16
        assert 1-common <= r*r/2 + 5e-16
        for j in range(1, 81):
            t = j/4
            p, q = exp(-r), exp(-t)
            distances = []
            affinities = []
            for k in range(150):
                distances.append(abs(p-q)/2)
                affinities.append(sqrt(p*q))
                p *= r/(k+1)
                q *= t/(k+1)
            assert abs(fsum(affinities)-exp(-(sqrt(r)-sqrt(t))**2/2)) < 5e-14
            upper = sqrt(-expm1(-(sqrt(r)-sqrt(t))**2))
            assert fsum(distances) <= min(upper, abs(r-t)) + 5e-14
            assert upper <= abs(r-t)/sqrt(t) + 5e-14
            cases += 1
    return cases


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    print("Exact marginal groups", marginals(), "exact coupled arrivals", jumps(),
          "floating mean pairs", variation())

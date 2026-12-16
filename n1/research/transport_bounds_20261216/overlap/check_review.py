"""Exact independent checks of the normalized count laws on three-label fixtures."""

from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import prod


def tv(u, v):
    return sum(abs(u.get(k, 0)-v.get(k, 0)) for k in u.keys() | v.keys())/2


def normalize(u):
    z = sum(u.values())
    return {k: v/z for k, v in u.items() if v}


def check(spec, y, h):
    d = F(1, 16)
    rows = []
    for v in spec:
        w = 1-v
        marked = y*d**4*w*w/(v+d*d*w)
        odds = y*d**4*w*w/((v+h*h*w)*(v+2*h*h*w))
        rows.append((v, marked-v*odds, odds))
    total = prod(v+r+v*a for v, r, a in rows)
    assert total > 0
    low = {}
    joint = {}
    reference = {}
    for mask in product((0, 1), repeat=len(spec)):
        value = prod(r if m else v for m, (v, r, _) in zip(mask, rows))
        low[mask] = value
        for hi in product((0, 1), repeat=len(spec)):
            prob = value*prod(a if k else 1 for k, (_, _, a) in zip(hi, rows))
            reference[mask, hi] = prob
            if all(not (l and k) for l, k in zip(mask, hi)):
                joint[mask, hi] = prob
    assert sum(joint.values()) == total
    marginal = normalize(low)
    physical = normalize(joint)
    trial = normalize(reference)
    # The exact joint law is the product law conditioned on disjoint sets.
    excluded = 1-total/sum(reference.values())
    assert tv(physical, trial) == excluded
    assert excluded <= sum(r/(v+r)*a/(1+a) for v, r, a in rows)
    assert excluded <= sum(a*(r+v*a)/(v+r+v*a) for v, r, a in rows)
    for mask in marginal:
        chosen = {hi: p for (m, hi), p in physical.items() if m == mask}
        cond = normalize(chosen)
        for hi, p in cond.items():
            assert all(m for m, v in zip(mask, spec) if v == 0)
            assert p == prod((a if k else 1)/(1+a)
                             for k, m, (_, _, a) in zip(hi, mask, rows) if not m)
    mean = sum((sum(lo)+sum(hi))*p for (lo, hi), p in physical.items())
    assert mean >= sum(a/(1+a) for _, _, a in rows)
    return total, mean, sum((sum(lo)+sum(hi))**2*p
                            for (lo, hi), p in physical.items())


def sharp():
    """Sharp jump and rational partial fractions, with atoms at h and zero."""
    n = 0
    for a, b in product((4, 7, 31, 257), (1, 2, 11)):
        h = F(1, a)
        d = h/b
        grid = sorted({F(i, 41) for i in range(42)} | {h, d, 2*h})
        mass = [F(k+1, 3*k+1) for k in range(len(grid))]
        g = []
        for t in grid:
            r, w = t*t, 1-t*t
            v = h*h
            s = w*w/((r+v*w)*(r+2*v*w))
            g.append(-s)
            if t > h:
                g[-1] += w*w/(r*(r+d*d*w))
                assert g[-1] == w*w*((3*v-d*d)*w*r+2*v*v*w*w)/(
                    r*(r+d*d*w)*(r+v*w)*(r+2*v*w))
            assert r/((r+v)*(r+2*v)) == 2/(r+2*v)-1/(r+v)
            n += 1
        assert g[grid.index(h)] < 0 and g[-1] == 0
        # Moving the jump to the previous point would drop the threshold atom.
        lhs = sum(p*z for p, z in zip(mass, g))
        assert lhs == sum((g[i]-g[i+1])*sum(mass[:i+1])
                          for i in range(len(g)-1))
    return n


def main():
    print("Sharp rational tests:", sharp())
    cases = mixes = 0
    for h, y in product((F(1, 16), F(1, 9), F(1, 2)),
                        (F(1, 113), F(1, 4), F(3, 2))):
        coefs = [F(0)]*4
        den = first = second = 0
        for i, spec in enumerate(combinations_with_replacement(
                (F(0), F(1, 257), F(1, 11), F(2, 3), F(1)), 3)):
            z, s, t = check(spec, y, h)
            weight = F(i+1, i+7)
            den += weight*z
            first += weight*z*s
            second += weight*z*t
            # Re-expand the unsplit scalar polynomial in an unequal mixture.
            for subset in product((0, 1), repeat=3):
                c = weight
                for v, m in zip(spec, subset):
                    c *= ((1-v)**2/(256*(255*v+1))) if m else v
                coefs[sum(subset)] += c
            cases += 1
        for dep, target in enumerate((den, first, second)):
            assert sum(v*k**dep*y**k for k, v in enumerate(coefs)) == target
        assert second*den > first**2
        mixes += 1
    print("Exact conditional laws:", cases, "unequal mixtures:", mixes)


if __name__ == '__main__':
    main()

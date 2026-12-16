"""Exact exclusion, zero-sector spectra and finite positive gauge mixtures."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def elem(values, m):
    return sum(prod(Y) for Y in combinations(values, m))


def test_counts():
    for n in range(6):
        for m in range(n+1):
            for p in range(m+1):
                multiplicities = Counter()
                for I in combinations(range(n), m-p):
                    for slots in product(range(-2, n), repeat=p):
                        union = set(I) | {i for i in slots if i >= 0}
                        multiplicities[tuple(sorted(union))] += 1
                for j in range(m-p, m+1):
                    initial = comb(j, m-p)
                    new = j-m+p
                    # Every new symbol must occur at least once.
                    count = initial*sum((-1)**t*comb(new, t)*(j+2-t)**p
                                        for t in range(new+1))
                    test("slot bound", 0 < count <= 2**j*(j+2)**p)
                    for S in combinations(range(n), j):
                        test("multiplicity", multiplicities[S] == count)
                test("all slots", sum(multiplicities.values()) ==
                     comb(n, m-p)*(n+2)**p)


def spectrum():
    # A rational test filter with unit value at zero.
    x, delta = F(1, 5), F(1, 67)
    values = (0, F(1, 400), F(1, 20), F(1, 4), F(3, 4), 1)
    mix = Counter()
    integrated = Counter()
    for index, v in enumerate(combinations_with_replacement(values, 5)):
        mass = F(index+1, index+7)
        Z = tuple(i for i, u in enumerate(v) if u == 0)
        g = len(Z)
        red = prod(u for u in v if u)
        chi = tuple(min(1, F(1, 400)**2/u**2) if u else 1 for u in v)
        a = {i: x*x*(1-u)*chi[i]/u for i, u in enumerate(v) if u}
        H = delta + g + sum(min(1, a[i]) for i in a if v[i] <= F(1, 4))
        for j in range(6):
            total = 0
            for S in combinations(range(5), j):
                term = prod(x*x*(1-u)*chi[i] if i in S else u
                            for i, u in enumerate(v))
                if not set(Z).issubset(S):
                    test("unselected zero", term == 0)
                else:
                    test("selected pole", term == x**(2*g)*red*
                         prod(a[i] for i in S if v[i]))
                total += term
            mix[j] += mass*total
            test("integrand", total == (0 if j < g else
                 x**(2*g)*red*elem(a.values(), j-g)))
        for m in range(6-g):
            if m+g == 0:
                continue
            for p in range(m+1):
                lhs = H**p*elem(a.values(), m-p)
                bound = (delta**m if not g and p == m else 0)
                for j in range(m-p, m+1):
                    if j+g:
                        bound += 2**j*(j+1+max(1, g))**p*elem(a.values(), j)
                test("distinct products", lhs <= bound)
                for hp in range(2*g+1):
                    hm = 2*g-hp
                    kp, km = hp+m, hm+m
                    integrated[kp, km] += mass*red*x**(2*g)*lhs
    test("vacuum", mix[0] > 0)
    for (kp, km), data in integrated.items():
        d = (kp+km)//2
        test("even", kp+km == 2*d)
        upper = sum(mix[j] for j in range(max(1, abs(kp-km)//2), d+1))
        if kp == km:
            upper += mix[0]*delta**d
        # Positive mixture with all compatible p,h. Costs can depend on d.
        test("integrated", data/mix[0] <=
             (d+1)**2*2**d*(2*d+2)**d*upper/mix[0])


if __name__ == "__main__":
    test_counts()
    spectrum()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")

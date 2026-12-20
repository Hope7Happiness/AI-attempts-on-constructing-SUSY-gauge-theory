"""Exact finite diagnostics for the weighted exclusion comparison."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

counts = Counter()


def check(key, value):
    if not value:
        raise AssertionError(key)
    counts[key] += 1


def bad(values, p, r):
    n = len(values)
    return {i for i, x in enumerate(values) if x > p or
            (x == p and any(values[(i+j) % n] or values[(i-j) % n]
                            for j in range(1, r+1)))}


def neighborhoods():
    for p in (1, 2):
        for r in (1, 2):
            # Use a finite ring where the r-neighborhood wraps.
            for v in product(range(p+2), repeat=5):
                event = bad(v, p, r)
                active = [i for i, x in enumerate(v) if x]
                isolated = all(min(abs(i-j), 5-abs(i-j)) > r for i in active
                               for j in active if i != j and v[i] == p)
                check("retention", (not event) == (max(v) <= p and isolated))
                if p == 2 and not event:
                    check("odd labels", all(x == 1 for x in v if x % 2))
                w = (v[0]+p, *v[1:4], v[4]+2*p)
                difference = event ^ bad(w, p, r)
                check("event support", difference <= {j % 5 for j in range(-r-1, r+1)})
                if p == 2:
                    check("unchanged parity", all((a-b) % 2 == 0 for a, b in zip(v, w)))


def potential(x, threshold, beta):
    # Exponential of p times the spin potential.
    return prod((1+F(i, 216*beta) for i in range(threshold, x+1)), start=F(1))


def outputs(k, y, p):
    return [(k-p, w) for w in range(abs(y-p), y+p+1, 2)]


def high():
    for p, threshold in ((1, 12), (2, 15)):
        preimages = Counter()
        for beta in (3, 11, 163):
            phi = [potential(i, threshold, beta) for i in range(56)]
            for k in range(threshold, 51):
                q = 1+F(k, 216*beta)
                check("log lower surrogate", beta*(1-1/q) >= F(threshold, 432))
                for y in range(k+1):
                    for x, z in outputs(k, y, p):
                        if beta == 3:
                            preimages[x, z] += 1
                        check("total label", x+z <= k+y)
                        check("dimension ratio", (k+1)*(y+1) <= (p+1)**2*(x+1)*(z+1))
                        check("potential drop", phi[k]*phi[y] <= q**(2*p)*phi[x]*phi[z])
        check("preimage bound", max(preimages.values()) == p+1)


def capped():
    for p, upper in ((1, 11), (2, 14)):
        # Sample local maps with one fixed exterior, arbitrary output cap.
        choices = Counter()
        for v in product(range(upper+1), repeat=3):
            if not bad(v, p, 1):
                continue
            w = (v[0] % p, v[1] % p+3*upper*p, v[2] % p)
            choices[w] += 1
            check("cap dimension", prod(k+1 for k in v)
                  <= (upper+1)**3*prod(k+1 for k in w))
        check("cap preimages", max(choices.values()) <= (upper+1)**3)


def estimates():
    for n in range(2, 32):
        x = F(1, n)
        a = x*x
        for j in range(1, 13):
            b = a/(1-a)
            check("rearranged weight", b <= x)
            check("probability", b*x**j <= x**(j+1))
            check("two blocks", 2*b*x**j/(1+b*x**j) <= 2*a)
        for p, threshold in ((1, 12), (2, 15)):
            r = 1+n % 7
            L = r+n
            gamma = F(1, n)
            volume = lambda u: (2*u+1)**3
            base = F(3*threshold, 4*432)
            c = min(gamma/(4+volume(L+r)), base/(4+volume(r+1)))
            check("capped margin", gamma-c*volume(L+r) >= 4*c)
            check("large margin", base-c*volume(r+1) >= 4*c)


if __name__ == "__main__":
    neighborhoods()
    high()
    capped()
    estimates()
    print(dict(counts))
    print("PASS", sum(counts.values()))

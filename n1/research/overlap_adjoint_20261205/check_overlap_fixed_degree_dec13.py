"""Exact massless components, joint marks, contacts and split multiplicities."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import comb, factorial, prod

counts = Counter()


def check(label, b):
    if not b:
        raise ArithmeticError(label)
    counts[label] += 1


def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for j, u in enumerate(a):
        for i, v in enumerate(b):
            out[i+j] += u*v
    return out


def at(a, i):
    return a[i] if 0 <= i < len(a) else 0


def elementary(x):
    r = [1]
    for t in x:
        r = mul(r, [1, t])
    return r


# All physical v are integer numerators out of d. Mass coefficients
# have denominator d^m and squared undivided norms d^(2m).
d, cut = 12, 3
for m in range(1, 7):
    for v in combinations_with_replacement((0, 1, 3, 4, 8, 12), m):
        low = [t for t in v if t <= cut]
        high = [t for t in v if t > cut]
        p, r = [1], [1]
        for t in low:
            p = mul(p, [t, d-t])
            r = mul(r, [t*t, 2*t*d, d*d])
        e = [0]*(len(low)+1)
        for j in range(len(e)):
            # Erased low factors are 1. This formula permits forced zeros.
            e[j] = sum(d**j*prod(t for i, t in enumerate(low) if i not in a)
                       for a in combinations(range(len(low)), j))
            check("low factors", p[j] <= e[j] and
                  e[j]*(d-cut)**j <= d**j*p[j])
        check("two copies", mul(e, e) == r)
        check("first nonzero", next(i for i, x in enumerate(r) if x)
              == 2*v.count(0))
        aux = [comb(6*m, i) for i in range(6*m+1)]
        full = aux
        rest = aux
        for t in v:
            full = mul(full, [t*t, 2*t*d, d*d])
        for t in high:
            rest = mul(rest, [t*t, 2*t*d, d*d])
        check("unrestricted", full == mul(r, rest))
        for j in range(1, m+1):
            check("even", at(p, j)**2 <= at(r, 2*j) and
                  at(r, 2*j)*(d-cut)**(2*j)
                  <= (2*j+1)*d**(2*j)*at(p, j)**2)
            check("odd", at(r, 2*j-1)*(d-cut)**(2*j-1)
                  <= 2*j*d**(2*j-1)*at(p, j-1)*at(p, j))
            for k in range(j, m+1):
                z = comb(6*m, 2*(k-j))*prod(high)**2
                check("auxiliary", at(p, j)**2*z <= at(r, 2*j)*z <= full[2*k])
                check("binomial", comb(6*m, 2*(k-j))*factorial(2*(k-j))
                      >= (4*m)**(2*(k-j)))
        g = [1]
        for t in high:
            g = mul(g, [t, d-t])
        for k in range(m+1):
            terms = Counter()
            for a in combinations(range(m), k):
                j = sum(v[i] <= cut for i in a)
                terms[j] += prod(d-t if i in a else t for i, t in enumerate(v))
            for j in range(k+1):
                check("mark split", terms[j] == at(p, j)*at(g, k-j))

for m in range(1, 12):
    x = [(i*i+3*i+m) % 9 for i in range(m)]
    e = elementary(x)
    for j in range(m+1):
        total = sum(x)
        smallest = max(0, total-max(x)*max(0, j-1))
        check("high odds", smallest**j <= factorial(j)*e[j] <= total**j)
    for a in range(2*m+1):
        counts_by_split = Counter()
        for t in range(max(0, a-m), a//2+1):
            for j in range(t, a-t+1):
                ways = comb(a-2*t, j-t)
                check("middle", ways <= comb(a-2*t, a//2-t))
                counts_by_split[j] += ways*comb(m, t)*comb(m-t, a-2*t)
        for j in range(a+1):
            check("union", counts_by_split[j] == comb(m, j)*comb(m, a-j))
        check("convolution", at(mul(e, e), a)
              <= (a+1)*e[a//2]*e[(a+1)//2])
print("Overlap fixed degree:", sum(counts.values()), "exact checks passed")

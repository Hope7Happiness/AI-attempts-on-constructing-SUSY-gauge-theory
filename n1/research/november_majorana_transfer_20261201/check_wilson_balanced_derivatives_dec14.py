"""Exact rational transfer and normalization checks. No gauge sampling."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb

hits = Counter()


def check(label, predicate):
    if not predicate:
        raise AssertionError(label)
    hits[label] += 1


def central(sequence, order, t):
    return sum((-1)**k*comb(order, k)*sequence(t+order-2*k)
               for k in range(order+1))/F(2**order)


for n, u, v in product(range(36, 75, 3), range(1, 6), range(1, 6)):
    # Each sector has the same unscaled eigenvalues. Its overall scale
    # produces a rational Nth root of the ratio of the probabilities.
    states = [(s, i, F(i*r, 19)) for s, r in enumerate((u, v)) for i in (2, 3)]
    total = sum(lam**n for _, _, lam in states)
    sector = [sum(lam**n for s, i, lam in states if s == k)/total for k in (0, 1)]
    t = n//3
    for s in (0, 1):
        q = (F(u, v), F(v, u))[s]
        check("root", q**n == sector[s]/sector[1-s])
        shift = (q-1/q)/2
        data = []
        for (a, i, x), (b, j, y) in product(states, repeat=2):
            if a != s or a == b:
                continue
            amp = F((i+2*j+u-v+2*a) % 7-3, i*j)
            fwd = x**n*amp**2/(sector[a]*total)
            rev = y**n*amp**2/(sector[b]*total)
            lam = y/x
            check("reflected weights", rev == (lam*q)**n*fwd)
            check("smaller side", ((fwd if lam*q <= 1 else rev)
                                   * (lam*q)**(t if lam*q <= 1 else t-n))
                  == fwd*(lam*q)**t)
            check("split", (lam*q <= 1 and rev <= fwd)
                  or (lam*q > 1 and fwd <= rev))
            check("periodic endpoints", fwd*sector[a]*lam**n == rev*sector[b])
            data.append((fwd, rev, lam))

        def form(k):
            return sector[s]*sum(f*lam**k for f, r, lam in data)

        check("forward", form(t)*q**t/sector[s] ==
              sum(f*(lam*q)**t for f, r, lam in data))
        check("adjoint", form(t) ==
              sector[1-s]*sum(r*lam**(t-n) for f, r, lam in data))
        diffs = [central(form, j, t) for j in range(5)]
        for j in range(5):
            lhs = sum(comb(j, k)*shift**(j-k)*diffs[k] for k in range(j+1))
            rhs = sector[s]*sum(f*lam**t*(shift+(lam-1/lam)/2)**j
                                for f, r, lam in data)
            check("compensated", lhs == rhs)
            check("unshifted", diffs[j] == sector[s]*sum(
                f*lam**t*((lam-1/lam)/2)**j for f, r, lam in data))
        check("orientation", form(t) <=
              sector[s]*q**(-t)*sum(f+r for f, r, lam in data))
    for i in (1, 2):
        p, large = sorted(sector)
        small = min(F(u, v), F(v, u))
        check("two powers", (large*small**t)**3 == large**2*p)
        check("penalty", (large*small**t)**(6*i) <= p**(2*i))

for n, r in product(range(2, 23), range(13)):
    values = [(r+i*i+3*i) % 17-8 for i in range(n)]
    check("spatial", n*sum(values) == sum(values[(i-j) % n]
          for i in range(n) for j in range(n)))
for n in range(36, 201, 3):
    for k, e, x in product(range(1, 5), range(1, 7), range(1, 4)):
        q = F(k, n)
        y = F(e, n*n)
        bound = F(1, n**8)
        for d in (1, 2):
            check("floor power", ((q**2*y**2*x**d >= bound) ==
                  (q**6*y**6*x**(3*d) >= F(1, n**24))))
print(dict(hits))
print(sum(hits.values()), "exact checks passed")

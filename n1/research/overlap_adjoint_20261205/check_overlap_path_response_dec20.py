"""Finite mass and saturation identities for overlap_path_response_dec20."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod

counts = Counter()


def check(key, ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1


def coeff(v, marks):
    return prod((1-t if j in marks else t) for j, t in enumerate(v))


def response():
    for v in product((F(0), F(1, 16), F(1, 4), F(1)), repeat=4):
        for x in (F(0), F(1, 9), F(1)):
            a = [t+(1-t)*x for t in v]
            high = [j for j, t in enumerate(v) if t > F(1, 16)]
            p = prod(a)
            check("product", p == prod(a[i] for i in high)*prod(a[i] for i in range(4) if i not in high))
            check("series", p == sum(x**l*coeff(v, marks) for l in range(5)
                                      for marks in combinations(range(4), l)))
            if x:
                odds = [(1-t)/b for t, b in zip(v, a)]
                deriv = sum(l*x**(l-1)*coeff(v, marks) for l in range(1, 5)
                            for marks in combinations(range(4), l))
                check("derivative", p*sum(odds) == deriv)
                check("tail", 0 <= sum(odds)-sum(odds[j] for j in high) <= (4-len(high))/x)
                check("square", all(b*b <= 1/(x*x) for b in odds))
                z = x/2
                earlier = [(1-t)/(t+(1-t)*z) for t in v]
                check("increment", all(a-b == (x-z)*a*b for a, b in zip(earlier, odds)))


def erase():
    for v in product((F(0), F(1, 25), F(1, 2), F(1)), repeat=4):
        for l in range(1, 5):
            for s in combinations(range(4), l-1):
                for threshold in (F(1, 100), F(1, 16)):
                    labels = [i for i, t in enumerate(v) if i not in s and t > threshold]
                    weight = sum(coeff(v, s+(i,)) for i in labels)
                    check("restore", weight == coeff(v, s)*sum((1-v[i])/v[i] for i in labels))
                    check("forced", not any(i not in s and not t for i, t in enumerate(v)) or not weight)
    for n in range(1, 10):
        for k in range(1, n+1):
            for s in combinations(range(n), n-k):
                paths = [tuple(range(n))]
                # Count paths by their possible first deletion and a fixed residual subset.
                first = [i for i in paths[0] if i not in s]
                check("uniform", F(len(first), n*comb(n-1, k-1)) == F(1, comb(n, k)))


def scales():
    check("power", F(53, 4)*4 == 53 and -F(5, 8)*4+F(12, 5) == -F(1, 10))
    check("earlier", -2+F(12, 5) > 0)
    check("integral", 4*F(3, 2) == 6)
    for j in range(8):
        d = F(1, 2**j)
        check("bands", sum((d/2**i)**2 for i in range(16)) <= F(4, 3)*d*d)


if __name__ == "__main__":
    response()
    erase()
    scales()
    print(dict(sorted(counts.items())), "total", sum(counts.values()))

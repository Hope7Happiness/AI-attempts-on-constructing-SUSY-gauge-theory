"""Exact tests for charged gaps, ties, cyclic covers and the exponential count."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import factorial
from random import Random

counts = Counter()


def check(name, cond):
    if not cond:
        raise AssertionError(name)
    counts[name] += 1


def mm(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in zip(*b))
                 for row in a)


def tr(factors):
    result = factors[0]
    for factor in factors[1:]:
        result = mm(result, factor)
    return sum(result[i][i] for i in range(3))


def projection():
    # P0 has rank 1. Rotations commute with T and P0 but need not commute
    # with each other. Unmarked insertions are block diagonal.
    rotations = (((1, 0, 0), (0, 0, 1), (0, -1, 0)),
                 ((1, 0, 0), (0, 1, 0), (0, 0, -1)))
    proj = (((1, 0, 0), (0, 0, 0), (0, 0, 0)),
            ((0, 0, 0), (0, 1, 0), (0, 0, 1)))
    rng = Random(270112)
    for n in range(3, 9):
        for trial in range(24):
            m = rng.randrange(1, min(6, n)+1)
            times = sorted(rng.sample(range(n), m))
            single = set(rng.sample(times, rng.randrange(m+1)))
            values = []
            for t in range(n):
                a = tuple(tuple(rng.randint(-2, 2) *
                                int((t in times or (i == 0) == (j == 0)) and
                                    (t not in single or (i, j) != (0, 0)))
                                for j in range(3)) for i in range(3))
                values.append(mm(a, mm(((3, 0, 0), (0, 2, 0), (0, 0, 2)),
                                       rotations[t % 2])))
            labels = [max((j for j, s in enumerate(times) if s <= t), default=m-1)
                      for t in range(n)]
            total = 0
            for bits in product(range(2), repeat=m):
                term = tr([mm(a, proj[bits[labels[t]]]) for t, a in enumerate(values)])
                if any(t in single and not (bits[j-1] or bits[j])
                       for j, t in enumerate(times)):
                    check("singleton", term == 0)
                total += term
            check("exact trace", total == tr(values))
            check("gap lengths", [labels.count(j) for j in range(m)] ==
                  [((times[(j+1) % m]-times[j]) % n or n) for j in range(m)])
    row = ((0, 1, 0), (1, 0, 0), (0, 0, 1))
    zero = ((0, 0, 0),)*3
    check("lone row", mm(proj[0], mm(row, proj[0])) == zero)
    check("pair retained", mm(proj[0], mm(mm(row, row), proj[0])) == proj[0])


def covers():
    for n in range(2, 7):
        for p in (2, 4, 6, 8):
            for ts in combinations_with_replacement(range(n), p):
                ds = [b-a for a, b in zip(ts, ts[1:]+(ts[0]+n,))]
                gaps = [j for j, d in enumerate(ds) if d]
                check("period", sum(ds) == n and len(gaps) == len(set(ts)))
                for bits in product((0, 1), repeat=len(gaps)):
                    selected = [1]*p
                    for j, bit in zip(gaps, bits):
                        selected[j] = bit
                    if any(not (selected[j-1] or selected[j]) for j in range(p)):
                        continue
                    start = (selected.index(0)+1) % p if 0 in selected else 0
                    blocks, component = [], []
                    for j in range(p):
                        i = (start+j) % p
                        component.append(i)
                        if not selected[i] or j+1 == p:
                            check("no singleton", len(component) >= 2)
                            if len(component) % 2:
                                blocks.append(component[:3])
                                component = component[3:]
                            blocks.extend(component[u:u+2] for u in range(0, len(component), 2))
                            component = []
                    edges = [(i, j) for b in blocks for i, j in zip(b, b[1:])]
                    check("leaves", p//2 <= len(edges) == p-len(blocks))
                    check("no tie factorization", all(selected[i] and (i+1) % p == j
                                                       for i, j in edges))
                    cost = sum(min(abs(ts[i]-ts[j]), n-abs(ts[i]-ts[j])) for i, j in edges)
                    check("distance", cost <= sum(d*s for d, s in zip(ds, selected)))


def partitions(seq):
    if not seq:
        yield 0, 0
        return
    for arity in (2, 3):
        for others in combinations(seq[1:], arity-1):
            rest = tuple(x for x in seq[1:] if x not in others)
            for a, b in partitions(rest):
                yield a+(arity == 2), b+(arity == 3)


def generating():
    for p in range(11):
        mult = Counter(partitions(tuple(range(p))))
        for a, b in mult:
            check("unordered", mult[a, b]*factorial(a)*factorial(b)*2**a*6**b
                  == factorial(p))
    for beta in range(1, 8):
        q = F(beta, beta+1)
        for n in range(1, 21):
            kernel = sum(q**min(j, n-j) for j in range(n))
            check("leaf sum", kernel <= 1+2*beta)
            check("tree sum", sum(q**(min(j, n-j)+min(k, n-k))
                                   for j, k in product(range(n), repeat=2)) == kernel**2)
    for m in range(1, 10):
        rs = [F(j+2, 9) for j in range(m)]
        for p in range(m+1):
            elementary = sum(product_scalar(a) for a in combinations(rs, p))
            check("distinct tags", elementary*factorial(p) <= sum(rs)**p)


def product_scalar(a):
    x = 1
    for r in a:
        x *= r
    return x


if __name__ == "__main__":
    projection()
    covers()
    generating()
    print(dict(counts))
    print("PASS", sum(counts.values()), "exact assertions")

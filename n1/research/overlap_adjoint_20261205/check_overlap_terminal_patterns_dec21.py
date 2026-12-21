"""Finite pattern and support tests for overlap_terminal_patterns_dec21."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

lib = run_path(str(Path(__file__).with_name("check_overlap_row_conditioning_dec21.py")))
det, unit, sub, scale, proj = (lib[k] for k in ("det", "unit", "sub", "scale", "proj"))
counts = Counter()


def check(key, ok):
    if not ok:
        raise ArithmeticError(key)
    counts[key] += 1


def restrict(a, positions):
    return tuple(tuple(a[i][j] for j in positions) for i in positions)


def positive(a):
    return all(det(restrict(a, range(i+1))) > 0 for i in range(len(a)))


def patterns():
    # One real column per quaternionic line, lifted identically on its two components.
    seen = set()
    for k, variant in product((1, 3, 5), range(3)):
        v = tuple(tuple(int(i == j) if i < k else
                        (0 if (variant == 0 and j == 0) else
                         (3*i*j+j*j-5*i*i+2*variant) % 11-5)
                        for j in range(k)) for i in range(6))
        raw = proj(v)
        for m in (F(1), F(1, 4), F(2, 9)):
            w = tuple(tuple((m if i >= 3 else F(1))*x for x in row)
                      for i, row in enumerate(v))
            kernel = proj(w)
            sets = []
            probs = Counter()
            for s in combinations(range(6), k):
                wrong = set(range(3)) ^ set(s)
                h = len(wrong)//2
                wt = det(restrict(kernel, s))
                probs[h] += wt
                sets.append((wrong, h, wt))
            check("full measure", sum(probs.values()) == 1)
            seen.add(min(i for i in probs if probs[i]))
            for n in (1, 2, 3):
                for inds in combinations(range(6), n):
                    old = restrict(raw, inds)
                    low = F(1, 65536)
                    lower_ok = (positive(sub(old, scale(low, unit(n)))) and
                                positive(sub(scale(1-low, unit(n)), old)))
                    q = restrict(kernel, inds)
                    dist = Counter()
                    matched = Counter()
                    for wrong, j, wt in sets:
                        pattern = tuple(int(i in wrong) for i in inds)
                        dist[pattern] += wt
                        if not any(pattern):
                            matched[j] += wt
                    for pattern in product((0, 1), repeat=n):
                        take = tuple((i < 3) != bool(u) for i, u in zip(inds, pattern))
                        y = tuple(tuple(q[i][j] if take[i] else int(i == j)-q[i][j]
                                        for j in range(n)) for i in range(n))
                        d = det(y)
                        check("compressed probability", d == dist[pattern])
                        keep = tuple(i for i, x in enumerate(take) if x)
                        omit = tuple(i for i, x in enumerate(take) if not x)
                        check("accretive determinant", d >=
                              det(restrict(q, keep))*det(restrict(sub(unit(n), q), omit)))
                        if lower_ok:
                            check("mixed mass cost", d >= low**n*m**(2*sum(pattern)))
                    for j in probs:
                        for l in probs:
                            if j <= l:
                                check("likelihood order", matched[j]*probs[l] >= matched[l]*probs[j])
                        tail = sum(x for i, x in matched.items() if i >= j)
                        check("conditional tail", matched[j] >= probs[j]*tail)
    check("forced sectors", 0 in seen and max(seen) >= 1)


def law(ps):
    mass = [F(1)]
    for p in ps:
        a = [F(0)]+mass+[F(0)]
        mass = [p*x+(1-p)*y for x, y in zip(a, a[1:])]
    return mass


def ordering():
    vals = (F(0), F(1, 3), F(2, 5), F(1))
    pairs = list((a, b) for a in vals for b in vals if a <= b)
    for xs in product(pairs, repeat=3):
        lo, hi = map(law, zip(*xs))
        for j, k in combinations(range(4), 2):
            check("Bernoulli with endpoints", lo[j]*hi[k] >= lo[k]*hi[j])
    for u, v in product(range(1, 29), range(65)):
        m, x = F(u, 28), F(v, 64)
        q = m*m*(1-x)/(x+m*m*(1-x))
        check("deficit", 1-q <= 2*x/(x+m*m))
        if x <= F(1, 2):
            check("presence", q/2 >= m*m/(4*(m*m+x)))
    check("example", F(3, 5) < F(5, 8) and F(6, 5) < F(5, 2))


if __name__ == "__main__":
    patterns()
    ordering()
    print(dict(sorted(counts.items())))
    print("PASS", sum(counts.values()), "exact assertions")

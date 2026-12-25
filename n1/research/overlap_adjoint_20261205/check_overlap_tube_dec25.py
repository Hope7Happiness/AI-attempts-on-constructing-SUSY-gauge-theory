"""Exact controls for cuts, words, spread and series, Issue 305.

Use integer counts for cuts and the centered box laws. Rational rows
test the Pfaffian bound and the convolution of all contact degrees.
The four-row Wilson test uses the two actual seam channels of plane.
No simulation of an interacting thermodynamic or cutoff limit.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import accumulate, combinations, permutations, product
from math import factorial, prod
from pathlib import Path
import json
import runpy


def check(cond, data):
    if not cond:
        raise ValueError(data)


def usable(w, b):
    n = len(w)
    h = n // 2
    return {p for p in range(n)
            if not any(w[(p+t+k) % n] for t in (-h, 0) for k in range(-b, b))}


def copies(w, p):
    n = len(w)
    h = n // 2
    a = tuple(w[i] if (i-p) % n < h else w[(2*p-1-i) % n] for i in range(n))
    z = tuple(w[i] if (i-p) % n >= h else w[(2*p-1-i) % n] for i in range(n))
    return a, z


def deficit(w, p):
    n = len(w)
    return 2*sum(w[(p+k) % n] for k in range(n//2))-sum(w)


def weight(w):
    return prod(factorial(a) for a in w)


def circles():
    out = Counter()

    def run(w, b):
        n = len(w)
        h = n//2
        e = usable(w, b)
        occurs = sum(bool(a) for a in w)
        check(n-len(e) <= 4*b*occurs, ("union", w, b))
        blocked = bool(occurs) and 32*b*occurs < n
        balanced = all(not deficit(w, p) for p in e)
        out["words"] += 1
        out["sparse"] += blocked
        out["sparse_balanced"] += blocked and balanced
        f = [0]
        for a in w:
            f.append(f[-1]+n*a-sum(w))
        check(f.pop() == 0, ("period", w))
        if balanced:
            check(all(f[p] == f[(p+h) % n] for p in e), ("half", w))
        moved = False
        for p in sorted(e):
            a, z = copies(w, p)
            check(sum(a)+sum(z) == 2*sum(w), ("m", w))
            check(weight(a)*weight(z) == weight(w)**2, ("slice", w))
            out["doublings"] += 1
            if not balanced:
                continue
            ea = usable(a, b)
            counts = list(accumulate(a+a, initial=0))
            for q in range(h+1):
                r, s = (p+q) % n, (p-q) % n
                if r not in e or s not in e:
                    continue
                check(r in ea, ("child", p, q, b, w))
                change = 2*(counts[r+h]-counts[r])-counts[n]
                check(n*change == 2*(2*f[p]-f[r]-f[s]),
                      ("change", w, p, q))
                moved |= bool(change)
                out["triples"] += 1
        check(not blocked or not balanced or moved, ("plateau", w))
        if blocked and balanced:
            peak = max(e, key=lambda p: f[p])
            valid = {r for r in e if (2*peak-r) % n in e}
            check(4*len(valid) > 3*n, ("density", w))
            check(any((r+1) % n in valid for r in valid), ("adjacency", w))
            check(any(f[r] != f[peak] for r in valid), ("decrement", w))

    for n in (2, 4, 6, 8, 10):
        for w in product(range(3), repeat=n):
            for b in (1, 2):
                run(w, b)
    for b in (1, 2, 3):
        for n in (66*b, 130*b):
            for k in (0, 1, n//2-1):
                for a, z in ((1, 1), (1, 3), (0, 6)):
                    for antipode in (False, True):
                        w = [0]*n
                        w[k], w[(k+3*b+1) % n] = a, z
                        if antipode:
                            w[n//2:] = w[:n//2]
                        run(tuple(w), b)
    check(all(out.values()), out)
    return out


def moments():
    out = Counter()
    laws = ((1, 1, 1), (2, 1, 0), (0, 1, 3), (1, 0, 0))
    for k in range(7):
        for q in range(1 if not k else 12):
            ps = [laws[(i*i+q*i+q) % len(laws)] for i in range(k)]
            if q == 1:
                ps = [laws[0]]*k
            total = 0
            for t in product(range(3), repeat=k):
                total += prod(w[s] for w, s in zip(ps, t))*weight(Counter(t).values())
            bound = prod(sum(w)+i*max(w) for i, w in enumerate(ps))
            by_cycle = 0
            for perm in permutations(range(k)):
                seen = set()
                value = 1
                for i in range(k):
                    if i in seen:
                        continue
                    c = []
                    j = i
                    while j not in seen:
                        seen.add(j)
                        c.append(j)
                        j = perm[j]
                    value *= sum(prod(ps[a][s] for a in c) for s in range(3))
                by_cycle += value
                out["cycles"] += 1
            check(total == by_cycle and total <= bound, ("moment", ps))
            if q == 1:
                check(total == bound, ("uniform", ps))
            out["laws"] += 1
            out["strict"] += total < bound
    for base in (3, 5, 7):
        for r in range(4):
            digits = range(-(base//2), 1+base//2)
            m = base**r
            for offset in (-17*m, -1, 0, 1, 17*m):
                for n in (m, 2*m, 32*m):
                    first = Counter((offset+sum(x*base**k for k, x in enumerate(t))) % n
                                    for t in product(digits, repeat=r))
                    check(len(first) == m and max(first.values()) == 1,
                          ("alias", base, r, n))
                    out["digit_shifts"] += 1
        for r in (1, 2, 3):
            m = base**r
            law = Counter({0: 1})
            for _ in range(r):
                law = Counter({base*k: v for k, v in law.items()})
                for _ in range(4):
                    cur = Counter()
                    for a, v in law.items():
                        for b in digits:
                            cur[a+b] += v
                    law = cur
            for n in (m, 2*m, 32*m):
                folded = Counter()
                for a, v in law.items():
                    folded[a % n] += v
                check(sum(folded.values()) == m**4 and max(folded.values()) <= m**3,
                      ("boxes", base, m, n))
                out["box_laws"] += 1
    check(all(out.values()), out)
    return out


def signs():
    plane = runpy.run_path(str(Path(__file__).with_name("check_overlap_gram_plane_dec25.py")))
    left = plane["read_rows"](False, True)
    right = plane["read_rows"](False, False)
    out = Counter()
    # Site marks are entire pairs, with coefficient + on plus and - on minus.
    masks = [sum(3 << (2*k) for k in range(4) if m >> k & 1) for m in range(16)]

    def oriented(i):
        return (-1)**sum(1 for j in (2, 6) if i >> j & 1)

    for mass in (-1, 0, 1):
        half = plane["amplitudes"](mass)
        ket = plane["joint"](mass)
        bad = plane["joint"](mass, (1, -1))
        rows = {i: [oriented(i)*(-1)**(i.bit_count()//2)
                    *sum(c*v.get(s, 0) for s, c in right[i].items()) for v in half]
                for i in masks}
        for i, j in product(masks, repeat=2):
            a = oriented(i)*oriented(j)
            val = a*plane["value"](ket, left, right, i, j)
            g = sum(x*y for x, y in zip(rows[i], rows[j]))
            check(val == g, ("order", mass, i, j))
            check(val*val <= prod(sum(x*x for x in rows[t]) for t in (i, j)),
                  ("Schwarz", mass, i, j))
            out["entries"] += 1
            out["wrong_exit"] += val != a*plane["value"](bad, left, right, i, j)
            out["wrong_sign"] += bool(val and a == -1)
            out["singular"] += bool(mass == -1 and val)
    check(all(out.values()), out)
    return out


def contacts():
    out = Counter()
    for dim in (2, 4, 6, 8):
        for seed in range(9):
            rows = [tuple((i*k+k*k+seed*i+seed+3) % 7-3 for k in range(dim))
                    for i in range(8)]
            rows[6] = rows[2]
            matrix = [[sum((-1)**k*x*b[k ^ 1] for k, x in enumerate(a))
                       for b in rows] for a in rows]

            @lru_cache(None)
            def pf(indices):
                if not indices:
                    return 1
                return sum((-1)**(k+1)*matrix[indices[0]][indices[k]]
                           *pf(indices[1:k]+indices[k+1:]) for k in range(1, len(indices)))

            @lru_cache(None)
            def det(a, b):
                if not a:
                    return 1
                return sum((-1)**k*matrix[a[0]][j]*det(a[1:], b[:k]+b[k+1:])
                           for k, j in enumerate(b))

            for p in range(0, 9, 2):
                for indices in combinations(range(8), p):
                    coeff = pf(indices)
                    bound = prod(sum(x*x for x in rows[i]) for i in indices)
                    check(coeff**2 == det(indices, indices) <= bound,
                          ("contact", dim, seed, indices))
                    if p > dim or (2 in indices and 6 in indices):
                        check(not coeff, ("dependence", indices))
                        out["dependent"] += 1
                    out["nonzero"] += bool(coeff)
                    out["subsets"] += 1
    for dim in (2, 4, 6, 8):
        for seed in range(9):
            rows = [tuple((i*i*k+k*k*i+i+seed*(k+1)+3) % 7-3 for k in range(dim))
                    for i in range(8)]
            scales = [sum(a*a for a in w) for w in rows]
            gamma_squared = max(scales)
            matrix = [[sum((-1)**k*x*b[k ^ 1] for k, x in enumerate(a))
                       for b in rows] for a in rows]
            for length in (2, 4, 6, 8):
                for s in range(1, 2**length-1):
                    flags = [(s >> i) & 1 for i in range(length)]
                    @lru_cache(None)
                    def mixed(labels, direct):
                        if not labels:
                            return 1
                        i = labels[0]
                        return sum((-1)**(k+1)*matrix[i][j]
                                   *mixed(labels[1:k]+labels[k+1:], direct)
                                   for k, j in enumerate(labels) if k and
                                   flags[i]+flags[j] >= (1 if direct else 2))

                    first = mixed(tuple(range(length)), True)
                    second = mixed(tuple(range(length)), False)
                    check(second == 0 and first**2 <= gamma_squared**length,
                          ("mixed", s, length, seed, dim))
                    if sum(flags)*2 < length:
                        check(first == 0, "not enough raw rows")
                    out["mixed"] += 1
                    out["restored_cross"] += first != second
    check(out["restored_cross"] > 0, "contact convention")
    for n in range(1, 12):
        r = [Fraction(1+i*i, n*n*n) for i in range(n)]
        for p in range(n+1):
            v = sum(prod(t) for t in combinations(r, p))
            check(factorial(p)*v <= sum(r)**p, ("radii", n, p))
            for k in range(0, p+1, 2):
                z = 0
                for t in combinations(range(n), p):
                    z += prod(r[i] for i in t)*sum(1 for _ in combinations(t, k))
                check(z*factorial(p-k)*factorial(k) <= sum(r)**p, ("split", n, p, k))
                out["splits"] += 1
    return out


if __name__ == "__main__":
    print(json.dumps({f.__name__: f() for f in (circles, moments, signs, contacts)},
                     sort_keys=True))

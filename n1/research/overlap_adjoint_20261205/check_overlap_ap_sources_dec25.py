"""Exact finite controls for the four-seam analytic source estimates.

The block is one 9^4 cell of an 18^4 torus. Its noncommuting color
transports are proper signed permutations. The exterior checks are
small coefficient identities, independent of that link fixture.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import factorial, prod
import json


def check(ok, label):
    if not ok:
        raise ValueError(label)


def sign(k):
    return 1 - 2 * (k % 2)


def scale(a, u):
    return tuple(a * i for i in u)


ID = (1, 2, 3)
ROT = (ID, (2, -1, 3), (1, 3, -2), (-3, 2, 1), (2, 3, 1))
CUTS = (2, 4, 7, 8)


def mul(a, b):
    return tuple((1 if i > 0 else -1) * b[abs(i) - 1] for i in a)


def inv(a):
    x = [0] * 3
    for i, j in enumerate(a, 1):
        x[abs(j) - 1] = i if j > 0 else -i
    return tuple(x)


def at(x):
    return sign(sum(v >= cut for v, cut in zip(x, CUTS)))


def edge(x, axis):
    return ROT[(sum((j + 2) * v for j, v in enumerate(x)) + axis) % len(ROT)]


def path(x, delta, shifted):
    pos, u = list(x), ID
    for mu, length in enumerate(delta):
        for _ in range(length):
            step = edge(pos, mu)
            pos[mu] += 1
            if shifted and pos[mu] == CUTS[mu]:
                step = scale(-1, step)
            u = mul(u, step)
    return tuple(pos), u


def block_checks(out):
    origin = (0,) * 4
    gram = Counter()
    for corner in product(range(0, 9, 3), repeat=4):
        _, upper = path(origin, corner, True)
        for offset in product(range(3), repeat=4):
            x, lower = path(corner, offset, True)
            combined = mul(upper, lower)
            # Independent evaluation using positive directions on both digit levels.
            word = [(axis, digit) for digits in (corner, offset)
                    for axis, digit in enumerate(digits)]
            v, pos = ID, [0] * 4
            for axis, digit in word:
                for _ in range(digit):
                    v = mul(v, edge(pos, axis))
                    pos[axis] += 1
            check(tuple(pos) == x and combined == scale(at(x), v), "lifted digit product")
            check(mul(combined, inv(lower)) == upper, "common descent")
            check(mul(inv(lower), inv(upper)) == inv(combined), "shared reversal")
            gram[mul(combined, inv(combined))] += Fraction(1, 81**2)
            out["digit_paths"] += 1
            out["negative_spin"] += at(x) < 0
            out["order_control"] += mul(lower, upper) != combined
            out["straight_control"] += path(origin, x, True)[1] != combined
    check(gram == {ID: 1}, "normalized Q9")
    check(min(out["order_control"], out["straight_control"], out["negative_spin"]) > 0,
          "link controls")
    # Produce each noisy column by recurrence in physical source units.
    # The noise variance of chi is 1/3 in the C-inverse units.
    for depth in range(10):
        birth = []
        for k in range(depth + 1):
            vec = {k: Fraction(1, 3)} if k else {}
            if k:
                vec.update({j: p / 3 for j, p in birth[-1].items()})
            birth.append(vec)
        for k, l in product(range(depth + 1), repeat=2):
            # Squared amplitudes of the independent increments after physical dilation.
            expected = Fraction(min(3**k, 3**l) - 1, 2)
            got = 0
            for j in birth[k].keys() & birth[l].keys():
                a = 3**k * birth[k][j]
                b = 3**l * birth[l][j]
                check(a == b and a > 0, "two copies of the same increment")
                got += a
            check(got == expected, "shared noise")
            out["width_pairs"] += 1
            out["independent_noise_control"] += k != l and expected != 0


def wedge(a, b):
    result = Counter()
    for x, v in a.items():
        for y, w in b.items():
            if x & y:
                continue
            swaps = sum((x >> i).bit_count() for i in range(y.bit_length()) if y >> i & 1)
            result[x | y] += sign(swaps) * v * w
    return {k: v for k, v in result.items() if v}


def add(*polys):
    ans = Counter()
    for p in polys:
        ans.update(p)
    return {k: v for k, v in ans.items() if v}


def exponential(p, m):
    ans = power = {0: 1}
    for l in range(1, m + 1):
        power = wedge(power, p)
        ans = add(ans, {x: Fraction(c, factorial(l)) for x, c in power.items()})
    check(not wedge(power, p), "exterior truncation")
    return ans


def pfcoeff(p):
    @lru_cache(None)
    def pf(mask):
        if not mask:
            return 1
        i = mask & -mask
        rest = mask ^ i
        walk, ans, s = rest, 0, 1
        while walk:
            j = walk & -walk
            ans += s * p.get(i | j, 0) * pf(rest ^ j)
            s = -s
            walk ^= j
        return ans
    return pf


def restore_checks(out):
    for m in (2, 4, 6):
        for b in (3, 5, 7):
            for seed in (1, 3):
                # Equations, ordinary rows, outputs in that order.
                eq, raw = {}, {}
                for i in range(b + m):
                    for j in range(max(b, i + 1), b + m):
                        target = eq if i < b // 2 else raw
                        target[(1 << i) | (1 << j)] = ((i*i + seed*j + i*j) % 7) - 3
                q = add(eq, raw)
                both = exponential(q, m)
                check(both == wedge(exponential(eq, m), exponential(raw, m)), "factorization")
                direct = pfcoeff(q)
                for mask in range(1 << (m + b)):
                    check(both.get(mask, 0) == direct(mask), ("ordered minors", seed, m, b, mask))
                    out["restored_minors"] += 1
                # All slots of a saturated line stay present in every surviving term.
                for lower in range(0, 1 << m):
                    if lower.bit_count() % 2:
                        continue
                    t = {lower << b: sign(lower.bit_count() // 2)}
                    truth = wedge(both, t)
                    check(all(mask & (lower << b) == lower << b for mask in truth),
                          "compulsory slots")
                    x = wedge(eq, t)
                    part, power = {}, x
                    for l in range(1, m + 1):
                        part = add(part, {k: Fraction(c, factorial(l)) for k, c in power.items()})
                        power = wedge(eq, power)
                    check(add(t, part) == wedge(exponential(eq, m), t), "distinguished row")
                    out["saturated_inputs"] += 1
                out["drop_contact_control"] += both != exponential(raw, m)
    check(out["drop_contact_control"] == 18, "dropping a mixed contact")


def radius_checks(out):
    # Exact distinct-label estimate and the rational radius r/48.
    for n in range(1, 41):
        weights = [1 + (j*j + 3*n) % 19 for j in range(n)]
        f = [1] + [0] * n
        for w in weights:
            for k in range(n, 0, -1):
                f[k] += w * f[k-1]
        for k in range(1, n+1):
            check(f[k] * factorial(k) <= sum(weights)**k, "distinct-label sum")
            check(f[k] * (8*k)**k * 2**k <= (48 * sum(weights))**k, "uniform radius")
            out["degree_sums"] += 1
    for n in (2, 4, 6, 8, 10, 12):
        for word in product((0, 1), repeat=n):
            if len(set(word)) == 1:
                continue
            indices = [i for i in range(n) if word[i-1] != word[i]]
            runs = [((indices[(j+1) % len(indices)] - i) % n, i)
                    for j, i in enumerate(indices)]
            length, i = max(runs)
            cycle = word[i:] + word[:i]
            x, y = cycle[:n//2], cycle[n//2:]
            a, b = x[::-1] + x, y + y[::-1]
            check(sum(a) + sum(b) == 2*sum(word), "stopped count")
            t = min(length, n//2)
            check(len(set(a[n//2-t:n//2+t])) == 1, "doubling")
            out["nonconstant_arrays"] += 1
    for sides in product((2, 6, 10, 18), repeat=4):
        for b, s in product((3, 9, 27), range(5)):
            check(prod(k*b*3**s for k in sides) == prod(sides)*(b*3**s)**4, "tile price")
            out["tile_counts"] += 1


if __name__ == "__main__":
    counts = Counter()
    block_checks(counts)
    restore_checks(counts)
    radius_checks(counts)
    print(json.dumps(dict(counts), sort_keys=True))

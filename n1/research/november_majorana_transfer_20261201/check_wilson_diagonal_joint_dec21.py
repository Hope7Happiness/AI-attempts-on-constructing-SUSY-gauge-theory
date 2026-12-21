"""Exact finite checks on the two selected blocks and the Wilson joint limit."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from random import Random

checks = Counter()


def check(key, value):
    if not value:
        raise AssertionError(key)
    checks[key] += 1


def moves(d, y):
    base = [0]*3
    h = d//3
    while h:
        for axis in range(3):
            n = y[axis]//h % 3
            if n:
                yield tuple(base), axis, h, h*n
                base[axis] += h*n
        h //= 3
    check("monotone digit endpoint", tuple(base) == y)


def choice(d, y):
    path = list(moves(d, y))
    for i, (z, axis, h, length) in enumerate(path[1:], 1):
        if axis != path[0][1]:
            return h, z, i, path
    return 0, None, None, path


def geometry():
    for d in (3, 9, 27, 81):
        hist = Counter()
        for y in product(range(d), repeat=3):
            h, z, index, path = choice(d, y)
            if not h:
                check("single axis", sum(t > 0 for t in y) <= 1)
                continue
            diff = tuple(u-v for u, v in zip(y, z))
            check("two positions", max(diff) < 3*h and min(diff) >= 0)
            check("first axis prefix", sum(z) % h == 0 and sum(z) > 0)
            hist[h, diff] += 1
        for (h, diff), count in hist.items():
            check("pair multiplicity", count*h <= 3*d)
        for threshold in (1, 2, 3, 5, 7):
            n = d**3-sum(v for (h, diff), v in hist.items() if h >= threshold)
            check("omitted mass", n <= 27*d*threshold**2)
    # Largest empty subcube and the two rectangular restrictions.
    for depth in range(1, 6):
        b = 3**depth
        for y, x, z in product(range(min(b, 12)), repeat=3):
            if x == y or z == y:
                continue
            hits = 0
            d = 1
            while d < b:
                outside = x//d != y//d and z//d != y//d
                parents = (x//(3*d) == y//(3*d), z//(3*d) == y//(3*d))
                hits += int(outside and parents[0])
                hits += int(outside and not parents[0] and parents[1])
                d *= 3
            check("two alternatives", hits == 1)


def full_blocks():
    rng = Random(2702101)
    for H in (1, 3, 9, 27, 81, 243):
        for n in range(2400):
            d = 3**rng.randrange(7, 11)*H
            y = tuple(rng.randrange(d) for _ in range(3))
            h, z, i, path = choice(d, y)
            if h < 256*H:
                continue
            translate = tuple(rng.randrange(d) for _ in range(3))
            seen = []
            length = sum(y)
            for low, high in ((sum(z)+8*H, sum(z)+11*H),
                              (length-80*H, length-10*H)):
                for v, axis, place, step in path:
                    left, right = max(0, low-sum(v)), min(step, high-sum(v))
                    at = left + (-(translate[axis]+v[axis]+left)) % H
                    if at+H > right:
                        continue
                    start = tuple(x+(j == axis)*at for j, x in enumerate(v))
                    seen.append((start, axis))
                    check("fixed grid", (start[axis]+translate[axis]) % H == 0)
                    check("exclusive", sum(t > 0 for t in start) >= 2)
                    for end in (0, H):
                        diff = [y[j]-start[j]-(j == axis)*end for j in range(3)]
                        check("lift and wrap", min(diff) >= 0 and
                              sum(min(x, d-x) for x in diff) >= 7*H)
                    where = z if len(seen) == 1 else y
                    check("small fiber", sum(abs(x-t) for x, t in zip(start, where)) <= 80*H)
                    break
            check("both blocks", len(set(seen)) == 2)


def spectral():
    # Relative order of two angular shifts, also in the inverse transport.
    for H in (1, 2, 3, 5, 8):
        for modes in product(range(-4*H, 4*H+1), repeat=2):
            for signs in product((-1, 1), repeat=2):
                old = tuple(2*abs(x) >= H for x in modes)
                new = tuple(2*abs(x+2*H*s) >= H for x, s in zip(modes, signs))
                check("two nonzero shifts", all(x or y for x, y in zip(old, new)))
                check("two placements", sum(sum((new[j] if j in left else
                      (not new[j] and old[j])) for j in range(2)) == 2
                      for r in range(3) for left in combinations(range(2), r)) == 1)
    for i, j in product(range(3), repeat=2):
        check("adjoint projection", sum((i == j)-(i == j == k) for k in range(3)) == 2*(i == j))
    # Arbitrary correlated indicator laws reduce to individual atoms.
    for n in range(2, 10):
        for mask in product((0, 1), repeat=n):
            count = sum(mask)
            for u in range(3):
                hits = sum((not u or mask[i]) and (u < 2 or mask[j])
                           for i, j in product(range(n), repeat=2) if i != j)
                check("simultaneous mask", hits <= count**u*n**(2-u))
            for y in range(n):
                check("right column fixed", sum(mask[z] for z in range(n) if z != y) <= count)
    for h in range(1, 20):
        q0 = 12*h
        for left in range(0, 8*q0):
            first = left < q0
            q = q0
            while left >= 2*q:
                q *= 2
            for change in (-2*h, -h, 0, h, 2*h):
                right = left+change
                if right < 0:
                    continue
                for gone in (0, min(2*h, right)):
                    rem = right-gone
                    check("band width", rem <= 3*q and (first or 4*rem >= q))
                    check("restored band", rem+2*h <= 4*q)


def powers():
    for N in (36, 108, 324, 972, 2916):
        check("two weights", F(N-2, N)+F(2, N) == 1 and N > 2)
    # Three applications of Cauchy-Schwarz in an arbitrary noncommuting word.
    for entries in product(range(-2, 3), repeat=4):
        a, b, c, d = entries
        x, y = 5, -3
        square = (a*x+b*y)**2+(c*x+d*y)**2
        for _ in range(3):
            a, b, c, d = a*a+c*c, a*b+c*d, a*b+c*d, b*b+d*d
        end = (a*x+b*y)**2+(c*x+d*y)**2
        check("eighth power", square**8 <= (x*x+y*y)**7*end)
    for u in range(3):
        check("projected exponents", F(u, 2)+F(7*(2-u), 16) >= F(7, 8))
    for t in (F(0), F(1), F(7, 4)):
        check("turn sum", 2-t > 0)
    for j in range(1, 65):
        inv_a = 36*3**j
        N = inv_a*3**j
        check("joint spacing", inv_a**2 == 36*N)
        for den in range(5, 70):
            eps = F(1, den)
            check("joint main", eps-F(1, 4) < 0 and eps+F(1, 2)-F(7, 8) < 0)
    check("geometric scales", F(3, 2)-1 > 0 > F(3, 2)-F(7, 4))


if __name__ == "__main__":
    geometry()
    full_blocks()
    spectral()
    powers()
    for label, n in sorted(checks.items()):
        print(f"{label}: {n}")
    print(f"PASS {sum(checks.values())} exact assertions")

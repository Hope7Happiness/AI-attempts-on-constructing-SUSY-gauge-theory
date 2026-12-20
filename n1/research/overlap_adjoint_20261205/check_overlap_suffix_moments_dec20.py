"""Exact checks for the translated suffix moment proof."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from random import Random
from math import prod

counts = Counter()


def check(label, value):
    assert value, label
    counts[label] += 1


def paths():
    rng = Random(1305)
    for b in (81, 243, 729):
        N = 32*b
        for q in (3, 9, b//9):
            for rep in range(500):
                origin = [rng.randrange(b) for _ in range(4)]
                root = [(u+b*rng.randrange(32)) % N for u in origin]
                displacement = [rng.randrange(b) for _ in range(4)]
                site = [(u+v) % N for u, v in zip(root, displacement)]
                v = root[:]
                r = b
                steps = 0
                digits = [1]*4
                while r > 1:
                    r //= 3
                    for i, d in enumerate(displacement):
                        digit = d//r % 3
                        if digit and r < q:
                            digits[i] = max(r, digits[i])
                            check("whole run", all((a-c) % r == 0 for a, c in zip(v, origin)))
                            check("suffix", sum(displacement)-steps <= 4*(q-1))
                            base = v[:]
                            base[i] = (base[i]+rng.randrange(r)) % N
                            check("parent", all(((x-c) % N)//(3*r) == ((y-c) % N)//(3*r)
                                                for x, y, c in zip(base, site, origin)))
                        steps += digit*r
                        v[i] = (v[i]+digit*r) % N
                check("seam", v == site and steps == sum(displacement))
                check("classification", all((x-c) % q < 3*r
                      for x, c, r in zip(site, origin, digits)))
    for q in (3, 9, 27):
        def leading(x):
            d = 1
            while 3*d <= x:
                d *= 3
            return d
        hist = Counter(leading(i) for i in range(q))
        for t in product(hist, repeat=4):
            check("tuple", prod(hist[i] for i in t) <= 81*prod(t))
    # Product origin with each of the four factors missing one coordinate.
    for b in (3, 6, 9):
        for rep in range(6):
            v = [{x: rng.randrange(10) for x in product(range(b), repeat=3)}
                 for _ in range(4)]
            lhs = sum(prod(v[i][s[:i]+s[i+1:]] for i in range(4))
                      for s in product(range(b), repeat=4))
            rhs = prod(sum(x**3 for x in row.values()) for row in v)
            check("transverse Holder", lhs**3 <= rhs)


def fractions():
    # Count the sites using an actually congested digit at a moving origin.
    for n in (9, 18):
        for axis in range(4):
            for shift in (0, 1, n-2):
                r = 3
                s = [(shift+2*i) % n for i in range(4)]
                used = Counter()
                marks = 0
                def heavy(y):
                    return (sum((k+2)*x for k, x in enumerate(y))+shift) % 7 < 4
                # Using complete runs also tests the first-run convention for digits two.
                for x in product(range(n), repeat=4):
                    offset = [(a-c) % (3*r) for a, c in zip(x, s)]
                    if offset[axis]//r == 0:
                        continue
                    y = [(v-o+(o//r*r if i < axis else 0)) % n
                         for i, (v, o) in enumerate(zip(x, offset))]
                    seen = []
                    for _ in range(r):
                        if heavy(y):
                            seen.append(tuple(y))
                        y[axis] = (y[axis]+1) % n
                    if len(seen)*2 >= r:
                        used.update(seen)
                        marks += 1
                transverse = [range(n) if i == axis else range(s[i] % r, n, r)
                              for i in range(4)]
                num = sum(heavy(y) for y in product(*transverse))
                check("incidence", max(used.values(), default=0) <= (3*r)**4)
                check("congruence", all(all(i == axis or (v-s[i]) % r == 0
                      for i, v in enumerate(y)) for y in used))
                check("fraction", marks*r <= 2*sum(used.values()) <=
                      2*(3*r)**4*num)
                check("residue bound", num*r**3 <= n**4)


def splitting():
    rng = Random(5)
    for length in range(1, 21):
        for _ in range(60):
            a, b = ([0]+sorted(rng.randrange(100) for _ in range(length))
                    for _ in range(2))
            first = sum((a[j]-a[j-1])*(100-b[j-1]) for j in range(1, length+1))
            second = sum((100-a[j])*(b[j]-b[j-1]) for j in range(1, length+1))
            check("two arguments", first+second+(100-a[-1])*(100-b[-1]) == 10000)
    for length in range(1, 13):
        for order in product(range(3), repeat=length if length < 8 else 7):
            h = [F(1, 5*2**j) for j in order]*(length//len(order)+1)
            h = h[:length]
            check("last steps", sum(length*x <= 2*sum(h) for x in h)*2 >= length)


def exponents():
    p = F(7, 18)
    check("endpoint", 3*p == F(7, 6))
    check("slack", F(3, 2)-F(4, 3)-p/3 == F(1, 27))
    check("low one", 4*p/(4+p) == F(28, 79))
    check("low two", 4*p/3 == F(14, 27))
    for j in range(1, 71):
        a = p/2 if j == 1 else p if j == 2 else 4*p/3
        b = p if j == 1 else 4*p/3
        edge = F(14, 65) if j == 1 else F(28, 195) if j == 2 else F(7, 27*j-7)
        check("threshold", b/(2*j-a) == edge > F(1, 8*j))
        for t in range(0, 130):
            k = edge*F(t, 100)
            theta = j*(1+k)/(2*j+b-a)
            g = j-(2*j-a)*theta
            check("matching", g == b*theta-j*k)
            check("power", g == ((14-65*k)/79 if j == 1 else (56-390*k)/223
                  if j == 2 else F(7, 27)-(j-F(7, 27))*k))
            check("strict", (g > 0) == (t < 100))
            if g > 0:
                check("available", 0 < theta < 1)
            if not t:
                check("hard lower", g >= F(14, 79) > F(1, 9))


def normalization():
    for j in range(18):
        b = 3**j
        n = 32*b
        for g in (F(1, 64), F(1, 2), F(1), F(10), F(30)):
            for m in range(1, 51):
                sigma = min(F(1), g*m/(2*n))
                check("two mean rows", 1/(b*sigma) <= 64/g)
                check("physical inverse", 1/(b*sigma) == 64/(2*n*sigma))
                check("masked", (1+4*n*n*sigma**2)/sigma**2 <= 4*n*n*(1+1/g**2))
                s0 = g/2
                low = s0*m/(100*n)
                check("low shift", low*low+F(1, n**4) <= s0*s0/(4*n*n)+F(1, n**4) <= 1)
                check("hard edge unshifted", F(1)+F(1, n**4) > 1)


if __name__ == "__main__":
    normalization()
    paths()
    fractions()
    splitting()
    exponents()
    print(dict(counts))
    print("PASS", sum(counts.values()), "exact checks")

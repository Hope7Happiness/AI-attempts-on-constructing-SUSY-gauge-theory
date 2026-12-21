"""Exact checks of the extra temporal characters and the six endpoints."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

counts = Counter()


def check(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def place(x):
    assert any(x)
    d = 1
    while all(i % (3*d) == 0 for i in x):
        d *= 3
    return d


def walk(x, b):
    z = [0]*4
    out = [tuple(z)]
    d = b//3
    while d:
        for i in range(4):
            for _ in range((x[i]//d % 3)*d):
                z[i] += 1
                out.append(tuple(z))
        d //= 3
    return out


def columns():
    rng = Random(271221)
    for b in (3, 9, 27, 81, 243):
        xs = (product(range(b), repeat=3) if b <= 9 else
              [tuple(rng.randrange(b) for _ in range(3)) for _ in range(320)])
        for x in xs:
            if not any(x):
                continue
            d = place(x)
            for i in range(10):
                t, u = rng.randrange(b), rng.randrange(b)
                a, c = walk((t, *x), b), walk((u, *x), b)
                suffix = [(s, *x) for s in range(t-t%d, t+1)]
                check("column suffix", a[-len(suffix):] == suffix)
                l = next((j for j, pair in enumerate(zip(a, c)) if pair[0] != pair[1]),
                         min(len(a), len(c)))
                dist = len(a)+len(c)-2*l
                if t//d == u//d:
                    check("straight between", dist == abs(t-u))
                else:
                    check("different subtrees", dist >= 2*d)
                by_x = {}
                for z, w in zip(a, a[1:]):
                    y = z[1:]
                    if not any(y) or z[0] == w[0]:
                        continue
                    k = place(y)
                    first = by_x.setdefault(y, z[0]//k)
                    check("one bin", first == z[0]//k == w[0]//k)
        if b >= 9:
            marked = [tuple(v*b//9 for v in x) for x in product(range(9), repeat=3)
                      if any(x)]
            check("marked counts", Counter(place(y) for y in marked) ==
                  Counter({b//3: 26, b//9: 702}))
            for i, x in enumerate(marked):
                y = marked[(i+1) % len(marked)]
                check("line separation", sum(abs(j-k) for j, k in zip(x, y)) >= b//9)
        for q in range(13):
            for j in range(1, 110):
                for k in range(0, 2*q+1, 2):
                    possible = range(abs(k-j), k+j+1, 2)
                    check("fusion dimension", sum(l+1 for l in possible) == (k+1)*(j+1))
                    if j > 48:
                        check("large", 2*min(possible) > j)
            if b >= 27:
                check("available", 9*(b-q*(b//27-1)) >= 5*b)


def cuts():
    # For each column choose one source at either end in each set (2).
    # The two common prefixes can be in spin zero. The straight suffix
    # is one triplet, which the extra triplet can cancel.
    for b in (27, 81, 243, 729):
        for n in (2, 3, 5):
            d = b//3
            x = (d, 2*d, 0)
            active = set()
            required = []
            for i in range(n):
                for j in range(3):
                    first, last = j*d, (j+1)*d-1
                    a = walk((first, *x), b)
                    c = walk((last, *x), b)
                    check("common prefix", a == c[:len(a)])
                    check("triplet suffix", len(c)-len(a) == d-1)
                    active.update(i*b+z[0] for z in c[len(a)-1:-1])
                    required.extend([i*b+first, i*b+last])
            seam = n*b-5
            shifted = {(v+seam) % (n*b) for v in active}
            residual = set(range(n*b)) - shifted
            check("seam", len(residual) == 3*n)
            ends = {v for v in range(n*b) if ((v in active) != ((v-1) % (n*b) in active))}
            check("six per cell", len(ends) == 6*n and ends == set(required))
    # Enumerate every pattern of active bonds in a bin of nine vertices.
    for mask in range(1, 256):
        used = [q for q in range(8) if mask >> q & 1]
        missing = 8-len(used)
        check("two ends", min(used) <= missing and 7-max(used) <= missing)
        check("distinct", min(used) < max(used)+1)
    for b in (243, 729, 2187):
        for d in (b//3, b//9):
            for t in range(b//40+1):
                check("one original interval", d-1-t > 0 and 2*t < d)
                check("cap", (2*b//d <= 12) == (d == b//3))


def char(k, z):
    # Laurent weights for diagonal SU(2), evaluated in the complexification.
    return sum(z**(k-2*j) for j in range(k+1))


def inversion():
    for z in (F(3, 2), F(1), F(-1), F(-2, 5)):
        for k in range(10):
            for l in range(10):
                check("product character",
                      char(k, z)*char(l, z) == sum(char(t, z)
                      for t in range(abs(k-l), k+l+1, 2)))
                # Weyl's integration on symmetric Laurent polynomials:
                # constant coefficient minus the coefficient of z^2.
                poly = Counter(i+j for i in range(-k, k+1, 2) for j in range(-l, l+1, 2))
                check("central orthogonality", poly[0]-poly[2] == (k == l))
    for beta in (1, 2, 3, 5, 9):
        for b in (beta**4, beta**5, 3**12):
            for p in range(6, 13):
                bound = F(beta**(4*p+24), b**(p+24))
                for u in range((p-6)//2+1):
                    for a in range(p-6-2*u+1):
                        f = 4*u+a
                        check("components", f <= 2*(p-6))
                        check("squared tuple price",
                              F(beta**(8*p-2*f)*b**(2*f), b**(5*p)) <= bound)
                check("six sites", bound <= F(beta**48, b**30))
            for n in (2, 3, 5):
                w = F(beta**4, b)
                extra = F(beta**24, b**15)
                power = (1+w)**n
                check("spatial block",
                      (power+extra**n)**(n**3)-power**(n**3)
                      <= n**3*extra**n*(power+extra**n)**(n**3-1))


if __name__ == "__main__":
    columns()
    cuts()
    inversion()
    print(dict(counts))
    print("PASS", sum(counts.values()), "exact assertions")

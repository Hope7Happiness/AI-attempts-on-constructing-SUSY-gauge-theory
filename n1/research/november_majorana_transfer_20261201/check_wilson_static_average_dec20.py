"""Walk, momentum, spin and radial average identities with exact integers."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb

counts = Counter()


def check(tag, cond):
    if not cond:
        raise AssertionError(tag)
    counts[tag] += 1


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def star():
    for d in range(7):
        for k in range(d % 2, d+1, 2):
            for t in {abs(k-1), k+1}:
                a = Q(t*(t+2)-k*(k+2)-3, 8)
                check("star eigenvalue", a == (Q(k, 4) if t == k+1 else -Q(k+2, 4)))
                check("star bound", a >= -Q(d+2, 4) >= -2)
    check("constant", Q(3, 4)**2 / Q(13, 2) == Q(9, 104))


def walk():
    steps = [v for v in product(range(-1, 2), repeat=3) if sum(map(abs, v)) == 1]
    waves = list(product(range(3), repeat=3))

    def wave(x, k):
        return (1, 0, -1, 0)[sum(a*b for a, b in zip(x, k)) % 4]

    p = Counter({(0, 0, 0): 1})
    for t in range(10):
        check("mass", sum(p.values()) == 12**t)
        b = Counter()
        for x, v in p.items():
            b[x] += 6*v
            for e in steps:
                b[add(x, e)] += v
        for k in waves:
            lam = 6-sum(wave(e, k) for e in steps)
            r = 12-lam
            check("multiplier", 0 <= r <= 12)
            m = sum(v*wave(x, k) for x, v in p.items())
            check("walk", m == r**t)
            if lam:
                u = sum(v*(wave(x, k)-1) for x, v in p.items())
                check("potential", Q(u, lam) == -Q(1, 12)*sum(
                    r**j*12**(t-j) for j in range(t)))
                for x in ((1, 0, 3), (2, 1, 7), (0, 0, 0)):
                    check("source sign", sum(wave(add(x, e), k)-wave(x, k)
                                             for e in steps) == -lam*wave(x, k))
            else:
                check("zero", k == (0, 0, 0) and m == 12**t)
        p = b
    for j in range(100):
        b = [0]+[comb(j, i) for i in range(j+1)]+[0]
        check("unit shift", sum(abs(x-y) for x, y in zip(b, b[1:])) == 2*max(b))
        if j and j % 2 == 0:
            check("atom ratio", Q(max(b), 2**j)
                  == Q(j-1, j)*Q(comb(j-2, j//2-1), 2**(j-2)))


def spectral():
    for x, y, u, v in product(range(1, 9), repeat=4):
        mass = Q(3, 4)
        a, b = mass*Q(u, u+v), mass*Q(v, u+v)
        power = a*x+b*y
        if power > Q(13, 2):
            continue
        inv = a/x+b/y
        check("lower", inv >= Q(9, 104))
        check("defect", power*inv-mass**2 == a*b*Q((x-y)**2, x*y))
    for L in range(1, 65):
        for d in range(2*L+1):
            # Intersection along the displacement, in units of pi.
            half = Q(d, 2)
            caps = 2*(Q(2*L**3, 3) - L*L*half + half**3/3)
            v = Q(4*L**3, 3)
            check("continuous overlap", caps/v == 1-Q(3*d, 4*L)+Q(d**3, 16*L**3))
            check("range", 0 <= caps <= v)
        for m in range(1, 65):
            s = Q(m, 19)
            check("radial bound", L**3*s/(1+L*s)**4 <= 1/s**2)


if __name__ == "__main__":
    star()
    walk()
    spectral()
    print(dict(counts))
    print("PASS", sum(counts.values()))

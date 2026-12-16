"""Separated-band, signed-weight and parity diagnostics for Wilson issue 270."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

checks = Counter()


def check(key, claim):
    if not claim:
        raise AssertionError((key, checks))
    checks[key] += 1


def width(j):
    return 48*(j+1)*2**j


def choices(j):
    if not j:
        return list(range(width(0)))
    x = choices(j-1)
    return x+[i+width(j)-width(j-1) for i in x]


def bands():
    # Doubled coordinates permit odd shared slices and link midpoints.
    for j in range(1, 6):
        w, v = width(j), width(j-1)
        check("exact gap", w-2*v == 48*2**j)
        check("fair proposals", len(set(choices(j))) == 48*2**j)
        for n in [4*w+33, 4*w+34]:
            check("mirror parity", (1+n) % 2 == int(n % 2 == 0))
            sides = [set(), set()]
            for i in range(v):
                for offset in [1, 1+n]:
                    sides[0].add(2*i+offset)
                    sides[1].add(2*(w-v+i)+offset)
            # Dilate each possible mirror by the maximal child radius.
            # r=1, r0=2. Include both endpoint roundings.
            radius = 2*(2**(j-1)+2)+2
            dilated = []
            for side in sides:
                starts = Counter()
                for x in side:
                    starts[(x-radius) % (2*n)] += 1
                    starts[(x+radius+1) % (2*n)] -= 1
                count = sum(int(x-radius < 0 or x+radius >= 2*n)
                            for x in side)
                out = set()
                for t in range(2*n):
                    count += starts[t]
                    if count:
                        out.add(t)
                dilated.append(out)
            check("separated on circle", not (dilated[0] & dilated[1]))
            check("both hit possibilities", all(dilated))
            for pos in [0, v, 2*v, w-1, w, n-1, n+1, 2*n-1]:
                for raw, cooked in zip(sides, dilated):
                    hit = any(min(abs(x-pos), 2*n-abs(x-pos)) <= radius
                              for x in raw)
                    check("cyclic footprints", hit == (pos in cooked))
    for j in range(3):
        w = width(j)
        for n in (4*w+7, 4*w+8):
            p = Counter((i+z) % n for i in range(n) for z in choices(j))
            check("translation exact", len(p) == n and
                  all(x == len(choices(j)) for x in p.values()))
    for d in range(1, 4097):
        j = (d-1).bit_length()
        check("entry width", width(j) < 96*(j+1)*d)
        if j:
            check("child degree", (d+1)//2 <= 2**(j-1))
            check("total degree", d//2+(d+1)//2 == d)
    for m in [1, 2, 8]:
        for hits in product([0, 1, 2], repeat=m):
            a = hits.count(1)
            b = hits.count(2)
            check("conditional offspring", F(a+b, 2) <= (4 if m == 8 else 1))


def exponents():
    alpha = F(667, 2000)
    check("gain", 3*alpha == 1+F(1, 2000))
    check("past old endpoint", alpha-F(1, 3) == F(1, 6000))
    check("local range", alpha < F(3, 8) < F(1, 2))
    check("vacuum log budget", 4*3-3*F(11, 3) == 1)
    for j in range(1, 301):
        eps = F(j, 300)
        check("row pressure", 4*(4+eps/2)-3*(F(16, 3)+eps) == -eps)
        check("row cut", 1+3-(4+eps/2) < 0)
        sigma = F(j, 10000)
        A = max(10**8, 1000/sigma)
        check("residual ordinary", 4-F(3*A, 200000) < -100)
        check("selected", 3-5*sigma*A < -100)
        check("all ends", 1+5*alpha < 2*A)
        check("pair reinserted", 4-30*A < 0)
        check("after join", 1-28*A < -100)
        check("endpoint sum", 4*alpha < 2)
        check("axis rate", 1-8*sigma > 1-16*sigma > 0)
    for S, d, b in product([2, 5, 17, 64], range(200), range(1, 7)):
        charges = max(0, d//(S+1)-b)+2+b-1
        check("incomplete final interval", charges*(S+1) >= d)


def parity():
    for i in range(1, 24):
        x = F(i, 48)
        for a, b in product(range(17), repeat=2):
            time = 1-x*F(a, 16)
            periodic = 1-x*F(b, 16)
            check("seams", 1-x <= periodic <= 1 and 1-x <= time <= 1)
            if periodic <= time:
                p = (1-periodic/time)/2
                check("odd probability", 0 <= 2*p <= x/(1-x))
                if p:
                    check("parity odds", (1-p)/p >= 2*(1-x)/x-1)


bands()
exponents()
parity()
print(dict(checks))
print(sum(checks.values()), "exact checks passed")

"""Finite rational tests for the block Wilson penalty."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, comb, prod

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def neighborhoods():
    # A face may extend one step outward from a vertex at distance four.
    outward = 0
    for v in product(range(-4, 5), repeat=4):
        if sum(map(abs, v)) > 4:
            continue
        for i, j in combinations(range(4), 2):
            for a, b in product((-1, 1), repeat=2):
                corners = [tuple(y+int(k == i)*di+int(k == j)*dj
                                 for k, y in enumerate(v))
                           for di in (0, a) for dj in (0, b)]
                radius = max(abs(y) for z in corners for y in z)
                test("face_in_cube", radius <= 5)
                outward += int(radius > 4)
    test("radius_four_misses", outward == 8*3*2)


def geometry():
    # The four-dimensional overlap is a product of the one-axis counts.
    for s in (6, 7, 8, 11, 14):
        for N in range(12*s, 16*s):
            n = N//s
            start = list(range(0, n*s, s))
            bins = [range(i*s, (i+1)*s if i+1 < n else N) for i in range(n)]
            for x, block in zip(start, bins):
                test("length", s <= len(block) <= 2*s)
                test("halo", block[0]-6 >= x-3*s and block[-1]+6 <= x+3*s)
                test("unique_corner", sum(y in block for y in start) == 1)
            for y in range(N):
                hit = sum(min(abs(x-y), N-abs(x-y)) <= 3*s for x in start)
                test("overlap", hit**4 <= 7**4)
    for d in range(1, 21):
        # A fixed position under a full list on a periodic one-axis toy grid.
        n = 30*d
        slots = [x for x in range(n) if x % d == 0]
        for y in range(3*d):
            anchors = [x for x in slots if min(abs(x-y), n-abs(x-y)) <= 3*d]
            test("exact_cover", len(anchors) == 6+int(y % d == 0))


def tails():
    for entries in range(1, 8):
        for beta in (F(10), F(21, 2), F(71, 4)):
            n = ceil(beta*entries)
            for e in (F(0), F(2, 17), F(1, 2), F(13, 9), 2*F(entries)):
                p = e/(2*entries)
                test("mean", beta*e/2 <= n*p <= 11*beta*e/20)
                probs = [comb(n, j)*p**j*(1-p)**(n-j) for j in range(n+1)]
                test("unit", sum(probs) == 1 and min(probs) >= 0)
                for x in (F(4), F(19, 3), F(20)):
                    low, high = (sum(probs[ceil(3*l*x/4):]) for l in (1, 2))
                    test("order", 0 <= high <= low <= 1)
    for q in (F(0), F(1, 4), F(1, 2), F(1)):
        for p in product((F(0), F(1, 17), F(1, 2), F(1)), repeat=3):
            for active in (0, 1):
                total = 1-(1-active*q)*prod(1-z for z in p)
                test("penalty", max(active*q, *p) <= total <= min(1, active*q+sum(p)))
                test("division", 16*total <= (1+32*active*q)*prod(1+32*z for z in p))


def gradient():
    # A box, a varying scalar multiplication and unitary signs on its edges.
    for s in (2, 3):
        sites = list(product(range(s), repeat=4))
        for seed in range(10):
            h = {x: ((sum((i+1)*v for i, v in enumerate(x))+3)*seed) % 11-5
                 for x in sites}
            weights = {x: ((sum(x)+1)*(seed+1)) % 7 for x in sites}
            energy = 0
            for x in sites:
                for i in range(4):
                    if x[i]+1 < s:
                        y = tuple(z+int(j == i) for j, z in enumerate(x))
                        energy += (h[x]-(-1)**(x[(i+1) % 4]+seed)*h[y])**2
            lhs = sum(weights[x]*h[x]**2 for x in sites)
            w = sum(weights.values())
            for y in sites:
                test("corner", lhs <= w*(2*h[y]**2+16*s*energy))
            test("averaged", len(sites)*lhs <= w*(2*sum(z**2 for z in h.values())
                 +len(sites)*16*s*energy))
            test("quadratic", w*w <= len(sites)*sum(v*v for v in weights.values()))


def coercivity():
    test("singular", F(3, 8*129) > F(1, 512))
    for sigma in (F(1, 21), F(1, 64), F(1, 1000), F(1, 10**8)):
        test("margin", 1-2*sigma/100 > F(3, 4) and 128+sigma/100 < 129)
        for d in (2592, 4000, 10**6, 10**16):
            u = F(1, d)
            for m in (-u, u):
                for j in range(17):
                    K = F(j, 2)
                    W = (u+K)*sigma/100
                    pos = u*u-u*W
                    mixed = u*u+2*(1+m)*K-W
                    combi = (1-u)*pos+u*mixed
                    test("interpolation", combi == u*u+2*u*(1+m)*K-(2*u-u*u)*W)
                    test("gradient", combi >= (1-sigma/50)*u*u+u*K)
                    test("moving", (1-sigma/2)*u-2*u*u > 0)
                    e = sigma*F(j, 16*60)
                    tilt = (1-sigma/2)*(1-sigma/50)-(1-sigma)**2-15*e
                    test("tilted", tilt == 37*sigma/25-99*sigma**2/100-15*e
                         and tilt >= sigma/2)
            for v in (F(0), u/512, 3*u/516, u, F(1)):
                lower = 1-sigma*(2*u+v)/100-121*v
                test("upper", (1-u)**2+2*v+4*v+v**2 <= 1-u+7*v)
                test("negative_mass", lower > 1-u+7*v or 3*u/4 <= 129*v)


if __name__ == "__main__":
    neighborhoods()
    geometry()
    tails()
    gradient()
    coercivity()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")

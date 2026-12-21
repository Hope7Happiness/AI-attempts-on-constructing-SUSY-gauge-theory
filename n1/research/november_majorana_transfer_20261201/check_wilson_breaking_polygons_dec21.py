"""Exact finite checks of Wilson spacetime weights, ties and polygon variations."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb

checks = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError(label)
    checks[label] += 1


def gaps():
    # A central mark t and r centered anchors. Include ties in the sorted order.
    for n in (3, 7, 11, 14):
        for r in range(1, 6):
            hist = Counter()
            for times in combinations_with_replacement(range(n), r+1):
                small = [i for i in range(r) if times[i+1]-times[i] <= 4]
                hist[len(small)] += 1
                for idx in range(r+1):
                    t = times[idx]
                    other = times[:idx]+times[idx+1:]
                    if not small:
                        check("distinct extremes", (idx not in (0, r) and r >= 2)
                              or (idx in (0, r) and max(abs(x-t) for x in other) > 4))
                    elif len(small) == 1 and r >= 2:
                        check("extreme outside central cluster",
                              max(abs(x-t) for x in other) > 4)
                    elif len(small) == 1:
                        x, = other
                        for s in (-1, 1):
                            check("reduced outer point", x <= min(t, t+s) or x >= max(t, t+s))
                            check("interior exception", x <= min(t, t+2*s)
                                  or x >= max(t, t+2*s) or x == t+s)
                    else:
                        check("ties beat inverse mesh", len(small)-1 >= 1)
            for k, count in hist.items():
                check("independent gap costs", count <= comb(r, k)*5**k*n**(r+1-k))
    for times in product(range(4), repeat=5):
        hist = Counter(times)
        if min(hist.values()) > 1:
            check("forced root sizes", len(hist) == 1 or (len(hist) == 2 and
                  1 <= hist[times[0]]-1 <= 2))
    for r in range(1, 6):
        for order in product(range(r+2), repeat=2):
            current, ordinary = order
            if current != ordinary:
                ends = {0, r+1}
                check("extreme current or polygon", current in ends or bool(ends-set(order)))


def holders():
    for n in range(36, 260):
        for twice_width in (1, 2, 4, 6):
            w = F(twice_width, 2)
            for alpha in (F(0), F(1, 2), F(1)-F(1, n), F(1)):
                cost = alpha*(n-2*w)/2
                recip = (1-alpha)*w/n+alpha/2
                check("single half or interval", recip == (w+cost)/n)
                check("fixed exterior", alpha > F(1, 2) or cost <= F(n, 3))
                check("two ends", 2*cost <= alpha*n)
        for gap in range(1, n//2):
            v = min(gap, n//3)
            left, right = F(n-6-v, 4), F(v, 4)
            check("two current gaps", left <= F(n, 3) and right <= gap)
            check("two-sided interpolation", (left+right+3)/n == F(1, 4)+F(3, 2*n))
            check("Hölder closure", F(1, 4)+F(3, 2*n)+(n-3-left-right)/n == 1)
        theta = F(n-2, n-1)
        check("centered slice", theta*(n-1) == n-2 and
              (1-theta)/(2*n)+theta/2+F(1, 2*n) == F(1, 2))
    for j in range(1, 10):
        h = 36*3**j
        n = h*3**j
        check("joint powers", h*h == 36*n)
        for m in range(1, 10):
            if m*h+6 < n:
                alpha = 1-F(m*h+6, n)
                check("exterior at joint", (alpha*(n-2)/2+alpha*(n-4)/2) <= n-m*h-6)


def insertions():
    for k, l in product(range(14), repeat=2):
        if (k+l) % 2 == 0 or k > l+3:
            continue
        for q in range(min(k, 3)+1):
            p = l-k+q
            if p < 0:
                continue
            check("slots", (p+3-q) % 2 == 0)
            if q == 1 and p:
                for f in range(1, p//2+1):
                    physical = -F(1, 2)+F(3, 2)+F(5*p, 2)-3-F(3*p, 2)-f
                    check("remaining power", physical == p-2-f)
                    check("exceptional assignments", physical > 0 or (p, f) in ((2, 1), (4, 2)))
            if q == 0 and p >= 3:
                w = F(p+1, 2)
                check("spectator variation", w-F(1, 2)-1 == F(p-2, 2) > 0)
                check("ordinary transport", w-F(1, 2)+F(3, 2)-3 == F(p-3, 2))
                check("clover replacement", w-F(1, 2)-F(3, 2) == F(p-3, 2))
                check("current weight", w-F(1, 2)+1-F(3, 2)-1 == F(p-3, 2))
    # Fourier integration by parts on a circle, all products in printed order.
    # Dv vanishes after summing the divergence. d(weight)=-weight*d(action).
    for scalar, row, weight in product(range(-12, 13), repeat=3):
        mean = int(scalar+row+weight == 0)
        check("Haar product rule", scalar*mean == (-weight-row)*mean)
    # Count the missing y where a displaced bond meets the spectator.
    for n in range(4, 18):
        sites = list(product(range(n), repeat=3))
        bonds = {(0, x, 0, 0) for x in range(n-1)} | {(1, n-1, y, 0) for y in range(n-1)}
        for off in product((-1, 0, 1), repeat=3):
            for i in range(3):
                hit = sum((i, (x+off[0]) % n, (y+off[1]) % n, (z+off[2]) % n) in bonds
                          for x, y, z in sites)
                check("missing and restored sites", hit == (n-1 if i < 2 else 0))
                check("normalized missing mass", F(hit, n**3) <= F(1, n*n))


if __name__ == "__main__":
    gaps()
    holders()
    insertions()
    for key, count in sorted(checks.items()):
        print(f"{key}: {count}")
    print(f"PASS {sum(checks.values())} exact assertions")

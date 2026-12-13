"""Exact checks of a common terminal spectral interval."""
from fractions import Fraction as F
from itertools import product
from random import Random

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def envelope():
    # Work with powers of two, computing all intersections as rationals.
    rng = Random(13205)
    for R in (2, 4, 6, 10, 14):
        for run in range(25):
            S = range(0, R+1, 2)
            heights = {i: rng.randrange(-800, 3200) if i else 0 for i in S}
            heights[2] = max(heights[2], 600)
            L = max(heights.values())  # certified lower bound on log2 of sum
            d = F(L, 16*R*(R//2+1))
            best = None
            for i in S:
                left, right = -F(L, 2*R), -F(L, 4*R)
                for j in S:
                    if j < i:
                        left = max(left, F(heights[j]-heights[i], i-j))
                    if j > i:
                        right = min(right, F(heights[j]-heights[i], i-j))
                best = max(best or (F(), 0, F()), (right-left, i, (left+right)/2))
            length, k, center = best
            check(length >= 4*d and 2 <= k <= R)
            for x in (center-d, center+d):
                check(-F(L, 2*R) <= x <= -F(L, 4*R))
                check(all(heights[k]+k*x >= heights[i]+i*x+2*d for i in S if i != k))
        for i, j in product(range(R+1), range(1, 21)):
            if (i+j) % 2 == 0:
                check(i <= (R-1)*j)
                u = F(1, 7)
                check((u**R)**j <= u**(i+j))


def polynomial(roots):
    c = [F(1)]
    for r in roots:
        c = [r*v+w for v, w in zip(c+[F()], [F()]+c)]
    return c


def annulus():
    # Roots are the negatives of the listed numbers, including zeros.
    for R in (2, 4, 8):
        for k in range(2, R+1, 2):
            for a in (F(), F(1, 10**8)):
                roots = [a]*k+[F(10**6)]*(R-k)
                c = polynomial(roots)
                low, high = F(1, 100), F(1, 10)
                for s in (low, (low+high)/2, high):
                    main = c[k]*s**k
                    check(sum(c[i]*s**i for i in range(R+1) if i != k) < main/100)
                check(sum(x < low for x in roots) == k == sum(x <= high for x in roots))
                for w in (F(1, 10**5), low/2):
                    q = [1/(w+v) for v in roots]
                    check(all(1-w*v >= 0 for v in q))
                    check(q[k-1] >= 1/(low+w))
                    check(k == R or q[k] <= 1/(high-w))
                    for s in (low, high):
                        p = d = F(1)
                        for r, xi in zip(roots, q):
                            p *= s+r
                            d *= (w+r)*(1-w*xi+s*xi)
                        check(p == d)


def matrices():
    # A nonnormal triangular compression and its inverse, with real
    # entries repeated in a paired frame. Test singular bounds by minors.
    for i, j, k in product(range(1, 9), range(1, 9), range(-4, 5)):
        a, b = F(i*i, 7), F(j*j, 7)
        c = F(2*i*j*k, 28)
        for x, y, z in ((a, b, c), (1/a, 1/b, -c/(a*b))):
            check(4*x*y >= z*z)
            check(x*x+y*y+z*z <= (4*max(x, y))**2)
            upper, lower = 4*max(x, y), min(x, y)/4
            for bound in (upper, lower):
                det = (x*y)**2-(x*x+y*y+z*z)*bound**2+bound**4
                check(det >= 0)
        if i != j:
            check(a*b > 0 and 1/(2*(a+b)) <= 1/(2*max(a, b)))


if __name__ == "__main__":
    envelope()
    annulus()
    matrices()
    print("Overlap spectral interval:", count, "exact assertions")

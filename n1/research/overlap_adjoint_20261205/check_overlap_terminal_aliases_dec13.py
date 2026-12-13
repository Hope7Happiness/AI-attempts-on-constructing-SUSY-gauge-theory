"""Exact thermal alias, Clifford, perturbation and hierarchical path tests."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt, prod

import sympy as sp


count = 0


def check(value):
    global count
    if not value:
        raise AssertionError(count)
    count += 1


def aliases():
    # Angles measured in multiples of pi/(nb). Both Nyquist endpoints
    # are excluded by the thermal congruence, also at even n=2.
    for n, b in product((2, 4, 8, 32, 96, 128), (1, 3, 9, 27, 81, 243)):
        for t in range(1, n, 2):
            fine = [k for k in range(-n*b+1, n*b, 2) if (k-t) % (2*n) == 0]
            positive = [k for k in fine if k > 0]
            negative = sorted(-k for k in fine if k < 0)
            check(len(fine) == b)
            check(len(positive) == len(negative)+1)
            check(all((k+t) % (2*n) == 0 for k in (-a for a in fine)))
            check(positive[-1] < b*n)
            for j, k in enumerate(negative):
                check(positive[j] < k < positive[j+1])
                check(k-positive[j] == 2*(n-t))
            if b > 1:
                # Chord lower and sine upper inequalities in the cotangent
                # difference, leaving the common reciprocal pi^2 outside.
                x, y = F(t, n*b), F(negative[0], n*b)
                check(0 < (y-x)/2 <= F(1, 2))
                check((y-x)/(x*y/4) >= F(4*b*(n-t), t))
            check(t*(n-t) >= n-1)


def symbol():
    a, w, t = sp.symbols("a w t", positive=True)
    # i gamma.sin has square -t. The two-term algebra has basis 1, i gamma.sin.
    check(sp.cancel(((w+a)+t/(w+a))/(2*w)).subs(t, w**2-a**2).simplify() == 1)
    check(sp.cancel((1-(w+a)/(w+a))/(2*w)) == 0)
    check(F(2*4, 8)*2**6 == 64)
    check(3**10 > 7*64)
    check(F(5*3+1, 2) == 8)
    # cos(u) > cos(v), independently of the spatial aliases. Test the
    # square roots in squared units, including the spatial zero mode.
    for i, j in combinations(range(-16, 17), 2):
        c, d = F(j, 16), F(i, 16)
        for spatial in product((F(-1), F(-1, 2), F(0), F(1, 3), F(1)), repeat=3):
            s = sum(1-x for x in spatial)
            A = sum(1-x*x for x in spatial)
            diff = A+(1-d*d)+(s-d)**2 - (A+(1-c*c)+(s-c)**2)
            check(diff == 2*s*(c-d) >= 0)
            check(s-d > s-c and A <= 2*s <= 12)


def coefficients():
    for l in range(1, 8):
        spectrum = [F(j, l) for j in range(1, l+1)]
        for signs in product((-1, 1), repeat=l):
            perturbed = [x*(1+F(s, 9)) for s, x in zip(signs, spectrum)]
            def expand(values):
                coeff = [1]
                for v in values:
                    coeff = [a+v**2*b for a, b in zip(coeff+[0], [0]+coeff)]
                return coeff
            for j, (c, d) in enumerate(zip(expand(spectrum), expand(perturbed))):
                check(comb(l, j)*F(1, l)**(2*j) <= c <= comb(l, j))
                check(c*F(8, 9)**(2*j) <= d <= c*F(10, 9)**(2*j))


def paths():
    for b in (3, 9):
        width = isqrt(b-1)+1
        changed = set()
        for axis in range(4):
            for j in range(b-width, b):
                pt = [0]*4
                pt[axis] = j
                changed.add((tuple(pt), axis))
        hits = 0
        for endpoint in product(range(b), repeat=4):
            x = [0]*4
            affected = False
            step = b//3
            while step:
                for axis in range(4):
                    for _ in range(step*(endpoint[axis]//step % 3)):
                        if (tuple(x), axis) in changed:
                            affected = True
                            check(endpoint[axis] >= b-width)
                        x[axis] += 1
                step //= 3
            hits += affected
            check(tuple(x) == endpoint)
        check(0 < hits <= b**4-(b-width)**4 <= 4*b**3*width)


if __name__ == "__main__":
    aliases()
    symbol()
    coefficients()
    paths()
    print(f"overlap terminal aliases: {count} exact assertions passed")

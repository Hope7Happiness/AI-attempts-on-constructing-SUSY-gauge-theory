"""Fieldwise coefficient inequalities and conditional mass increments."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import prod


count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def stencil():
    for n in (3, 4, 6, 8):
        norm = 0
        for x in product(range(n), repeat=4):
            targets = []
            for j, sign in product(range(4), (1, -1)):
                y = list(x)
                y[j] = (y[j]+sign) % n
                seam = -1 if j == 3 and y[j] != x[j]+sign else 1
                targets.append(tuple(y))
                norm += 12*seam*seam
            check(len(set(targets)) == 8 and x not in targets)
        check(norm == 96*n**4)
    check(F(96, 64*49) == F(3, 98))
    check(F(312*2, 1248) == F(1, 2))
    check(1+F(32, 2**20) < 2)
    check(1024*4//2 == 2048)
    check(2*384 == 768)


def marks():
    for volume in (1, 2, 3):
        for values in combinations_with_replacement((0, F(1, 4), F(1, 2),
                                                     F(11, 12), 1), 3*volume):
            poly = [1]
            for v in values:
                poly = [v*x+(1-v)*y for x, y in zip(poly+[0], [0]+poly)]
            check(sum(poly) == 1 and min(poly) >= 0)
            s = sum(1-v for v in values)
            for j in range(3*volume):
                check((j+1)*poly[j+1] >= (s-j)*poly[j])
            for x in (F(1, 65536), F(1, 8), F(1, 2), F(1)):
                plus = prod(v+x*(1-v) for v in values)-poly[0]
                check(x*s*poly[0] <= plus <= x)
                check(plus == sum(x**j*c for j, c in enumerate(poly) if j > 0))


def fibers():
    # The reference has three atoms, including fibers absent at one endpoint.
    f = (F(3, 2), F(-1), F(2, 5))

    def moment(w):
        z = sum(w)
        h = sum(a*b for a, b in zip(w, f))/z if z else F(0)
        v = sum(a*(b-h)**2 for a, b in zip(w, f))
        return z, h, v

    for u in product(range(3), repeat=3):
        z, h, v = moment(u)
        for w in product(range(3), repeat=3):
            zz, hh, vv = moment(w)
            derivative = vv+(zz*(h-hh)**2 if z else 0)
            if z:
                check(derivative == sum(a*(b-h)**2 for a, b in zip(w, f)))
            else:
                check(derivative == vv)
            for x in (F(1, 2**20), F(1, 19), F(2, 5), F(1)):
                mass, _, total = moment([a+x*b for a, b in zip(u, w)])
                joint = x*z*zz/mass if mass else 0
                check(joint <= min(z, x*zz))
                check(total-v == x*vv+joint*(h-hh)**2)
                check(0 <= total-v <= x*derivative <= x*zz*9)
                if z and zz:
                    check(total/mass-v/z == x*zz/mass*((total-v)/(x*zz)-v/z))
                    check(x*derivative-(total-v) == (x*zz)**2/mass*(h-hh)**2)


def tails():
    # Discrete layer cake with survival masses decreasing by a factor two.
    for base, excess in product(range(1, 25), repeat=2):
        for cost in (1, 4, 9, 13):
            terminal = cost+max(0, (base-1).bit_length()-(excess.bit_length()-1))
            check(F(base*2**cost, 2**terminal) <= excess)
            mass = sum(min(excess, F(base*2**cost, 2**t))
                       for t in range(1, 64))
            check(mass <= excess*(terminal+1))


if __name__ == "__main__":
    stencil()
    marks()
    fibers()
    tails()
    print(f"overlap conditional increments: {count} exact assertions passed")

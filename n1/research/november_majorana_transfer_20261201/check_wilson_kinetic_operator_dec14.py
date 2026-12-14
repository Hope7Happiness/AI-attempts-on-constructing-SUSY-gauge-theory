"""Exact diagnostics for the kinetic operator and the link form bound, #270.

The rational tests use bounds for the Bessel increments, never floating
point logarithms. They are finite checks of steps in the proof.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product

tests = Counter()


def check(key, claim):
    if not claim:
        raise ArithmeticError(key)
    tests[key] += 1


def shift_costs():
    # z/(1+z) <= log(1+z) <= arsinh z <= z.
    for b in (1, 2, 3, 5, 8, 17, 43, 101):
        low = F(0)
        high = F(0)
        for l in range(1, 131):
            low += F(2*l+1, 2*b+2*l+1)
            high += F(l+1, b)
            t = F(l, b)
            check("last half", low/b >= t*t/(4+2*t) >= min(t*t, t)/6)
            check("first step", low*b >= F(3, 5) and high == F(l*(l+3), 2*b))
            # For a forward step use the linear majorant at small t.
            # For t>=1 use 2 log(1+sqrt(t)) and sqrt(t)<=sqrt(6u_l/b).
            if t <= 1:
                check("small argument", (F(l+2, b)-F(2, b))**2 <= 6*low/b)
            else:
                check("large argument", t <= 6*low/b)
            for r in (1, 2, 5, 9, 23, 77):
                check("adjacent log",
                      1+2*F(l+r+2, b) <= (1+t)**2*(1+2*F(r+2, b)))
        check("origin", F(2, b) <= F(4, b))
    for c, z in product(range(1, 13), (F(0), F(1, 19), F(3, 2), F(22))):
        check("log dilation", (1+z)**c >= 1+c*z)


def shifted_pieces():
    # Matrix of a banded one-link multiplier. The vectors use the
    # untruncated outputs and every input up to the stated finite length.
    for length, r in product((2, 7, 13), range(1, 6)):
        x = [(-1)**l*(l+1) for l in range(length)]
        for a in (1, 3, 9):
            h = [l*(l+3) for l in range(length+r)]
            # Test both (4) identities on model spectral data h and h^2.
            for u in (h, [z*z for z in h]):
                full = [0]*(length+r)
                for d in range(-r, r+1):
                    piece = [0]*(length+r)
                    diag = 0
                    for l in range(length):
                        j = l+d
                        if j >= 0:
                            coeff = ((j+1)*a - 2*l) % 7-3
                            val = (u[j]-u[l])*x[l]*coeff
                            piece[j] += val
                            full[j] += val
                            diag += val*val
                    check("shift orthogonality", sum(z*z for z in piece) == diag)
                for j, result in enumerate(full):
                    expected = sum((u[j]-u[l])*x[l]*(((j+1)*a-2*l) % 7-3)
                                   for l in range(length) if abs(j-l) <= r)
                    check("commutator", result == expected)


def periodic_links():
    for n in (3, 4, 9, 36):
        # Include winds, repeated edges and negative traversal.
        for steps in ([1]*n+[-1, 2, 2, -3], [2, -3, -2, 3, 1, 1, -1],
                      [-2]*(2*n+1)+[3, 2, -3]):
            p = [0, 0, 0]
            links = set()
            for j in steps:
                axis = abs(j)-1
                if j < 0:
                    p[axis] = (p[axis]-1) % n
                links.add((*p, axis))
                if j > 0:
                    p[axis] = (p[axis]+1) % n
            # A whole translation is a product of three coordinate cycles.
            for link in links:
                for d in link[:3]:
                    check("torus translation",
                          sorted((y+d) % n for y in range(n)) == list(range(n)))
            if n <= 9:
                weights = [i % 11-5 for i in range(n**3)]
                q = Counter()
                for k, y in enumerate(product(range(n), repeat=3)):
                    for link in links:
                        edge = tuple((v+d) % n for v, d in zip(y, link))+(link[-1],)
                        q[edge] += weights[k]
                check("link column", sum(t*t for t in q.values())
                      <= len(links)**2*sum(t*t for t in weights))


def allocation():
    # E=sum of squares. Rescale exactly by c^2=sE>1 at a square budget.
    for p in product(range(4), repeat=3):
        e = sum(x*x for x in p)
        if not e:
            continue
        for c in (1, 2, 3, 7):
            s = F(c*c, e)
            check("budget", sum(F(z*z, c*c) for z in p)*s == 1)
            for a, z in zip((4, -7, 11), p):
                check("log allocation", (1+F(z, c))**c >= 1+z)
                check("max profile", a*a*F(z*z, c*c) <= 121*F(z*z, c*c))
            for t in (s, s/10, s/1000):
                # Also 1+2tE <= exp(2tE) gives an integrable majorant.
                check("integral bound", s*e/(1+2*t*e) <= s/(2*t))


def odd(site, state, adjoint):
    # One Jordan-Wigner row times a local two-state link matrix.
    occupation, links = state
    bit = 1 << site
    sign = (-1)**((occupation & (bit-1)).bit_count())
    occupied = bool(occupation & bit)
    create, destroy = (3+site, -2-site)
    if adjoint:
        create, destroy = destroy, create
    # [diag(0, 2+site), [[0,1],[3,0]]] or its transpose.
    high = bool(links & bit)
    h = (-1 if high else 3) if not adjoint else (3 if high else -1)
    return (occupation ^ bit, links ^ bit), sign*(destroy if occupied else create)*(2+site)*h


def car():
    for i, j in product(range(3), repeat=2):
        for x in product(range(8), repeat=2):
            y, a = odd(i, x, False)
            z, b = odd(i, y, True)
            check("adjoint", z == x and a == b)
            if i == j:
                continue
            for adj in (False, True):
                y, a = odd(i, x, False)
                z, b = odd(j, y, adj)
                w, c = odd(j, x, adj)
                v, d = odd(i, w, False)
                check("odd disjoint", z == v and a*b+c*d == 0)


def reentry():
    for size in range(1, 7):
        for factors in product((0, F(1, 3), 2), repeat=size):
            total, norm, form, error = 1, 5, 7, 0
            for j, a in enumerate(factors, 1):
                # Upper bounds at an additional factor. Unit form cost.
                form = a*(form+norm)
                error = a*error+j*a*total
                norm *= a
                total *= a
            check("word form", form == total*(7+size*5))
            check("word commutator", error == total*F(size*(size+1), 2))


if __name__ == "__main__":
    shift_costs()
    shifted_pieces()
    periodic_links()
    allocation()
    car()
    reentry()
    print(dict(tests))
    print("Wilson kinetic operator:", sum(tests.values()), "exact checks passed")

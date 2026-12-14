"""Exact finite tests for calibrated positive samples on the unit disk."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

counts = Counter()


def check(name, value):
    if not value:
        raise ArithmeticError(name)
    counts[name] += 1


def mul(z, w):
    x, y = z
    a, b = w
    return (x*a-y*b, x*b+y*a)


def norm(z):
    return sum(t*t for t in z)


def coeffs():
    # Split one unit of sum (2d-1) a_d, d>=1, across three degrees.
    for i in range(6):
        for j in range(6-i):
            yield (F(i, 5), F(j, 15), F(5-i-j, 25))


def disk():
    for a in coeffs():
        check("mean degree", 2*sum((j+1)*t for j, t in enumerate(a)) == 1+sum(a))
        for i, j in product(range(-10, 11), repeat=2):
            if i*i+j*j > 100:
                continue
            w = (F(i, 10), F(j, 10))
            z = (1, 0)
            h = (1, 0)
            for t in a:
                z = mul(z, w)
                h = (h[0]+t*z[0], h[1]+t*z[1])
            check("pole", 9*norm(h) >= 4*norm((1+a[0]*w[0], a[0]*w[1])))
            check("boundary", 9*norm(h) >= norm((1+w[0], w[1])))
            if not norm(h):
                check("removable", a[0] == 1 and w == (-1, 0))


def rules(nodes):
    lagrange, rational = [], []
    for t in nodes:
        rest = [s for s in nodes if s != t]
        lagrange.append(prod(-s/(t-s) for s in rest))
        b = -prod(-s for s in nodes)*(1-t*t)/t
        b *= prod((1-s*t)/(t-s) for s in rest)
        rational.append(b)
        check("weight", b == lagrange[-1]*(1-t*t)*prod(1-t*s for s in rest))
        check("stability", abs(b) <= abs(lagrange[-1]))
    return lagrange, rational


def residue():
    for n in range(1, 11):
        for nodes in ([F(n+j, 16*n) for j in range(n)],
                      [F((j+1)**2, 4*n*n) for j in range(n)]):
            l, b = rules(nodes)
            b0 = prod(-s for s in nodes)
            check("coefficient sum", sum(abs(v) for v in l) <= 2**(3*n-2))
            for k in range(2*n+2):
                p = sum(w*t**k for w, t in zip(l, nodes))
                q = sum(w*t**k for w, t in zip(b, nodes))
                if k < n:
                    check("polynomial", p == int(k == 0))
                check("unit ball", abs(q-int(k == 0)) <= abs(b0))
            # Independent rational reproduction = model-space cardinality.
            for s in nodes:
                check("residue", sum(w/(1-s*t) for w, t in zip(b, nodes)) == 1)
            for a in coeffs():
                def value(x, j):
                    return (1+x**j)/(1+sum(v*x**(j*(k+1)) for k, v in enumerate(a)))

                for j in (1, 2):
                    error = 1-sum(w*value(t, j) for w, t in zip(b, nodes))
                    check("normalized ratio", abs(error) <= 3*abs(b0))
            for i in range(-6, 7):
                x, y = F(36-i*i, 36+i*i), F(12*i, 36+i*i)
                for t in nodes:
                    check("unit circle", norm((x-t, y)) == norm((1-t*x, -t*y)))


def extrema():
    # Products at Chebyshev extrema from (X^2-1) U_(n-2)(X).
    for n in range(2, 61):
        for a, upper, base in ((F(1, 16), F(1, 8), F(3, 32)),
                               (F(1, 256), F(1, 64), F(5, 512)),
                               (F(1, 4*n*n), F(1, 4), F(5, 32))):
            mid, width = (a+upper)/2, (upper-a)/2
            t = mid/width
            u, v = 0, 1
            for _ in range(n-2):
                u, v = v, 2*t*v-u
            mass_product = width**n*(t*t-1)*v/(2**(n-2))
            check("Chebyshev product", 0 < mass_product <= mid**n <= base**n)
            c, d = 1, t
            for _ in range(n-2):
                c, d = d, 2*t*d-c
            if upper == F(1, 64):
                check("weight bound", d == (3**(n-1)+F(1, 3**(n-1)))/2)
            if upper == F(1, 4):
                # cosh(2)<4 by its series.
                check("moving weight", d < 4)


def matrix_product(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def contacts():
    # D = [[v,w],[-w,v]] tensored with the two-component charge identity.
    # v^2+w^2=v. Check both adjoint chirality signs including the kernel.
    for mass, b, j in product((F(1, 4), F(1, 19), F(1, 200)), (3, 9, 27), range(11)):
        v, w = F(j*j, 1+j*j), F(j, 1+j*j)
        noise = F(b-1, 2*b)

        def cov(m):
            x, y = v+m*(1-v), (1-m)*w
            inv = [[x/(x*x+y*y), -y/(x*x+y*y)], [y/(x*x+y*y), x/(x*x+y*y)]]
            check("inverse", matrix_product(inv, [[x, y], [-y, x]]) == [[1, 0], [0, 1]])
            return [[noise*(i == k)+inv[i][k]/b for k in range(2)] for i in range(2)]

        g, h = cov(mass), cov(-mass)
        diag = 2*(noise+F(1, b))/(1-mass)
        ratio = (1+mass)/(1-mass)
        for i, k in product(range(2), repeat=2):
            check("reflected row", h[i][k] == diag*(i == k)-ratio*(-1)**(i+k)*g[i][k])
        # Paired four-coordinate Pfaffian with all subset signs.
        def det(a):
            return a[0][0]*a[1][1]-a[0][1]*a[1][0]

        check("whole contact", det(h) == diag**2-diag*ratio*(g[0][0]+g[1][1])+ratio**2*det(g))


if __name__ == "__main__":
    disk()
    residue()
    extrema()
    contacts()
    print(dict(counts))
    print("Overlap calibrated samples:", sum(counts.values()), "exact checks passed")

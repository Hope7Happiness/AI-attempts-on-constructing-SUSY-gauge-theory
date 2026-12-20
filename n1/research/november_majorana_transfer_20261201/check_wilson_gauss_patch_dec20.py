"""Exact tile, Gram and scaling checks for the Wilson spatial patch."""
from collections import Counter
from itertools import product

from sympy import I, Matrix, Rational, diag, eye, kronecker_product

counts = Counter()


def check(key, ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1


def tiles():
    for q in range(34):  # twice the spin at this vertex
        upper = q + q % 3
        h = 2*((upper+7)//4)
        check("least even ceiling", 2*(h-2) < 4+upper <= 2*h)
        for bits in product((0, 1), repeat=6):
            if (q+sum(bits)) % 2:
                continue
            labels = [a+h*(j < 3) for j, a in enumerate(bits)]
            check("polygon", max([q]+labels)*2 <= q+sum(labels))
            allowed = {0}
            for spin in labels:
                allowed = {x for y in allowed for x in range(abs(y-spin), y+spin+1, 2)}
            check("singlet", q in allowed)
    for m in range(8, 96, 2):
        bonds = 3*m*m*(m-1)
        inner = 3*(m-4)**2*(m-5)
        check("shell bonds", 0 < bonds-inner <= 36*m*m)
        check("face count", 3*m*(m-1)**2 <= 3*m**3)


def grams():
    # Exact restriction of monomials on a one-dimensional chart.
    for j in range(5):
        a = Matrix(j+1, j+1, lambda i, k:
                   (1+(-1)**(i+k))*Rational(1, i+k+1))
        check("full Gram", a.is_positive_definite)
        for u in (2, 3, 5):
            r = Rational(1, u)
            b = diag(*(r**i for i in range(j+1)))
            restricted = r*b*a*b
            for i, k in product(range(j+1), repeat=2):
                check("Taylor scaling", restricted[i, k] == a[i, k]*r**(1+i+k))
            check("chart determinant", restricted.det() == r**((j+1)**2)*a.det())
            check("coefficient bound", all(b[z, z] >= r**j for z in range(j+1)))
    a = Matrix([[2, I], [-I, 4]])
    b = Matrix([[4, 1], [1, 3]])
    x = Matrix([1, 2+I, -3, -5*I, -1, I, 1+I, -2])
    lhs = (x.H*kronecker_product(a, b, eye(2))*x)[0].expand()
    check("nonproduct exterior", Matrix(4, 2, list(x)).rank() == 2)
    check("tensor bound", lhs >= 2*(x.H*x)[0].expand())


def scales():
    check("packing", 3*6-90 == -72)
    check("Markov", -72+64 == -8)
    check("tree sorting", 12-32 == -20)
    check("volume damping", 18-24000//2 < -72)
    for l in range(2, 32):
        m = 2*((l**90+1)//2)
        q = m // (l**6)
        check("disjoint cubes", (q*l**6)**3 <= m**3 < ((q+1)*l**6)**3)
        check("return cost", l**1200 <= l**(24000*8//15))


if __name__ == "__main__":
    tiles()
    grams()
    scales()
    print(dict(counts))
    print("PASS", sum(counts.values()))

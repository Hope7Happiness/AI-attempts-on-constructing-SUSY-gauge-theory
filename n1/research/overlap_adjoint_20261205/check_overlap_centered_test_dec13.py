"""Finite exact tests of the centered fourth response for all readings."""
from fractions import Fraction as F
from itertools import product

count = 0


def check(value):
    global count
    if not value:
        raise AssertionError(count)
    count += 1


def atoms():
    readings = list(product((-1, 1), repeat=3))
    nodes = (-1, 0, 1)
    for w in [(1, 1, 1), (1, 3, 4), (0, 3, 2)]:
        for a, b in product(product(range(4), repeat=3), repeat=2):
            z = sum(i*j for i, j in zip(w, a))
            u = sum(i*j for i, j in zip(w, b))
            L = tuple(weight*(z*k-u*j) for weight, j, k in zip(w, a, b))
            T = sum(map(abs, L))
            wedge = sum(w[i]*w[j]*abs(a[i]*b[j]-a[j]*b[i])
                        for i, j in product(range(3), repeat=2))
            check(sum(L) == 0)
            check(T <= wedge <= 2*T)
            check(max(abs(sum(i*j for i, j in zip(L, f))) for f in readings) == T)
            moments = [sum(i*x**j for i, x in zip(L, nodes)) for j in range(3)]
            check(3*max(map(abs, moments)) >= T)
            if z*u:
                f = [int(i > 0)-int(i < 0) for i in L]
                h0 = F(sum(i*j*k for i, j, k in zip(w, a, f)), z)
                h1 = F(sum(i*j*k for i, j, k in zip(w, b, f)), u)
                check(F(u*u, z)*(h1-h0)**2 == F(T*T, z**3))
            else:
                check(T == 0)


def powers():
    # Two atoms with masses p0=(x^a,x^a), p2=(1,1+x^b).
    # The uncentered pole has exponent -a, the centered one 2b-a.
    for a, b, n in product(range(1, 8), range(8), range(1, 21)):
        x = F(1, n)
        z, u = 2*x**a, 2+x**b
        T = 2*x**(a+b)
        check(T**2/z**3 == x**(2*b-a)/2)
        check(u*u/z >= 2*x**(-a))
        check(u*u/z*(F(2, u)-1)**2 == T**2/z**3)
        # Equal conditional laws with a divergent uncentered quotient.
        check(F(2, z) >= 1 and F(x**a, z) == F(1, 2))
    for a, b, j in product(range(1, 25), range(25), range(1, 9)):
        gamma = F(1, j)
        eps = 1/(6+4*gamma)
        check(2*(2+gamma)-(3+2*gamma)*(1+eps) == F(1, 2))
        check((2+gamma)*b-(3+2*gamma)*a ==
              (2*b-3*a)*(1+gamma/2)-a*gamma/2)


if __name__ == "__main__":
    atoms()
    powers()
    print("Overlap centered test:", count, "exact assertions passed")

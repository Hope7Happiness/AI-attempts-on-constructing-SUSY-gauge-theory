"""Exact checks on finite log-series coefficients and conditional variance."""
from fractions import Fraction as F
from itertools import product
from random import Random

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def multiply(left, right):
    out = {}
    for (i, j), x in left.items():
        for (k, l), y in right.items():
            key = (i+k, j+l)
            out[key] = out.get(key, 0)+x*y
    return out


def integrals():
    # Test each coefficient in log(1+qP) against direct monomial integrals.
    P = {(1, 1): 2, (0, 2): 3, (4, 0): 5, (2, 2): 7, (1, 5): 1}
    power = {(0, 0): 1}
    for k in range(1, 10):
        power = multiply(power, P)
        f = {key: F((-1)**(k+1)*val, k) for key, val in power.items()}
        check(sum(c*j/F(i+j) for (i, j), c in f.items()) ==
              sum(f.values())-sum(c*i/F(i+j) for (i, j), c in f.items()))
        for T in (F(1, 81), F(2, 3), F(1)):
            A = B = A_edge = B_edge = F()
            for (i, j), c in f.items():
                # Integrate first in s for B and first in t for A.
                def moment(n):
                    return (1-T**n)/n

                if i*j:
                    B += c*j*j*(moment(j)-moment(i+j))/i
                    A += c*i*i*(moment(i+j)-T**j*moment(i))/j
                    A_edge += c*i*(moment(j)-moment(i+j))
                    B_edge += c*j*(moment(i+j)-T**j*moment(i))
                elif i:
                    # Coefficients in 1, log(1/T) for the pure s power.
                    check((i*i*F(1, i), -i*i*F(1, i)*moment(i))
                          == (i, -i*moment(i)))
                else:
                    check((j*j*F(1, j)*moment(j), -j*T**j)
                          == (j*moment(j), -j*T**j))
            check(A == A_edge and B == B_edge)


def split():
    rng = Random(3204)
    for _ in range(512):
        # Independent occupations with either cross sign and private pairs.
        weights = [rng.randrange(1, 24) for _ in range(5)]
        Z = sum(weights)
        ma = mb = ga = gb = gap = va = vb = v = F()
        for m in weights:
            a, b = F(rng.randrange(20), 3), F(rng.randrange(30), 7)
            w = F(m, Z)
            ma += w*a
            mb += w*b
            ga += w*a*a
            gb += w*b*b
            gap += w*a*b
            p, q = (F(rng.randrange(12), 11) for _ in range(2))
            u = p*(1-p)+q*(1-q)
            v += w*u
            va += w*(u+rng.randrange(7))
            vb += w*(u+rng.randrange(5))
        ga -= ma**2
        gb -= mb**2
        g = gap-ma*mb
        check(ga*gb >= g*g)
        check(v*v <= va*vb)
        check((v+abs(g))**2 <= (va+ga)*(vb+gb))


def depth():
    for R in (2, 8, 6291456):
        lam = F(1, 4*R)
        check(R*lam/(1-lam) == F(R, 4*R-1))
        for n in range(1, 18):
            alpha, L = F(n, 17), F(17+n, 7)
            deep = alpha**2*L/(16*R)
            k = 16*R/alpha**2
            check(R*deep*L == R*L**2/k == (alpha*L/4)**2)
            weights = [F(i, 18) for i in range(18)]
            means = [F(i*i*n, 5) for i in range(18)]
            check(k*sum(w for w, a in zip(weights, means) if a >= k)
                  <= sum(w*a for w, a in zip(weights, means)))


if __name__ == "__main__":
    integrals()
    split()
    depth()
    print("Overlap full triangle:", count, "exact assertions")

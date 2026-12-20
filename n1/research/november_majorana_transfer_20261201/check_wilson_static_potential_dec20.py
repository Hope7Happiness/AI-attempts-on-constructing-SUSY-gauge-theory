"""Exact checks of the parity-changing Wilson comparisons."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from sympy import I, LeviCivita, Matrix, Rational, eye, zeros, sqrt, kronecker_product

counts = Counter()


def check(tag, condition):
    if not condition:
        raise AssertionError(tag)
    counts[tag] += 1


def cas(k):
    return F(k*(k+2), 4)


def spin(k):
    up = zeros(k+1)
    for n in range(k):
        up[n, n+1] = sqrt((n+1)*(k-n))
    return ((up+up.T)/2, (up-up.T)/(2*I), (up*up.T-up.T*up)/2)


def insertion():
    moving = [Matrix(3, 3, lambda i, j: -I*LeviCivita(t, i, j)) for t in range(3)]
    for k in range(1, 12):
        j = spin(k)
        a = Matrix.vstack(*j)
        c = Rational(k*(k+2), 4)
        check("static isometry", a.H*a == c*eye(k+1))
        for s, m in zip(j, moving):
            lift = kronecker_product(m, eye(k+1))
            check("adjoint compression", a.H*lift*a == s)
            check("equivariance", (lift+kronecker_product(eye(3), s))*a == a*s)
    j = spin(1)
    a = Matrix([0, 1, -1, 0])/sqrt(2)
    for s in j:
        check("singlet compression", a.H*kronecker_product(eye(2), s)*a == zeros(1))
    dot = sum((kronecker_product(s, s) for s in j), zeros(4))
    check("singlet and triplet", dot == eye(4)/4-a*a.H)


def center():
    for signs in product((-1, 1), repeat=5):
        for path in [(0, 1, 3), (0, 4, 2, 3), (0, 1, 4, 0, 1, 3), (0, 1, 2, 4, 0)]:
            q = 1
            for x, y in zip(path, path[1:]):
                q *= signs[x]*signs[y]
            check("end signs", q == signs[path[0]]*signs[path[-1]])
            check("current parity", q*q == 1)


def estimates():
    for b in range(26):
        for i in range(1, 16):
            h = F(1, i*(b+1)*(b+2)*4)
            # exp(u) <= 1/(1-u) for 0 <= u < 1.
            r = 1/(1-h*(b+1))
            check("shifted positivity", (1-r)/h+(b+2) >= 0)
            for w in range(8):
                for d in range(-3, 4):
                    n = 1/h**2
                    u = 1+F(w, 8)
                    q = (u-h*d)/((1-1/n)*u+(2+w)/n)
                    check("arithmetic norm", abs((q-1)/h+d/u) <= 36*h)


def potentials():
    # Test the Laplacian with its constant mode removed on the 4^3 torus.
    phases = (1, I, -1, -I)
    sites = list(product(range(4), repeat=3))
    resistance = {}
    for u in sites:
        v = 0
        for k in sites[1:]:
            phase = phases[sum(i*j for i, j in zip(k, u)) % 4]
            norm = sum(2-2*phases[j].as_real_imag()[0] if j % 2
                       else 2-2*phases[j] for j in k)
            v += Rational(2-phase-phase.conjugate(), norm)
        resistance[u] = F(v/len(sites))
    def r(x, y):
        return resistance[tuple((i-j) % 4 for i, j in zip(x, y))]
    def neighbors(x):
        for i, d in product(range(3), (1, -1)):
            yield tuple((j+d*(i == k)) % 4 for k, j in enumerate(x))
    x = (0, 0, 0)
    for v in sites:
        expected = 2*int(v == x)-F(2, len(sites))
        check("background subtraction", sum(r(x, w)-r(x, v) for w in neighbors(v)) == expected)
        if x == v:
            continue
        d = r(x, v)
        check("singlet creation", -2*cas(1)*d == -3*d/2)
        check("one adjoint split", -2*cas(1)*d+cas(2)*d == d/2)
        for i in range(21):
            a = F(1, 4)-F(i, 20)
            val = -(cas(1)-a)*d/2
            check("fusion current", -2*cas(1)*d-4*val == -2*a*d >= -d/2)
        for k in (1, 2, 3, 4):
            val = -cas(k)*d/2
            for j in range(1, k+1):
                cost = 2*cas(j)*d+4*F(j, k)*val
                check("arbitrary symmetric split", cost == j*(j-k)*d/2)
    for lambdas in product([F(i, 3) for i in range(1, 7)], repeat=3):
        check("extreme harmonic", (sum(x+1/x for x in lambdas) == 6)
              == all(x == 1 for x in lambdas))


if __name__ == "__main__":
    insertion()
    center()
    estimates()
    potentials()
    print(dict(counts))
    print("PASS", sum(counts.values()))

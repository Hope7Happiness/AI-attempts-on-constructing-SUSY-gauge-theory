"""Exact power differences, SU(2) order, and spectral weights of rectangles."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from sympy import Matrix, eye, I, Rational as R, kronecker_product as kron

counts = Counter()


def check(key, ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1


def powers():
    for d in [*range(21), 34, 77, 128]:
        for n, m in product(range(17), range(1, 9)):
            r = Q(n, m)
            t = max(1, r)
            k = 1-r**d
            check("power", abs(k) <= d*t**d*abs(1-r))
            check("Taylor", 0 <= -k-d*(r-1) <= d*d*t**d*(r-1)**2)
            for a, b in [(Q(-2, 3), Q(1, 5)), (Q(0), Q(3)), (Q(5), Q(-2))]:
                p = a+b
                val = k*(p*p-b*b)-d*(1-r)*a*a
                check("trial replacement", abs(val) <=
                      t**d*(d*d*(1-r)**2*a*a+2*d*abs(1-r)*abs(a*b)))


def endpoints():
    for n in range(1, 100):
        rho = Q(n, 101)
        u = (1-rho)**2/rho
        D = 1/rho-rho
        check("root", D*D == u*(u+4) and (2+u-D)/2 == rho)
        check("one face", (1-rho)/D == (1-u/D)/2)
        for d in (0, 1, 2, 4, 7, 19, 100):
            # Independent geometric expansion of the transfer moments.
            poly = sum((d-1-k)*rho**k for k in range(max(0, d-1)))
            one = 2*(1-u/D)
            check("endpoint", d*one-4*u*rho*poly/D == 4*(1-rho**d)/D)
            check("decay", 0 <= 1-rho**d <= min(d*(1-rho), 1))
    for vals in product(range(5), repeat=4):
        if sum(vals):
            check("permutation", sum(Q(sum(vals)-a, sum(vals)) for a in vals)/4 == Q(3, 4))
    for s in range(20):
        c = Q(s*(s+2), 4)
        check("finite and long", 2*c/3+4*(2*c/3)/8 == c)
    check("fundamental", Q(2, 3)*Q(3, 4) == Q(1, 2))


def order():
    sigmas = [Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), Matrix.diag(1, -1)]
    singlet = Matrix([0, 1, -1, 0])
    mats = [R(3, 5)*eye(2)-R(4, 5)*I*s for s in sigmas]
    for u, v, w in product(mats, repeat=3):
        detour = (u.H*v.H*u).expand()
        outgoing = (detour*w.H).H.expand()
        transported = (u.H*v*u).expand()
        check("return order", outgoing == (w*transported).expand())
        check("normalized character", (singlet.H*kron(outgoing, v)*singlet)[0].expand()/2 ==
              (v.H*outgoing).trace().expand()/2)
        linear = -R(4, 5)*I*u.H*sigmas[mats.index(v)]*u
        check("loop difference", (outgoing-w-w*linear+R(2, 5)*w).expand() == Matrix.zeros(2))


def rates():
    a, delta = Q(1, 24000), Q(3, 500)
    check("signed", 2*a < delta and a < delta/2)
    check("nonnegative", delta/2 == Q(3, 1000))
    check("log error", 1-delta > 0)
    check("near band", 0 < 2*a < Q(1, 250))
    check("endpoint error", Q(1, 2)-delta > 0)


if __name__ == "__main__":
    powers()
    endpoints()
    order()
    rates()
    print(dict(counts))
    print("PASS", sum(counts.values()))

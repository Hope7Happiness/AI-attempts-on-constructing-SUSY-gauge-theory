"""Exact finite algebra and a separate floating-point depth stress test."""
from fractions import Fraction as F
from itertools import product
from math import comb, exp, factorial, log, prod


def finite():
    derivatives = 0
    for k in range(1, 401):
        x = F(1, k)
        dx = -12*x*x*(1+4*x)
        assert (1+8*x)*dx == (-12*x-96*x*x)*x*(1+4*x)
        u = 1/x
        assert -dx*u**2*u/(u+4) == 12
        assert (1+8*x)/(1+4*x) <= 2
        derivatives += 1

    quartets = 0
    for N, r, i in product((32, 96, 288, 864), range(1, 20), range(65)):
        d, a, v = F(1, N), F(r, 20), F(i, 64)
        w = 1-v
        z2 = a*(1-a)
        h = d*d*w
        qfactor = (v+a*h)*(v+(1-a)*h)/(v+h)
        assert qfactor == v+z2*h*h/(v+h)
        assert v <= qfactor <= v+z2*h
        H = z2*d**4/(v+h)**2
        if not v:
            assert qfactor == z2*d*d and H == z2
        else:
            q = qfactor/v-1
            ell = z2*d*d*w/v*(h/(v+h))**2
            assert ell == q*h/(v+h) <= q
            if v <= F(1, 2):
                assert H <= 4*min(1, q)
            else:
                assert H <= 4*z2*d**4
            for y in (F(1, 2), F(1, 16)):
                # log(1+q)-log(1+yq) >= (1-y)q/(1+q)
                assert (1-y)*q/(1+q) >= min(1, q)/4
        quartets += 1

    counts = 0
    for k, l in product(range(25), repeat=2):
        s = sum(comb(k, p)*comb(l, p)*factorial(p)
                for p in range(min(k, l)+1))
        assert s <= 2**(k+l)*factorial(min(k, l))
        counts += 1

    # Saturated components vanish at zero, but must enter the integrated
    # mass quotient. Check all truncations independently of the full sum.
    cases = 0
    d = F(1, 32)
    for spec in product((F(0), d*d/4, 4*d*d, F(1, 3), F(1)), repeat=4):
        def coefficients(cut):
            poly = [F(1)]
            for v in spec:
                w = 1-v
                f = d**4*w*w/(v+d*d*w) if v <= cut else 0
                poly = [v*a+f*b for a, b in zip(poly+[0], [0]+poly)]
            return poly
        full = coefficients(1)
        low = coefficients(d*d)
        high = prod(1+d**4*(1-v)**2/(4*v*(v+d*d*(1-v)))
                    for v in spec if v > d*d)
        f = t = F(0)
        for j, (a, b) in enumerate(zip(full, low)):
            f += a/4**j
            t += b/4**j
            assert t <= f <= t*high
            cases += 1
        assert f == t*high and full[spec.count(0)] > 0
    print("Exact tests by family", derivatives, quartets, counts, cases)


def stress():
    # 3^J need not be constructed. Work in the integrated coordinate.
    h = log(3)
    def G(u):
        return u-4*log(u+4)
    def flow(u):
        return (u+4)/u**2

    for sign in (-1, 0, 1):
        u0 = u = 16.
        response = 1.
        total = 0.
        for j in range(1, 10001):
            target = G(u)+12*h+sign*17/u**2
            v = u+12*h
            for _ in range(5):
                v -= (G(v)-target)*(v+4)/v
            assert abs(G(v)-target) < 2e-10
            assert u0+6*h*j <= v <= u0+36*h*j
            response *= flow(v)/flow(u)*exp(sign*3/u**2)
            assert abs(log(response*flow(u0)/flow(v))) <= 3*(u0**-2+1/(6*h*u0))
            assert abs(G(v)-G(u0)-12*h*j) <= 17*(u0**-2+1/(6*h*u0))
            total += response**2
            u = v
        print(f"Float64 sign={sign:2d} J={j} J*Z={j*response:.9f} "
              f"sum_Z_squared={total:.9f} "
              f"Z_squared_log_N={response**2*(log(32)+j*h):.9f}")


if __name__ == "__main__":
    finite()
    stress()

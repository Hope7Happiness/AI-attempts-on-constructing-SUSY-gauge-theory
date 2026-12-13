"""Exact checks of the Wilson reference and the centered discrepancy."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial

count = 0


def check(test):
    global count
    if not test:
        raise AssertionError(count)
    count += 1


def sheets():
    for n in range(12, 61, 3):
        for j in range(1, 16):
            r = F(j, 16)
            t = n//3

            def f(k, v):
                return v**k/(1+v**n)

            sh = (1/r-r)/2
            for sign in (-1, 1):
                def pair(k):
                    return f(k, r)+sign*f(k, 1/r)
                check(pair(n-t) == sign*pair(t))
                check(pair(t) == (r**t+sign*r**(n-t))/(1+r**n))
                check((pair(t-1)-pair(t+1))/2 == sh*(f(t, r)-sign*f(t, 1/r)))
                check(pair(t) > 0)
    for p, w, v, y, z in product(range(1, 5), repeat=5):
        # Unscaled Gram numerators on the two output halves.
        # p, w denote E, B, and v, y, z denote s_f, s_g, A_f.
        for magnetic in (0, 1):
            direct = [p*(v+i*z)+magnetic*w*(v-i*z)+(1+magnetic)*w*y
                      for i in (1, -1)]
            adjoint = direct[::-1]
            check(sum(adjoint) == sum(direct) ==
                  2*((p+magnetic*w)*v+(1+magnetic)*w*y))
            check(adjoint[0]-adjoint[1] == direct[1]-direct[0]
                  == 2*(magnetic*w-p)*z)


def clovers():
    for h in product([F(i, 2) for i in range(9)], repeat=3):
        h2 = sum(h)
        r = [1-x/4 for x in h]
        sine = sum(x*y for x, y in zip(h, r))
        electric = (1+h2/4)*sum((h2-x)*y for x, y in zip(h, r))
        magnetic = sum(r[i]*r[j]*(h[i]+h[j]) for i, j in combinations(range(3), 2))
        check(electric-magnetic ==
              sum(r[i]*h[j]*(h2+h[j])/4 for i, j in product(range(3), repeat=2)
                  if i != j))
        check(0 <= electric-magnetic <= h2**2)
        for mu in (-809, -808, -1, 0, 1, 32):
            m = F(mu, 96**4)
            b = 1+m+h2/2
            check(b*b-1-sine == 2*m+m*m+m*h2+(h2*h2+sum(x*x for x in h))/4)
            check((b-1)**2+sine == b*b+1+sine-2*b)
    check((1+3*F(1, 5))/8 == F(1, 5))


def enclosure():
    def term(s, j):
        return F(1, (3*j+1)**s)+F(1, (3*j+2)**s)

    def partial(s, n):
        return sum((-1)**j*term(s, j) for j in range(n))

    for s, j in product((4, 8), range(202)):
        check(0 < term(s, j+1) < term(s, j))
    k = F(factorial(7), 5*factorial(3))*F(3, 2)**4
    check(k == F(1701, 2))
    lo = k*partial(8, 200)/partial(4, 201)
    hi = k*partial(8, 201)/partial(4, 200)
    check(-809 < -hi < -lo < 0)
    check(F("807.36073040") < lo < hi < F("807.36073043"))
    for a, d, e, mu in product(range(1, 6), range(1, 6), range(1, 6),
                                (-809, -808, 0, 1)):
        c2, u2, v2, v1 = 12*a, 24*d, 12*d, -6*(mu*a+F(e, 5))
        check(F(-u2*v1, c2*v2) == mu+F(e, 5*a))
        check(c2*v2 == 144*a*d)


def centered():
    for w1, w2, w3 in product(range(1, 6), repeat=3):
        weights = [w1, w2, w3]
        # Two equal sheets at each of three distances. Each successive
        # half-line has unnormalized integrated kernel 6*(q^i-q^(i+1)).
        for q in (F(1, 2), F(2, 3), F(3, 7)):
            def integral(z):
                return 6*sum((q**i-(q**(i+1) if i < 3 else 0))
                             * (abs(sum(weights[:i])-z)+abs(sum(weights[:i])+z))
                             for i in range(4))

            zero = integral(0)
            check(zero == 12*sum(x*q**j for j, x in enumerate(weights, 1)))
            for k in range(-8, 9):
                check(integral(F(k, 2)) >= zero)
    check(6*2*12*factorial(3)*3**4 == 69984)
    check(6*2*6*factorial(3)*3**4 == 34992)
    check(F(24, 4*2**4*2*8) == F(3, 128))
    check(3*F(1, 5*7) == F(3, 35))
    for i, j in product(range(1, 30), range(31)):
        d, c = F(1, 1024), F(1, 384)
        x = F(1, i)
        m = -d*x*j/30
        check((1+m)*(1+m+c*x) >= 1+(c-2*d)*x-d*c*x*x > 1)


if __name__ == "__main__":
    sheets()
    clovers()
    enclosure()
    centered()
    print("Wilson thermal discrepancy:", count, "exact assertions")

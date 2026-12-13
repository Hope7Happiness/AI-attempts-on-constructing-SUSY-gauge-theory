"""Exact quartet probabilities, integer interpolation and mass circles."""
from itertools import combinations_with_replacement, product
from fractions import Fraction as Q
from math import prod
import sympy as s

count = 0


def check(ok):
    global count
    assert ok
    count += 1


def poly(slots):
    c = [1]
    for a, b in slots:
        c = [a*x+b*y for x, y in zip(c+[0], [0]+c)]
    return c


for v in combinations_with_replacement(range(7), 6):
    p = poly([(x, 6-x) for x in v])
    for t in [Q(1, 9), Q(1, 2), Q(3, 2)]:
        r = [t*(6-x)/(x+t*(6-x)) for x in v]
        norm = prod(x+t*(6-x) for x in v)
        law = poly([(1-x, x) for x in r])
        check(law == [p[i]*t**i/norm for i in range(7)])
        check(sum(law) == 1)
        mean = sum(r)
        check(mean == sum(i*x for i, x in enumerate(law)))
        check(sum(x*(1-x) for x in r) ==
              sum((i-mean)**2*x for i, x in enumerate(law)))
        check(next(i for i, x in enumerate(law) if x) == v.count(0))
        for i in range(1, 6):
            check(law[i]**2 >= law[i-1]*law[i+1])
    if min(v) > 0:
        d = sum(x < 6 for x in v)
        for j in range(d+1):
            # Ordered distinct marks on the interior, each odds at least 1/5.
            check(5**j*p[j] >= p[0])


# Prescribe the final Bernoulli probability to make the mean integral.
for slots in combinations_with_replacement(range(8), 7):
    slots = slots+((-sum(slots)) % 7,)
    k = sum(slots)//7
    law = poly([(7-x, x) for x in slots])
    n = len(slots)
    check(sum((i-k)*x for i, x in enumerate(law)) == 0)
    check(4*n*n*law[k] >= sum(law))
    check(law[k] >= min(max(law[:k], default=0), max(law[k+1:], default=0)))


def norm2(z):
    return s.expand(z*z.conjugate())


# The conjugate eigenvalues of the real-link operator, continued by
# reciprocal (not adjoint) radial multipliers on the two eigenvalues.
for h, alpha, beta, m in product([s.Rational(1, 500), s.Rational(1, 100)],
                                  [s.Rational(1, 3), 1, 2, 5],
                                  [0, s.Rational(1, 4), 1, 3], [s.Rational(1, 20),
                                                              s.Rational(1, 3), s.Rational(1, 2)]):
    phase = s.cancel((1+s.I*alpha)/(1-s.I*alpha))
    w = s.cancel(m*(1+s.I*beta)/(1-s.I*beta))
    y = s.im(w)
    z = s.expand((1+phase)/2)
    v = norm2(z)
    base = v+m*m*(1-v)
    t = 1+h
    dets = []
    for a, b in [(phase, t), (phase.conjugate(), 1/t)]:
        D = s.expand((1+a)/2)
        Dp = s.expand((1+a*b)/2)
        Dn = s.expand((1+a/b)/2)
        T0 = norm2(D+w*(1-D))
        Tp = norm2(Dp+w*(1-Dp))
        Tn = norm2(Dn+w.conjugate()*(1-Dn))
        check(s.expand(T0-base-s.I*y*(D.conjugate()-D)) == 0)
        check(norm2(Dp-D) <= h*h)
        check(norm2(Dp+Dn-2*D) <= h**4)
        check(abs((Tp+Tn)/2-base) <= 6*(h*h+h*abs(y)))
        check((T0-base)**2 == 4*y*y*v*(1-v))
        check(Tp/base <= 4 and Tn/base <= 4)
        dets.append((Tp, Tn))
    check(dets[0][0] == dets[1][1] and dets[1][0] == dets[0][1])
    check(prod(x for x, _ in dets) <= (base+6*(h*h+h*abs(y)))**2)
    check(h*abs(y)/(m*m)-y*y <= h**2/(4*m**4))

# Scalar inequalities behind both mass ranges and the pressure price.
for x, y in product(range(1, 65), repeat=2):
    z = Q(x, y)
    check((1+z)**2 >= 4*z)
    check((x-y)**2 >= Q(x*x, 2)-y*y)
check(2-Q(4, 220) > Q(221, 220))
check(1+Q(1, 220) == Q(221, 220))
check(1+Q(221, 440) > Q(221, 220))
print(f"{count} exact assertions")

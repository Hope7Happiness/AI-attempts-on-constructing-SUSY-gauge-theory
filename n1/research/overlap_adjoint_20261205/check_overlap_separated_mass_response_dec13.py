"""Finite physical mass differentiation and interval response diagnostics."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial

count = 0


def check(x):
    global count
    assert x
    count += 1


def times(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def shift(a, x, step, R):
    # Coefficients at x + step*t, with x and step in physical units.
    return [sum(c*comb(i, j)*x**(i-j)*step**j
                for i, c in enumerate(a) if i >= j) for j in range(R+1)]


# A full finite Berezin table of four pairs. On one history two pairs
# are null, including a nonvanishing four-slot saturation at mass zero.
for N in (32, 96, 288):
    for mu in (Q(0), Q(1, 17), Q(1), Q(N, 2)):
        R = 10
        for marked in ((), (0,), (1, 2), (0, 1), (0, 1, 2), (0, 1, 2, 3)):
            num, den = [0]*5, [0]*5
            null_saturated = False
            for D, weight in [([0, 0, 1, 1], 2), ([1, 1, 1, 1], 3),
                              ([Q(1, 2)]*4, 5)]:
                for slots, dest in [((), den), (marked, num)]:
                    poly = [1]
                    for i, d in enumerate(D):
                        if i not in slots:
                            poly = times(poly, [d, 1-d])
                    if D[0] == 0 and poly[0] and slots:
                        null_saturated = True
                    for i, c in enumerate(poly):
                        dest[i] += c*weight
            check(null_saturated == ({0, 1} <= set(marked)))
            A, Z = [shift(poly, mu/N, Q(1, N), R) for poly in (num, den)]
            check(Z[0] > 0)
            # Direct formal series division.
            series = []
            for r in range(R+1):
                series.append((A[r]-sum(Z[j]*series[r-j] for j in range(1, r+1)))/Z[0])
            # Differentiate the original polynomial quotient by the full recursion.
            moments, vacuum = [shift(poly, mu/N, 1, R) for poly in (num, den)]
            F = []
            for r in range(R+1):
                value = factorial(r)*moments[r]/(N**r*vacuum[0])
                value -= sum(comb(r, j)*factorial(j)*vacuum[j]*F[r-j]/
                             (N**j*vacuum[0]) for j in range(1, r+1))
                F.append(value)
                check(value == series[r]*factorial(r))
            check(times(Z, series)[:R+1] == A)

# Compare differences to iterated integrations of the derivative polynomial.
for r in range(1, 10):
    for power, u, h in product(range(17), [Q(0), Q(-1, 3), Q(2, 5)],
                               [Q(1, 13), Q(2, 3), Q(1)]):
        delta = sum((-1)**(r-j)*comb(r, j)*(u+j*h)**power for j in range(r+1))
        poly = ([0]*(power-r)+[Q(factorial(power), factorial(power-r))]
                if power >= r else [Q(0)])
        for _ in range(r):
            antideriv = [Q(0)]+[Q(x, i+1) for i, x in enumerate(poly)]
            z = shift(antideriv, h, 1, len(antideriv)-1)
            poly = [x-y for x, y in zip(z, antideriv)][:-1]
        check(all(isinstance(x, Q) for x in poly))
        check(delta == sum(x*u**i for i, x in enumerate(poly)))
        if power == r:
            check(delta == factorial(r)*h**r)
    for p_inv in (Q(0), Q(1, 4), Q(1, 2), Q(1)):
        check(r*(1-p_inv)+(r-1)*p_inv == r-p_inv)

last = 1
for l in range(1, 42):
    alpha = Q(1, 3) if l == 1 else Q(2*l-1, 2*((2*l)**(2*l+1)-1))
    delta = Q(1, 1760) if l == 1 else 4*alpha/(880*(4*l+6))
    check(0 < delta < last)
    last = delta
    theta, eta = delta/(2*l), delta/(3*l)
    check(delta-l*theta > 0)
    for A in range(1, 101):
        r = int(A/(theta-eta))+1
        check(A-r*(theta-eta) < 0)
print("Separated overlap response checks passed:", count)

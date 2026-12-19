"""Exact finite checks for the Fourier and heat calculations at #305."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial

checks = 0


def verify(condition):
    global checks
    if not condition:
        raise AssertionError(checks)
    checks += 1


# Count all positive compositions of k into q parts, weighted by the
# product of their factorials. Reproduce the two factorial estimates.
sums = {(0, 0): 1}
for k in range(1, 48):
    for q in range(1, k + 1):
        sums[k, q] = sum(factorial(j)*sums.get((k-j, q-1), 0)
                         for j in range(1, k-q+2))
        cap = comb(k-1, q-1)*factorial(k-q+1)
        verify(sums[k, q] <= cap)
        verify(cap*factorial(q-1) <= factorial(k))

# p=w J on one orbit, elementary Fourier pairs. The imaginary shift of
# J has frequency n-m and (d/dr - n)F_k = i F_{k+1}.
for n, m, k in product(range(1, 24), range(-11, 12), range(9)):
    # Strip the common i^k and the shift exponential from the identity.
    verify((n-m)*m**k == n*m**k-m**(k+1))
for v in product(range(-2, 3), repeat=4):
    verify(sum(sum(x*e for x, e in zip(v, signs))**2
               for signs in product((-1, 1), repeat=4))
           == 16*sum(x*x for x in v))

# A normalized quaternion-group integral agrees with normalized SU(2)
# Haar on degree at most two in each frame, precisely the degrees in
# the leading four-cycle term. Multiply i, j, k in that order.
units = (1, -1, 2, -2, 3, -3, 4, -4)
table = ((1, 2, 3, 4), (2, -1, 4, -3),
         (3, -4, -1, 2), (4, 3, -2, -1))


def mul(a, b):
    return (1 if a*b > 0 else -1)*table[abs(a)-1][abs(b)-1]


def inv(a):
    return a if abs(a) == 1 else -a


def trace(a):
    return 2*a if abs(a) == 1 else 0


def holonomy(links):
    v = 1
    for a in links:
        v = mul(v, a)
    return v


for i, j in product(range(1, 5), repeat=2):
    verify(sum((abs(g) == i)*(abs(g) == j) for g in units)
           == 2*(i == j))
for a in units:
    verify(mul(a, inv(a)) == 1)
    verify(sum(trace(mul(a, g)) for g in units) == 0)
for a, b in product(units, repeat=2):
    U = (2, -4, 3, a)
    Y = (-3, 2, 4, b)
    marks = [{(g, h): 2*trace(mul(mul(inv(y), g), mul(u, inv(h))))
              for g in units for h in units} for y, u in zip(Y, U)]
    mean = sum(marks[0][g, h]*marks[1][h, j]*marks[2][j, k]*marks[3][k, g]
               for g, h, j, k in product(units, repeat=4))
    verify(mean == 8**4*trace(holonomy(U))*trace(holonomy(Y)))

# Other orientations and non-identity traces. The antipodal nonzero entries
# in each row give an exact contraction of all four frame sums.
for U0, Y0 in product(units, repeat=2):
    U = (-3, 4, -2, U0)
    Y = (2, -2, -4, Y0)
    for reverse in product((False, True), repeat=4):
        result = 0
        for g in units:
            h = g
            for y, u, rev in zip(Y, U, reverse):
                if rev:
                    # Invert both oriented variables in the trace.
                    values = [2*trace(mul(mul(y, j), mul(inv(u), inv(h))))
                              for j in units]
                else:
                    values = [2*trace(mul(mul(inv(y), h), mul(u, inv(j))))
                              for j in units]
                verify(values.count(4) == values.count(-4) == 1)
                # Antipodal choices double the value at the positive sign.
                h = units[values.index(4)]
            result += (h == g)-(h == -g)
        verify(4*result == 8*trace(holonomy(U))*trace(holonomy(Y)))

# A single SU(2) character mode of a nonnegative count density with
# marginal 1 gives v(t)=c^2 exp(-6t) and E(t)=3v(t). Use z=exp(-3t).
for z, c in product([Q(k, 20) for k in range(21)],
                    [Q(k, 40) for k in range(-10, 11)]):
    # J=1 with probability 1/2+c*trace, J=0 otherwise.
    verify(0 <= Q(1, 2)-2*abs(c*z) <= Q(1, 2)+2*abs(c*z) <= 1)
    moment = Q(sum(trace(g)**2 for g in units), 8)
    # Unit S^3: |grad trace|^2 = 4-trace^2.
    energy = (c*z)**2*(4-moment)
    verify(-6*(c*z)**2*moment == -2*energy)
    verify(c*c*moment-(c*z)**2*moment == c*c*(1-z*z))
print(f"{checks:,} exact assertions passed")

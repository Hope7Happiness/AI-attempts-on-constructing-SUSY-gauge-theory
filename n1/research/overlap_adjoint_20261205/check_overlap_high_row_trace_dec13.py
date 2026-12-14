"""Exact checks for overlap_high_row_trace_dec13.md.

OpenAI Codex GPT-6 /root under Li Botao. Rational real and imaginary
parts on the overlap circle. No numerical singular value decisions.
"""

from fractions import Fraction as Q
from itertools import product

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


for L in range(1, 129):
    def tent(j):
        return Q(max(0, L-abs(j)), L*L)

    total = sum(tent(j) for j in range(-L, L+1))
    variation = sum(abs(tent(j+1)-tent(j)) for j in range(-L-1, L+1))
    check(total == 1 and total**4 == 1)
    check(variation == Q(2, L) and variation*total**3 == Q(2, L))
    check(sum(abs(j)*tent(j) for j in range(-L, L+1)) == Q(L*L-1, 3*L))

# Each site row sees all spin/color components in its own cell
# with amplitude b^(-2). All other cell slots are absent there.
for i in range(12):
    n = 32*3**i
    for j in range(i+1):
        b = 3**j
        V, r = n**4, 12*(n//b)**4
        check(V*Q(12, b**4) == r)
        check(Q(r*b**4, 12*V) == 1)
        check(4*Q(1, b)+sum(8*Q(1, 3**k) for k in range(1, j+1)) == 4)


def plus(x, y):
    return x[0]+y[0], x[1]+y[1]


def times(a, x):
    return a*x[0], a*x[1]


def mul(x, y):
    return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]


def sq(x):
    return x[0]**2+x[1]**2


one = (Q(1), Q(0))
for k, j in product(range(-42, 43), range(1, 33)):
    t = Q(k, 7)
    z = (1/(1+t*t), t/(1+t*t))
    if k == 42:
        z = (Q(0), Q(0))
    v = sq(z)
    m = Q(j, 32)
    a = (1-m)/m
    b = plus(one, times(a, z))
    r = times(1/sq(b), (b[0], -b[1]))
    J = plus(r, times(-1, one))
    check(v == z[0] and sq(b) >= 1)
    check(J == times(-a, mul(z, r)))
    check(J == plus(times(-a, z), times(a*a, mul(mul(z, r), z))))
    check(sq(r) <= 1 and sq(J) <= 1)
    check(-J[0] == (1-m)*v/(m*m+(1-m*m)*v))
    if 2*m <= 1 and v > (2*m)**2:
        check(-J[0] >= Q(2, 5))
        check(0 <= 1/v-1 <= 1/(2*m)**2)
    L = -(-m.denominator//m.numerator)
    check(1 <= m*L <= 2)
    check(m*(a+a*a/L) <= 2 and m*(a+L) <= 3)

# Hilbert-Schmidt products at nonzero difference, with denominators
# fixed before comparison. Powers are cleared at positive arguments.
for i, j in product(range(2, 50), range(1, 50)):
    m, rho = Q(i, 50), Q(j, 50)
    if rho >= m:
        continue
    L = -(-m.denominator//m.numerator)
    check(L*rho <= 2 and rho*rho <= 2*rho/L)
    check(L*rho+rho/(L*m*m) <= 3*rho/m)
    check(L*L*rho*rho <= 2*L*rho)

print(f"Overlap high row trace: {checks} exact checks passed")

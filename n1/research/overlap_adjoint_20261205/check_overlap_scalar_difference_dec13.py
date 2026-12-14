"""Exact tests for overlap_scalar_difference_dec13.md.

OpenAI Codex GPT-6 /root under Li Botao. Two unforced chiral
pairs with unequal weights, and positive finite measures.
"""

from fractions import Fraction as Q
from itertools import product

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


def sq(v):
    return sum(t*t for t in v)


def dot(v, w):
    return sum(a*b for a, b in zip(v, w))


# L+tE has two off-diagonal blocks +/-x I_2 up to a unitary sign.
# Its top is 1+x^2. The derivative of the centered ratio cancels
# the varying top entry at all strictly positive and zero weights.
def exterior(x, a, b):
    return [1, a*a, b*b, a*b*x, a*b*x, a*a*b*b*(1+x*x)]


for a, b in product((0, 1, 2, 5, 13), repeat=2):
    g2 = (1+a**4)*(1+b**4)
    for i, j in product(range(-6, 7), range(-3, 4)):
        x, y = Q(i, 3), Q(j, 4)
        p, q = 1+x*x, 1+(x+y)**2
        f, h = exterior(x, a, b), exterior(x+y, a, b)
        df = [0, 0, 0, a*b*y, a*b*y, 2*a*a*b*b*x*y]
        gamma = 2*x*y/p
        c = y*y/p
        v = [du-gamma*u for u, du in zip(f, df)]
        check(v[-1] == 0)
        check(gamma*p == 2*x*y)
        check(sq(f) <= g2*p*p)
        check(sq(v) <= 4*c*g2*p*p)
        check((p+c*p+2*x*y) == q)
        dist = sq([u/p-t/q for u, t in zip(f, h)])
        # A rational upper price below 2e and a uniform in x version.
        check(dist <= 4*y*y*g2)
        lhs = sq([u-t for u, t in zip(f, h)])
        check(lhs <= g2*(abs(p-q)+2*abs(y)*min(p, q))**2)
        if a == b == 1:
            check(sq(f) == p*p+2*p+1)
            check(dot(f, df) == 2*x*y*(p+1))

# Separate top normalizers, absolute variation and overlap.
for a, b, c, d in product(range(6), repeat=4):
    if not (a+b and c+d):
        continue
    p, q = [a, b], [c, d]
    for u, v in ((p, q), ([Q(x, a+b) for x in p], [Q(x, c+d) for x in q])):
        mass = sum(u)+sum(v)
        err = sum(abs(x-y) for x, y in zip(u, v))
        mutual = sum(min(x, y) for x, y in zip(u, v))
        check(2*mutual == mass-err)
        check(abs(sum(u)-sum(v)) <= err <= mass)
        if sum(u) == sum(v) == 1:
            check(1-mutual == Q(err, 2) == abs(u[0]-v[0]))

print(f"Overlap scalar difference: {checks} exact checks passed")

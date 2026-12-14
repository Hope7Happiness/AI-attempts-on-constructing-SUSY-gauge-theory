"""Original left-tag coefficients for overlap_independent_fine_tags_dec13.md.

Issue 305, OpenAI Codex GPT-6 /root under Li Botao.  Gaussian rationals.
"""

from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import prod

checks = 0


def check(v):
    global checks
    if not v:
        raise AssertionError(checks)
    checks += 1


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def scale(a, t):
    return a[0]*t, a[1]*t


def mul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def square(a):
    return a[0]**2+a[1]**2


zero = (0, 0)
one = (1, 0)


def coefficients(D, signs, m, w, transformed):
    # Order is lambda[4], chi[4], lambda tags[4], chi tags[4].
    A = [[zero]*16 for _ in range(16)]

    def enter(i, j, z):
        A[i][j] = add(A[i][j], z)
        A[j][i] = add(A[j][i], scale(z, -1))

    for i, j in combinations(range(4), 2):
        sign = signs[i//2]*(-1)**(i % 2)
        if i % 2 != j % 2:
            check(sign*D[i//2][j//2] == -signs[j//2]*(-1)**(j % 2)*D[j//2][i//2])
            enter(i, j, (sign*D[i//2][j//2], 0))

    for s, sign in enumerate(signs):
        i = 2*s
        enter(4+i, 5+i, (-sign, 0))
        for offset, other in product((0, 4), repeat=2):
            enter(offset+i, other+i+1, scale(m[s], sign))
        for j in (i, i+1):
            if not transformed:
                enter(8+j, j, (w[s], 0))
                enter(12+j, 4+j, (w[s], 0))
            else:
                for offset in (0, 4):
                    enter(8+j, offset+j, scale(add(one, scale(m[s], -1)), w[s]))
                    enter(12+j, offset+j, scale(m[s], w[s]))
        if transformed:
            # Charge inverse equals minus charge.  Keep both cross entries.
            enter(8+i, 9+i, (-sign*w[s]**2, 0))
            enter(12+i, 13+i, (sign*w[s]**2, 0))
            for offset, other in product((8, 12), repeat=2):
                enter(offset+i, other+i+1,
                      scale(m[s], sign*w[s]**2*(1 if offset == other else -1)))
    check(all(A[i][j] == scale(A[j][i], -1) for i, j in product(range(16), repeat=2)))

    @cache
    def pf(seq):
        if not seq:
            return one
        z = zero
        for j in range(1, len(seq)):
            x = A[seq[0]][seq[j]]
            if x != zero:
                z = add(z, scale(mul(x, pf(seq[1:j]+seq[j+1:])), (-1)**(j+1)))
        return z

    # The auxiliary divisor is +/-1 and equals its own reciprocal.
    result = {J: scale(pf(tuple(range(8))+J), prod(signs))
              for r in range(0, 9, 2) for J in combinations(range(8, 16), r)}
    pf.cache_clear()
    return result


for signs in ((1, -1), (-1, 1), (1, 1)):
    for t in (None, 0, -1, 2, Q(3, 4), 'deficient'):
        if t is None:
            D = [[0, 0], [0, 0]]
        elif t == 'deficient':
            D = [[0, 0], [0, 1]]
        else:
            x = Q(1)/(1+t*t)
            D = [[x, x*t], [prod(signs)*x*t, x]]
        for masses in ((zero, zero), (one, zero), (zero, (0, 1)),
                       ((-1, 1), (2, -3)), ((Q(1, 4), Q(1, 2)), (0, Q(-1, 5)))):
            for weights in ((1, 1), (0, 1), (Q(1, 3), Q(2, 5))):
                direct = coefficients(D, signs, masses, weights, False)
                reduced = coefficients(D, signs, masses, weights, True)
                for tag in direct:
                    check(direct[tag] == reduced[tag])
                if t is None and masses == (zero, zero):
                    check(direct[()] == zero)
                    if weights[0]*weights[1]:
                        check(direct[(8, 9, 10, 11)] != zero)

# Complex shift on repeated charge-pair slots.  The target in (5)
# includes all four slots, and H counts each pair only once.
for m0 in (Q(1, 24), Q(1, 64)):
    for radii in product((Q(0), Q(1, 7), Q(1), Q(4), Q(10)), repeat=2):
        H = m0*m0*sum(radii)
        for directions in (((0, 1), (1, 0)), ((-1, 0), (0, -1)),
                           ((Q(-3, 5), Q(4, 5)), (Q(5, 13), Q(-12, 13)))):
            M = [scale(v, m0*r) for v, r in zip(directions, radii)]
            for j, k in product(range(3), repeat=2):
                slots = [0]*j+[1]*k
                squared = 1
                dot = one
                for i in slots:
                    row = add(one, scale(M[i], -1))
                    squared *= square(row)+square(M[i])
                    dot = mul(dot, row)
                diff = squared+1-2*dot[0]
                check(0 <= diff <= 4*H*(prod(1+2*radii[i] for i in slots)-1))
                check(squared <= prod(1+radii[i] for i in slots))

for k in range(1, 6):
    for r in product((Q(0), Q(1, 9), Q(1, 2)), repeat=k):
        base = [1-2*v for v in r]
        check(0 <= 1-prod(base) <= 2*sum(r))
        check(sum(r[i]*prod(1+r[j] for j in range(k) if i != j)
                  for i in range(k)) <= prod(1+2*v for v in r)-1)

print(f"Overlap independent fine tags: {checks} exact checks passed")

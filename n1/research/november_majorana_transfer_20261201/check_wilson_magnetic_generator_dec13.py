"""Exact algebra tests for the magnetic generator. No gauge sample."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
from collections import Counter

counts = Counter()


def check(label, assertion):
    if not assertion:
        raise AssertionError((label, counts[label]))
    counts[label] += 1


# Support with adjoint steps, repeated and reversed, followed by a leaf.
# Work with doubled spins and an exact quadratic spectrum for the tests.
def shifts(label, added):
    return range(abs(label-added), label+added+1, 2)


def energy(label, beta):
    return F(label*(label+2), 2*beta)


for beta in (36, 100, 144):
    cap = beta//2
    for n in range(16):
        for initial in range(2*cap+3):
            end = {initial}
            for step in [2]*n+[1]*4:
                end = {v for u in end for v in shifts(u, step)}
            for final in end:
                budget = 2*n+4
                check('support', abs(final-initial) <= budget)
                check('capped slope', abs(energy(min(initial, cap), beta)
                      -energy(min(final, cap), beta)) <= budget)
                check('power difference', abs(energy(initial, beta)
                      -energy(final, beta))*beta <=
                      budget*(initial+budget+2))

for n in range(18):
    a = F(comb(2*n, n), 4**n)
    check('walk recurrence', a*F(2*n+1, 2*n+2) ==
          F(comb(2*n+2, n+1), 4**(n+1)))
    for k in range(6):
        multiplier = F(1)
        for j in range(k):
            multiplier *= n+j+F(1, 2)
        check('mass derivative', a*multiplier ==
              F(factorial(2*(n+k)), 4**(n+k)*factorial(n+k)*factorial(n)))


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def adj(a):
    return [list(row) for row in zip(*a)]


def combine(a, b, s=1):
    return [[x+s*y for x, y in zip(row, other)] for row, other in zip(a, b)]


def kron(a, b):
    return [[x*y for x in row for y in other] for row in a for other in b]


def comm(h, w):
    return combine(mul(h, w), mul(w, h), -1)


def diag(vals):
    return [[v if i == j else 0 for j in range(len(vals))]
            for i, v in enumerate(vals)]


# Exact two-link matrix with a simultaneous noncentral shift on both links.
labels = list(product(range(3), range(2)))
rotation = [[1, 2, -2], [2, 1, 2], [2, -2, -1]]
w = kron(rotation, [[1, 2], [-2, 1]])
energies = [i*(i+2)+j*(j+2) for i, j in labels]
h = diag(energies)
current = w
for p in range(6):
    blocks = {}
    for i, out in enumerate(labels):
        for j, inp in enumerate(labels):
            delta = tuple(a-b for a, b in zip(out, inp))
            blocks.setdefault(delta, []).append((i, j))
            left, right = energies[i], energies[j]
            check('commutator', current[i][j] == (left-right)**p*w[i][j])
            # Coefficient of s^p in exp(-sH)W, expanded about the right end.
            check('ordered Taylor', sum(
                F((left-right)**q*(-1)**q*(-right)**(p-q),
                  factorial(q)*factorial(p-q)) for q in range(p+1)
            ) == F((-left)**p, factorial(p)))
    for pairs in blocks.values():
        check('orthogonal rows', len({i for i, j in pairs}) == len(pairs))
        check('orthogonal columns', len({j for i, j in pairs}) == len(pairs))
    current = comm(h, current)

# Two original odd slots. Noncommuting orbital operators persist on contact.
identity = diag([1, 1])
z = diag([1, -1])
x = [[0, 1], [1, 0]]
c0 = kron(x, identity)
c1 = kron(z, x)
for b, d in product(range(1, 5), repeat=2):
    h0 = diag([0, b])
    h1 = diag([0, d])
    a0 = [[1, b], [b, 0]]
    a1 = [[d, -1], [-1, 0]]
    for p in range(4):
        left = kron(kron(a0, identity), c0)
        right = kron(kron(identity, a1), c1)
        contact = kron(kron(a1, identity), c1)
        cross = combine(mul(adj(left), right), mul(right, adj(left)))
        check('disjoint supports', cross == diag([0]*16))
        mixed = combine(mul(adj(left), contact), mul(contact, adj(left)))
        check('shared link', mixed ==
              kron(kron(comm(adj(a0), a1), identity), mul(c0, c1)))
        a0, a1 = comm(h0, a0), comm(h1, a1)

print(dict(counts))
print('Wilson magnetic generator:', sum(counts.values()), 'exact checks passed')

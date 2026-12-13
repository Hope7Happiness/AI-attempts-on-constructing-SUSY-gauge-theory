"""Exact finite diagnostics for the one-surplus thermal estimate."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial

checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


def parity(word):
    return (-1)**sum(x > y for j, x in enumerate(word) for y in word[j+1:])


def interlace(eq, ordinary):
    return tuple(x for pair in zip(eq, ordinary) for x in pair)


# Flatten the actual matching in the defect-first physical order.
for l in range(5):
    k = l+1
    eq = tuple(range(3, 3+k))
    ordinary = (0, 1, 2)+tuple(range(3+k, 3+k+l))
    counts = [0, 0, 0]
    for u, v in combinations(range(l+3), 2):
        cols = tuple(x for i, x in enumerate(ordinary) if i not in (u, v))
        for p in permutations(range(k)):
            flat = interlace(eq, [cols[j] for j in p])+(ordinary[u], ordinary[v])
            check(sorted(flat) == list(range(3+k+l)))
            check(parity(flat) == (-1)**(3*k+k*(k-1)//2+u+v+1)*parity(p))
            counts[int(u >= 3)+int(v >= 3)] += 1
    check(counts == [factorial(k)*i for i in (3, 3*l, comb(l, 2))])
    eq = tuple(range(1, 1+k))
    ordinary = (0,)+tuple(range(1+k, 1+k+l))
    for p in permutations(range(k)):
        flat = interlace(eq, [ordinary[j] for j in p])
        check(parity(flat) == (-1)**(k+k*(k-1)//2)*parity(p))


# The spin matrices C P_- and C P_+ of the two ordered temporal hops.
def charge(i, j):
    if i//2 == j//2 or i % 2 == j % 2:
        return 0
    return (-1)**(i % 2)


for i, j in product(range(4), repeat=2):
    check(sum(-charge(i, k)*charge(k, j) for k in range(4)) == (i == j))
    check(charge(i, j)*(j >= 2) == -charge(j, i)*(i < 2))

for direction, earlier, later, primary, r, s in product(
        (1, -1), range(4), range(4), range(4), range(4), range(4)):
    if not charge(earlier, later)*(later >= 2) or r//2 != s//2:
        continue
    check(earlier < 2 <= later)
    slots = (primary, earlier, later) if direction == 1 else (primary, later, earlier)
    for i, j in permutations(range(3), 2):
        if charge(r, slots[i])*charge(s, slots[j]):
            left = 3-i-j
            check(left != 0)
            check((slots[left] < 2) == (left == (1 if direction == 1 else 2)))
            check(slots[left]//2 == r//2)


# Independent diagonal half kinetic weights and noncommuting
# multipliers. Check every intermediate-label contribution.
for n in range(2, 12):
    L = [F(j+2, (j+1)**2+2) for j in range(n)]
    M = [[(i+j+1)*(-1)**i for j in range(n)] for i in range(n)]
    P = [[(2*i-j+3)**2 for j in range(n)] for i in range(n)]
    for i, j in product(range(n), repeat=2):
        val = F(0)
        for k in range(n):
            a = M[i][k]*L[k]/L[i]
            b = L[k]*P[k][j]/L[j]
            check(L[i]*a*b*L[j] == M[i][k]*L[k]**2*P[k][j])
            val += a*b
        check(L[i]*val*L[j] == sum(M[i][k]*L[k]**2*P[k][j] for k in range(n)))


# Local gauge flips with spin-dependent amplitudes multiplying
# canonical rows. Check disjoint adjoint anticommutators on a basis.
def act(state, x, creator, adjoint):
    sign, fermions, links = state
    if bool(fermions & (1 << x)) == (creator != adjoint):
        sign = 0
    sign *= (-1)**bin(fermions & ((1 << x)-1)).count("1")
    e = x//2
    sign *= 1+int(bool(links & (1 << e)) != adjoint)
    return sign, fermions ^ (1 << x), links ^ (1 << e)


for x, y in permutations(range(6), 2):
    if x//2 == y//2:
        continue
    for a, b, fermions, links in product((False, True), (False, True), range(64), range(8)):
        state = (1, fermions, links)
        one = act(act(state, x, a, False), y, b, True)
        two = act(act(state, y, b, True), x, a, False)
        check(one == (-two[0], two[1], two[2]))


for l, h in product(range(21), repeat=2):
    power = -F(1, 2)+F(3, 2)*(l+1)+F(5, 2)*l+4*h
    check(power == 4*(l+h)+1)
    check(power-4*(l+h+1)+4 == 1)
    if l >= 1:
        check(power-4*(l-1+h)-2*(1+F(3, 2)) == 0)
    if l >= 2:
        check(power-4*(l-2+h+1)-2*(1+F(3, 2)) == 0)
print("Wilson one-surplus:", checks, "exact checks")

"""Exact checks for clover-equation order, projections and coefficients."""
from fractions import Fraction as F
from itertools import combinations, product, permutations
from math import comb

checks = 0


def check(test):
    global checks
    if not test:
        raise AssertionError(checks)
    checks += 1


# Clifford basis monomials are ordered subsets of four axes.
# Repeated axes square to one. Only the empty monomial has trace 4.
def trace4(*lists):
    word = sum(lists, ())
    if any(word.count(i) % 2 for i in range(4)):
        return 0
    return (-1)**sum(x > y for j, x in enumerate(word) for y in word[j+1:])


planes = tuple(combinations(range(4), 2))
for p, r in product(planes, repeat=2):
    adj = p[::-1]
    check(trace4(adj, r) == (p == r))
    for mu in range(4):
        check(trace4(adj, (mu,)) == 0)
        check(trace4(adj, r, (mu,)) == 0)
        for sign in (1, -1):
            check(trace4(adj, r)+sign*trace4(adj, r, (mu,)) == (p == r))

# The ordered last equation contracted to the j-th of three
# original factors. Confirm the signs on every four-slot assignment.
def sign(order):
    return (-1)**sum(x > y for j, x in enumerate(order) for y in order[j+1:])


for a in permutations(range(4)):
    for j in range(3):
        rest = a[:j]+a[j+1:3]
        check(sign((a[j], a[3])+rest) == sign(a)*(-1)**j)
for n in range(2, 30, 2):
    # Every skew contraction reverses sign, undoing the odd swap.
    for i, j in product(range(n), repeat=2):
        x = (i+2)*(j+2)*(j-i)
        y = (j+2)*(i+2)*(i-j)
        check(-x == y)

# Integrate trigonometric polynomials exactly by constant terms.
def moment(d):
    return F(comb(2*d, d), 4**d)


def weighted(d):
    return 2*(moment(d)-moment(d+1))


check(weighted(0) == 1)
EX = 2*weighted(1)
EX2 = 2*weighted(2)+2*weighted(1)**2
EY = 2*moment(1)
check(EX == F(1, 2))
check(EX2 == F(3, 8))
check(EY == 1)
lower = F(3, 4)*EX**2/(EX2+EX*EY)
check(lower == F(3, 14))
contact = 6*2*(moment(1)-moment(2))*(1-moment(1))
check(contact == F(3, 4))
check(4*lower-contact == F(3, 28))
for p in planes:
    for q in product(map(F, (0, F(1, 4), F(1, 2), F(3, 4), 1)), repeat=4):
        i, j = p
        W = (1-q[i])*(1-q[j])*(q[i]+q[j])
        v = W/sum(q) if sum(q) else F(0)
        check(v*(4-sum(1-2*x for x in q)) == 2*W)
        check(0 <= v <= 1)
for j in range(1, 21):
    a = F(1, 36*3**j)
    g = F(1, j+1)
    for m in (-F(1, 2592), F(0), F(1, 2592)):
        check(contact+m*F(3, 4) > 0)
    check((a/g)*a**(-4)*g**2*(a**3/g) == 1)
    check((a/g)*a**(-4)*g**2*a**2*(a/g) == 1)
    check((a/g)*a**(-4)*g**2*a**3 == g)
print("Wilson clover equation:", checks, "exact checks")

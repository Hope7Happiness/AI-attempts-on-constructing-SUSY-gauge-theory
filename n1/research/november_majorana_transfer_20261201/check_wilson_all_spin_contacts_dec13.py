"""Finite exact tests of the all-spin Wilson one-surplus decomposition."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial

checks = 0


def require(ok):
    global checks
    if not ok:
        raise ArithmeticError(checks)
    checks += 1


def sign(v):
    return (-1)**sum(a > b for i, a in enumerate(v) for b in v[i+1:])


# Direct extraction: remove the paired equation and ordinary slots in equation order.
for l in range(5):
    k = l+1
    eq = list(range(3, k+3))
    rows = [0, 1, 2]+list(range(3+k, 3+k+l))
    both = 0
    for u, v in combinations(range(len(rows)), 2):
        columns = [x for i, x in enumerate(rows) if i not in (u, v)]
        for order in permutations(columns):
            slots = list(range(k+3+l))
            result = 1
            for i, j in zip(eq, order, strict=True):
                result *= (-1)**slots.index(i)
                slots.remove(i)
                result *= (-1)**slots.index(j)
                slots.remove(j)
            require(slots == [rows[u], rows[v]])
            require(result == (-1)**(3*k+k*(k-1)//2+u+v+1)*sign(order))
            if u == 0 and v >= 3:
                both += 1
                require(1 in order and 2 in order and len(order)-2 == l-1)
    require(both == l*factorial(k))


def charge(i, j):
    return (-1)**(i % 2) if i//2 != j//2 and i % 2 != j % 2 else 0


for step, colorless, left, right, r, s in product(
        (1, -1), range(4), range(4), range(4), range(4), range(4)):
    if not charge(left, right)*(right >= 2):
        continue
    slots = [colorless, left, right] if step > 0 else [colorless, right, left]
    for i, j in permutations(range(3), 2):
        if charge(r, slots[i])*charge(s, slots[j]):
            survivor = 3-i-j
            if survivor == 0:
                require(r//2 != s//2)
                require({0 if p == 1 else step for p in (i, j)} == {0, step})
            else:
                require((slots[survivor] < 2) == (survivor == (1 if step > 0 else 2)))

# Integrate the exact Taylor remainder of monomials on both orientations.
for step, scale, n, r, x in product((-1, 1), range(1, 9), range(1, 13), (1, 2), range(-3, 4)):
    h = Q(step, scale)
    jet = sum(comb(n, j)*x**(n-j)*h**j for j in range(min(n, r)+1))
    rem = Q(0)
    for j in range(max(0, n-r)):
        beta = sum(Q((-1)**k*comb(r, k), k+j+1) for k in range(r+1))
        rem += (h**(r+1)*Q(factorial(n), factorial(n-r-1)*factorial(r))
                * comb(n-r-1, j)*x**(n-r-1-j)*h**j*beta)
    require(jet+rem == (x+h)**n)
for l, s in product(range(32), repeat=2):
    pref = -Q(1, 2)+Q(3, 2)*(l+1)+Q(5, 2)*l+4*s
    require(pref-4*(l+s+1)+3 == 0)
    if l:
        require(pref-4*(l+s)-Q(5, 2)+2 == Q(1, 2))
print(f"Wilson all-spin contacts: {checks} exact checks passed")

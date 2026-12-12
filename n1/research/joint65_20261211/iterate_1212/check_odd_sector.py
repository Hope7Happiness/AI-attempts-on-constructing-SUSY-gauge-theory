"""Finite CAR map and odd-list tests. No transfer-spectrum inference by code."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import prod
from sympy import Matrix, eye, zeros, diag


checks = Counter()


def check(tag, condition):
    if not condition:
        raise AssertionError((tag, checks[tag]))
    checks[tag] += 1


def mode(i):
    return Matrix(4, 4, lambda r, c: (-1)**(int(c % (1 << i)).bit_count())
                  if (c >> i) & 1 and r == c-(1 << i) else 0)


rows = [mode(0), mode(1)]
daggers = [x.T for x in rows]
basis = rows+daggers
pair = eye(4)+2*rows[0]*rows[1]
half = pair*diag(1, 2, 3, 6)*pair.T
inverse = half.inv()
full = half*half


def representation(operators):
    ans = Matrix(len(operators), 4,
                 lambda i, j: (basis[j].T*operators[i]).trace()/2)
    for i, op in enumerate(operators):
        check("linear", op == sum((basis[j]*ans[i, j] for j in range(4)),
                                  zeros(4)))
    return ans


N = representation([half*x*inverse for x in basis])
Ni = representation([inverse*x*half for x in basis])
check("positive", N == N.T and N.is_positive_definite)
check("inverse", N*Ni == eye(4))
first = [inverse*x*half for x in rows]
second = [half*x*inverse for x in daggers]
J = representation(first+second)
check("blocks", J*J.T == diag((Ni**2)[:2, :2], (N**2)[2:, 2:]))
check("blocks", J.T*(J*J.T).inv() == J.inv())
check("blocks", J[:2, 2:] != zeros(2))
for a, b in product(first+second, repeat=2):
    anti = a*b+b*a
    check("CAR", anti == eye(4)*anti[0, 0])


def word(factors):
    out = eye(4)
    for x in factors:
        out = out*x
    return out


def subset(seq, mask):
    return [x for j, x in enumerate(seq) if mask & (1 << j)]


for i, j, p, q in product(range(4), repeat=4):
    left, right = subset(rows, i), subset(daggers, j)
    mid = word(left)*full*word(right)
    image = word(subset(first, i)+subset(second, j))
    check("coherent", image == inverse*mid*inverse)
    a, b = subset(rows, p), subset(daggers, q)
    check("kinetic", word(a)*mid*word(b) == word(a+left)*full*word(right+b))


@lru_cache(None)
def pairs(left, right, crossed):
    if left+right == 0:
        return Counter({crossed: 1})
    if left == 0:
        return Counter({crossed: prod(range(1, right, 2))})
    result = Counter()
    if left >= 2:
        for count, val in pairs(left-2, right, crossed).items():
            result[count] += (left-1)*val
    if right:
        for count, val in pairs(left-1, right-1, crossed+1).items():
            result[count] += right*val
    return result


for k in range(1, 31):
    for left in range(1, 2*k, 2):
        counts = pairs(left, 2*k-left, 0)
        check("pairings", sum(counts.values()) == prod(range(1, 2*k, 2)))
        check("pairings", all(i > 0 and i % 2 for i in counts))

print(dict(checks))
print(sum(checks.values()), "exact assertions")

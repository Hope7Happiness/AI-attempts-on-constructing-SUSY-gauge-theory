"""Finite rational tests of ordered compression and pressure. No gauge integral."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product, permutations
from math import comb, prod

checks = 0


def check(test):
    global checks
    if not test:
        raise ArithmeticError("ordered overlap inequality")
    checks += 1


def sets(n, j):
    return list(combinations(range(n), j))


def det(a):
    return sum(prod(a[i][col] for i, col in enumerate(p))
               * (-1)**sum(x > y for x, y in combinations(p, 2))
               for p in permutations(range(len(a))))


def reflector(v):
    return tuple(tuple(int(i == j) - F(2*x*y, sum(a*a for a in v))
                       for j, y in enumerate(v)) for i, x in enumerate(v))


@lru_cache(None)
def minor(a, rows, cols):
    return det([[a[i][j] for j in cols] for i in rows])


def tests(left, right, l, K, poles):
    # A scalar real chiral block tensored with the two-spin identity.
    # The first poles columns have zero v. Extract every saturated residue.
    n = len(left)
    root = (None,)*poles + tuple(F(n-i, 2) for i in range(poles, n))
    v = [0 if w is None else 1/(1+w*w) for w in root]
    for j in range(1, l+1):
        terms = {s: prod(1-t if i in s else t for i, t in enumerate(v))
                 for s in sets(n, j)}
        best = terms[tuple(range(j))]
        first = sum(t for s, t in terms.items() if max(s) < l)
        tail = sum(t for s, t in terms.items() if min(s) >= K and max(s) < K+l)
        check(best <= first <= sum(terms.values()) <= comb(n, j)*best)
        # Squared minors of the actual compressed chiral block. Take the
        # leading pole coefficient before squaring and restoring the vacuum.
        c = 0
        for A, B in product(sets(l, j), repeat=2):
            amp = sum(minor(left, A, s)*minor(right, B, s)
                      * prod(root[i] for i in s if i >= poles)
                      for s in terms if all(i in s for i in range(poles)))
            c += amp**2
        c *= prod(v[poles:])
        if poles:
            if j < poles:
                check(c == 0)
            else:
                hit = sum(row[i]**2 for mat in (left, right)
                          for row in mat[:l] for i in range(poles))/(2*poles)
                check(c <= hit * first)
                check(c <= hit * comb(l-poles, j-poles)*best)
            check(tail == 0)
            continue
        rows = tuple(range(l))
        prob = {S: minor(right, rows, S)**2 for S in sets(n, l)}
        check(sum(prob.values()) == 1)
        q = sum(p * sum(i < K for i in S) for S, p in prob.items())
        check(q == sum(row[i]**2 for row in right[:l] for i in range(K)))
        e = sum(p*sum(terms[s] for s in combinations(S, j)) for S, p in prob.items())
        check(0 <= c <= e)
        check(e <= tail + q*first)
        check(e <= tail + q*comb(l-1, j-1)*best)


for l, K in ((1, 1), (2, 2), (2, 3), (3, 3)):
    n = K+l
    frames = [reflector([int(i == 0) for i in range(n)]),
              reflector([1]*n), reflector(range(1, n+1))]
    for left, right, poles in product(frames, frames, range(l+2)):
        tests(left, right, l, K, poles)

# A first-hit bound on every individual subset, including equal frequencies.
for K, l in ((1, 1), (3, 2), (3, 3), (4, 3)):
    n = K+l+1
    for a, b in combinations(range(n+1), 2):
        w = [9]*a + [4]*(b-a) + [1]*(n-b)
        for S in sets(n, l):
            q = sum(i < K for i in S)
            for j in range(1, l+1):
                hit = sum(prod(w[i] for i in s) for s in combinations(S, j) if min(s) < K)
                first = sum(prod(w[i] for i in s) for s in sets(l, j))
                check(hit <= q*min(first, comb(l-1, j-1)*prod(w[:j])))

# Jensen with an additional positive mass contribution supported on vacuum-null
# fields. Check the inverse of the monotone bound by clearing integer powers.
for K in range(1, 7):
    for l in range(1, K+1):
        for a, b, extra in product(range(1, 6), range(1, 5), (0, 9)):
            weights = (F(2, 5), F(3, 5))
            Z = sum(p*t**(K+1) for p, t in zip(weights, (a, b))) + extra
            for j in range(1, l+1):
                check(sum(p*t**j for p, t in zip(weights, (a, b)))**(K+1) <= Z**j)
            for lam in (F(1, 4), F(2, 3), F(1)):
                lhs = sum(p*(1-lam+lam*t)**l for p, t in zip(weights, (a, b)))
                # Binomial expansion before the termwise Jensen bounds.
                rhs = sum(comb(l, j)*(1-lam)**(l-j)*lam**j
                          *sum(p*t**j for p, t in zip(weights, (a, b)))
                          for j in range(l+1))
                check(lhs == rhs)
print(f"Overlap ordered pressure: {checks} exact checks passed")

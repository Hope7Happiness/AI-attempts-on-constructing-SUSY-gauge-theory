"""Signs and physical powers at arbitrary Wilson equation surplus."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb

checks = 0


def require(ok):
    global checks
    if not ok:
        raise ArithmeticError(checks)
    checks += 1


def crossings(order):
    return sum(i > j for i, j in combinations(order, 2))


# Physical labels have defect first, then equations, then ordinary tests.
# Pair order: equations in input order, then remaining pairs in Wick order.
for d in (1, 3):
    for l in range(8-d):
        labels = tuple(range(d+l))
        for k in range((d+l) % 2, d+l+1, 2):
            orig = list(range(d))+list(range(d+k, d+k+l))
            for chosen in combinations(labels, k):
                left = tuple(i for i in labels if i not in chosen)
                common = d*k+k*(k-1)//2+crossings(chosen+left)
                for cols in permutations(chosen):
                    pairs = [x for i, j in enumerate(cols) for x in (d+i, orig[j])]
                    for wick in permutations(left):
                        order = pairs+[orig[i] for i in wick]
                        require((crossings(order)-common-crossings(cols)
                                 -crossings(wick)) % 2 == 0)

for d in (1, 3):
    for k, l in product(range(40), repeat=2):
        if (k+l) % 2 == 0 or k > l+d:
            continue
        r = (l+1-k)//2
        types = 0
        for b in range(min(d, k)+1):
            for t in range((d-b)//2+1):
                p = d-b-2*t
                j = r+(d-1)//2-t-p
                if j < 0 or k-b > l:
                    continue
                types += 1
                require(k-b+p+2*j == l)
                require((b+p) % 2 == 1 and b+p > 0)
                require(Q(3*k+5*l-1, 2) == 4*k+5*r-3)
                power = 4*k+5*r-3-4*(1+k-b+j)
                require(power == (r+1 if d == 3 and not t else r-3))
                require(2*j+4*p <= 2*r+8)
                if r == -1:
                    require((d, b, t, p, j) == (3, 3, 0, 0, 0))
                for budget in range(9):
                    gain = budget+1 if r == -1 else max(0, budget+4-r)
                    require(power-budget+gain >= 1)
                    require(2*j+4*p+Q(2-d, 2)+gain <= 2*max(r, 0)+budget+16)
        require(types > 0)

# Jet projections in Y_1-X and Y_2-X, cutoff constant near both diagonals.
for i, j, s in product(range(8), range(8), range(5)):
    # Exact two-variable binomial expansion.
    coeff = {(u, v): comb(i, u)*comb(j, v)
             for u in range(i+1) for v in range(j+1)}

    def truncate(c, axis):
        return {p: val for p, val in c.items() if p[axis] <= s}

    a = truncate(coeff, 0)
    b = truncate(coeff, 1)
    both = truncate(a, 1)
    require(both == truncate(b, 0))
    require(truncate(a, 0) == a and truncate(b, 1) == b)
    for key, val in coeff.items():
        rem = val-a.get(key, 0)-b.get(key, 0)+both.get(key, 0)
        require(rem == (val if min(key) > s else 0))
print(f"Wilson full defect orders: {checks} exact checks passed")

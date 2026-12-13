"""Exact arithmetic tests for the prescribed-fiber pressure calculation."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, prod


count = 0


def check(value):
    global count
    if not value:
        raise AssertionError(count)
    count += 1


def scales():
    # Costs per site after dividing log integrals by V. Ignore factors
    # growing as powers of log beta only when the exponent gap is strict.
    motion = F(27, 100)
    box = F(103, 100)
    small = F(1, 5)
    costs = (box, 6-box-small, 5, 1+box, 4*motion, 2-motion)
    for cost in costs:
        check(cost > F(51, 50) > F(221, 220) > F(99, 100))
    check(4*motion == F(27, 25))
    check(20 > 4*4)
    for i in range(1, 24):
        n = 32*3**i
        for h in range(i+1):
            q = 3**h
            check(n % (2*q) == 0)
            # At most two boxes per segment per box length, four axes.
            check(4*32**4*(3**i//q+1)*q**4 <= 8*32**3*n*q**3)
        # Scale check for reciprocal logarithm displacements rho=N^-20.
        V = n**4
        R = V**2+100
        check(F(4*R, n**20) < F(1, 2))
        check(F(4*(2*R)**2, n**20) < 1)
    for x in range(64):
        for y in range(64):
            for h in range(0, 32, 3):
                # A perturbation <1 moves every retained mark into the
                # new retained set after lowering the threshold by one.
                if abs(x-y) < 3:
                    check((x if x >= 3*h else 0) <=
                          (y if y >= 3*max(h-1, 0) else 0)+abs(x-y))


def clipping():
    # Two slots per quartet. Truncate a clipped ratio at every exact zero.
    for u in (F(1, 3), F(1, 2), F(1)):
        for ell in range(1, 6):
            for values in combinations_with_replacement((0, F(1, 8), F(1, 3),
                                                         F(3, 4), 1), ell):
                slots = tuple(v for v in values for _ in range(2))
                cap = prod(max(u, v) for v in slots)
                for j in range(ell+1):
                    d = 2*j
                    loss = prod(max(F(1), u/v) if v else 100 for v in slots[d:])
                    for a in range(d+1):
                        product_after_deletion = prod(slots[a:])
                        check(u**d * product_after_deletion * loss <= cap)
                        if a == d and product_after_deletion:
                            check(cap == prod(max(u, v) for v in slots[:d]) *
                                  product_after_deletion * loss)
                    # Mark a subset of quartets directly.
                    coeff = [1]
                    for v in values:
                        coeff = [v*v*x+(1-v*v)*y
                                 for x, y in zip(coeff+[0], [0]+coeff)]
                    check(u**d*coeff[j]*loss <= comb(ell, j)*cap)
    for r in range(4, 68, 4):
        for j in range(r//4+1):
            # Total absolute multiplicity in the expansion in added pairs.
            check(sum(comb(r//2, a)*comb(r//2-a, 2*j-a)
                      for a in range(2*j+1)) == comb(r//2, 2*j)*2**(2*j))


def mul(x, y):
    t, i, j, k = x
    s, a, b, c = y
    return (t*s-i*a-j*b-k*c, t*a+i*s+j*c-k*b,
            t*b+j*s+k*a-i*c, t*c+k*s+i*b-j*a)


def inv(x):
    a, b, c, d = x
    return a, -b, -c, -d


def fibers():
    one = (1, 0, 0, 0)
    group = [one, (-1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0),
             (F(1, 2), F(1, 2), F(1, 2), F(1, 2))]
    for x, y, z, target in product(group, repeat=4):
        prefix = mul(mul(x, y), z)
        last = mul(inv(prefix), target)
        check(mul(prefix, last) == target)
        check(mul(last, inv(last)) == one)
        for g, h in product(group, repeat=2):
            # Frame dependence at interior sites cancels in the ordered word.
            q = mul(mul(mul(x, g), mul(mul(inv(g), y), h)), mul(inv(h), z))
            check(mul(q, last) == target)


if __name__ == "__main__":
    scales()
    clipping()
    fibers()
    print(f"overlap prescribed pressure: {count} exact assertions passed")

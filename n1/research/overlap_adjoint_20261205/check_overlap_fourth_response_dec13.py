"""Exact coefficients of moving complex readings in a physical mixture."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def divide(num, den):
    out = []
    for i, a in enumerate(num):
        out.append((a-sum(x*y for x, y in zip(den[1:i+1], out[::-1])))/den[0])
    return out


def coefficients(weights, f):
    # A complex polynomial is a pair of rational coefficient lists.
    z = list(map(sum, weights))
    lead = next((i for i, a in enumerate(z) if a), len(z))
    if lead == len(z):
        check(sum(abs(a) for w in weights for a in w) == 0)
        return [F(0)]*5
    d = [F(0)]*5
    direct = [F(0)]*5
    for values in zip(*f):
        # Direct series division of the conditional first moment, rebased.
        mass = [F(0)]*5
        first = [F(0)]*5
        second = [F(0)]*5
        for j, w in enumerate(weights[lead:]):
            if 2*j > 4:
                break
            mass[2*j] = sum(w)
            for a, v in zip(w, values):
                for l in range(5-2*j):
                    first[2*j+l] += a*v[l]
                    for t in range(5-2*j-l):
                        second[2*j+l+t] += a*v[l]*v[t]
        h = divide(first, mass)
        center = [sum(a*v[l] for a, v in zip(weights[lead], values))/z[lead]
                  for l in range(5)]
        check(h[0] == center[0] and h[1] == center[1])
        for i in range(5-2*lead):
            direct[i+2*lead] += second[i]-sum(first[l]*h[i-l] for l in range(i+1))
        # Formula (1) centered using the first nonvanishing physical law.
        for j, w in enumerate(weights[:3]):
            for a, v in zip(w, values):
                for l in range(5-2*j):
                    for t in range(5-2*j-l):
                        d[2*j+l+t] += a*(v[l]-center[l])*(v[t]-center[t])
        if lead == 0:
            a = sum(w*(v[0]-center[0]) for w, v in zip(weights[1], values))
            d[4] -= a*a/z[0]
    for i in range(5):
        check(d[i] == direct[i])
    return d


def moving():
    rng = Random(49831)
    sums = [F(0)]*5
    mass = [F(0)]*5
    totals = [0]*5
    for mask in product(range(4), repeat=4):
        for _ in range(9):
            w = [[F(rng.randrange(1, 7) if j & bit else 0, rng.randrange(1, 5))
                  for bit in (1, 2)] for j in mask]
            f = [[[F(rng.randrange(-5, 6), rng.randrange(1, 7)) for _ in range(5)]
                  for _ in range(2)] for _ in range(2)]
            leading = next((i for i, j in enumerate(mask) if j), 4)
            totals[leading] += 1
            d = coefficients(w, f)
            check(all(a == 0 for a in d[:2*leading]))
            if leading <= 2:
                check(d[2*leading] >= 0)
            for i in range(5):
                sums[i] += d[i]
            for j in range(3):
                mass[2*j] += sum(w[j])
            if mass[0]:
                c = divide(sums, mass)
                for i in range(5):
                    target = sums[i]/mass[0]
                    if i >= 2:
                        target -= mass[2]*sums[i-2]/mass[0]**2
                    if i == 4:
                        target += (mass[2]**2/mass[0]**3-mass[4]/mass[0]**2)*sums[0]
                    check(c[i] == target)
    check(all(totals))


def loss():
    for a, b, i in product(range(1, 18), range(1, 16), range(1, 25)):
        m = F((-1)**i, 2**i)
        z0, z1 = F(1, 2**a), F(1, 3**b)
        x = m*m
        z = z0+x*z1
        check(x*z1*z0/z == x*z1-x*x*z1*z1/z)
        check(x*z1*z1/z <= z1)
        check(abs(m)*z1*z1/z <= abs(m)*z1*z1/z0)
        check(((m*z1)**2)/z == x*z1*z1/z)
    for v, beta in product(range(1, 32), range(2, 15)):
        rho = F(1, beta**2*16*v)
        z = (1+rho**2*beta**2)**(3*v)-1
        check(z == sum(comb(3*v, j)*(rho*beta)**(2*j) for j in range(1, 3*v+1)))
        check(2*z <= F(1, beta))


if __name__ == "__main__":
    moving()
    loss()
    print("overlap fourth response:", count, "exact assertions passed")

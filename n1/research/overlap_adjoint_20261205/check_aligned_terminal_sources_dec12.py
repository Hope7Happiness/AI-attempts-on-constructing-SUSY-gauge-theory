"""Exact aligned interval, retained paths, contact and mass checks."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from random import Random

passed = 0
rng = Random(21703)


def check(condition):
    global passed
    assert condition
    passed += 1


def select_interval(b, a, widths):
    for j in range(len(widths)+1):
        D = b//a**(2*j)
        L = D//a
        if all(w <= L or w >= a*D for w in widths):
            return D, L
    raise AssertionError("pigeonhole")


for a in (3, 9, 27):
    for h in range(6):
        b = a**(2*h+2)
        for ws in combinations_with_replacement([a**k for k in range(2*h+3)], h):
            D, L = select_interval(b, a, ws)
            check(b % D == 0 and D == a*L and L*a**(2*h+2) >= b)
            check(all((L % w == 0) if w <= L else (a*D <= w and b % w == 0)
                      for w in ws))
            check(all(w <= L or F(D, w) <= F(1, a) for w in ws))


# Physical path per fine endpoint, with the coarsest digit transported first.
def path(root, endpoint, w):
    y = list(root)
    while w > 1:
        w //= 3
        for i in range(4):
            for _ in range(((endpoint[i]-y[i])//w)*w):
                yield i, tuple(y)
                y[i] += 1
    check(tuple(y) == endpoint)


# Random aligned ternary widths include those equal to an interval endpoint.
b, a = 3**6, 3
for ws in ((1, 3), (3, 9), (27, 1), (b, b), (b//3, b//9), (b, 3)):
    D, L = select_interval(b, a, ws)
    for w in ws:
        for _ in range(160):
            j = rng.randrange(a)
            left = b-D+j*L
            endpoint = tuple(rng.randrange(b) for _ in range(4))
            root = tuple(t//w*w for t in endpoint)
            mu = rng.randrange(4)
            traversed = list(path(root, endpoint, w))
            deleted = ((endpoint[mu] >= b-D) if w >= a*D
                       else (left <= endpoint[mu] < left+L))
            check(deleted or not any(i == mu and left <= y[mu] < left+L
                                     for i, y in traversed))
            check(len(traversed) == sum(x-y for x, y in zip(endpoint, root)))
            if w <= L:
                check((left <= root[mu] < left+L) == deleted)
        # With support weights chosen before the interval, some choice costs 1/a.
        if w <= L:
            weights = [rng.randrange(1, 20) for _ in range(b//w)]
            costs = [sum(weights[(b-D+j*L)//w:(b-D+(j+1)*L)//w]) for j in range(a)]
            check(a*min(costs) <= sum(weights))


for b in (3, 9, 27, 81):
    # Distinct tested copies have transverse separation at least three, even
    # with any two different coarse starts and translations through the wrap.
    for i, j, off in product(range(0, b, 3), range(0, b, 3), range(-2, 3)):
        x = (i-j+b*off) % (32*b)
        check(i == j or min(x, 32*b-x) >= 3)
    check(27*32**4*b*(b//3)**3 == (32*b)**4)


def contact(i):
    return (1-F(1, 3**i))/2


for i in range(31):
    check(contact(i+1) == F(1, 3)+contact(i)/3)
    for j in range(i, 32):
        # Mixed contact on nested normalized scalar blocks. Squaring the noise
        # coefficients removes the square-root dilation exactly.
        direct = sum(F(1, 3**(i-s+1)) for s in range(1, i+1))
        check(direct*direct/F(3**(j-i)) == contact(i)**2*F(3**i, 3**j))
        check(contact(i)**2*F(3**i, 3**j) <= F(1, 4))


# Normalized circle z=(1+i u)/(1+u^2), and its zero endpoint.
for b, m in product((3, 9, 27, 81), (F(1, 96), F(1, 3), F(1), F(7, 17))):
    c = (1-F(1, b))/2
    for z in [(F(0), F(0))]+[(F(1, 1+u*u), F(u, 1+u*u)) for u in range(-50, 51)]:
        x, y = z
        check(x*x+y*y == x)
        X, Y = m+(1-m)*x, (1-m)*y
        s = X*X+Y*Y
        check(s == m*m+(1-m*m)*x)
        check(X-s == m*(1-m)*(1-x))
        val = (c+X/(b*s))**2+(Y/(b*s))**2
        check((c+F(1, b))**2 <= val <= (c+1/(b*m))**2)

check(F(1, 880)+F(1, 440) < F(1, 220))
print(f"{passed} finite assertions passed")

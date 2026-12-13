"""Exact rational square-cost and shell checks for signed Wilson sources."""
from fractions import Fraction as Q
from itertools import product

checks = 0


def require(ok):
    global checks
    if not ok:
        raise ArithmeticError(checks)
    checks += 1


# Counts have jumps, including multiplicity at the two split points.
for k in range(2, 9):
    q = Q(1, 2**k)
    gap = q**3
    v = int(gap**-4)
    grid = [2**j*gap for j in range(3*k+2)]
    low = [x for x in grid if x <= q]
    for seed in range(19):
        mult = {}
        previous = 0
        for n, x in enumerate(grid):
            capacity = int(min(x*x, x**4+q**4)*v)
            mult[x] = (capacity-previous)*((n+seed) % 5)
            previous = capacity
        count = {x: sum(mult[y] for y in grid if y <= x) for x in low}
        total = sum(mult[x]/(x*x) for x in low)
        integral = sum(count[x]*(x**-2-y**-2) for x, y in zip(low, low[1:]))
        require(total == count[q]/q**2+integral)
        for x in low:
            require(count[x] <= 12*v*min(x**2, x**4+q**4))
            if x < q**2:
                require(count[x]*(x**-2-(2*x)**-2) <= 12*v)
            else:
                require(sum(mult[y]/y**2 for y in low if y > x) <= count[q]/x**2)
        require(total <= 24*v*(k+2))
        bands = [x for x in grid if x >= q]
        high = sum(mult[x]/(x*x) for x in grid if x > q)
        require(sum(sum(mult[y]/(y*y) for y in grid if x < y <= 2*x)
                    for x in bands) == high)
        require(sum((n+1)**2 for n in range(len(bands))) <= len(bands)**3)
        for x, y in zip(low, low[1:]):
            require(q**4*(x**-2-y**-2) == q**4*(y-x)*(y+x)/(x*y)**2)
for w in product(range(-3, 4), repeat=4):
    d = 2*max(x*x for x in w)
    require(sum(x**4 for x in w) <= d*d)
    for seed in range(4):
        a = [[(i*i-5*j+seed*i*j) % 11-5 for j in range(4)] for i in range(4)]
        full = sum(x*x for r in a for x in r)
        weighted = sum((w[i]*x*w[j])**2 for i, r in enumerate(a) for j, x in enumerate(r))
        require(4*weighted <= d*d*full)
print(f"Wilson diffuse sources: {checks} exact checks passed")

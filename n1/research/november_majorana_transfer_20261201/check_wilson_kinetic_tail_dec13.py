"""Rational checks for Wilson kinetic tails on balanced rectangles."""
from fractions import Fraction as Q
from itertools import product
from math import prod

checks = 0


def require(ok):
    global checks
    if not ok:
        raise ArithmeticError(checks)
    checks += 1


for side in range(2, 181):
    for r in range(2, side+1):
        n, rem = divmod(side, r)
        widths = [r]*(n-1) + [r+rem]
        require(sum(widths) == side)
        require(min(widths) >= r and max(widths) <= 2*r)
        require(n**4 * r**4 <= side**4)
        require(all(3*(w//2) >= w for w in widths))

for box in product(range(2, 11), repeat=4):
    r = min(box)
    count = prod(w//2 for w in box)
    sites = prod(box)
    require(81*count >= sites >= r**4)
    require(8*count*16 > sites)
    require(16*8*count >= sites)

# Energy bound via the line-variance identity with successive projections.
for dims in ((2, 2, 2, 2), (2, 3, 4, 3), (5, 3, 4, 4)):
    sites = list(product(*(range(w) for w in dims)))
    for seed in range(10):
        h = {x: Q((sum(a*(i+1) for i, a in enumerate(x))+seed)**2 % 17)
             for x in sites}
        mean = sum(h.values())/len(sites)
        variance = sum((v-mean)**2 for v in h.values())
        edges = 0
        losses = 0
        old = h
        for axis, width in enumerate(dims):
            def point(x, i):
                return x[:axis]+(i,)+x[axis+1:]

            new = {x: sum(old[point(x, i)] for i in range(width))/width
                   for x in sites}
            loss = sum((new[x]-old[x])**2 for x in sites)
            e = sum((h[x]-h[point(x, x[axis]+1)])**2
                    for x in sites if x[axis]+1 < width)
            require(loss <= width**2*e)
            losses += loss
            edges += e
            old = new
        require(variance == losses <= (2*min(dims))**2*edges)
        require(set(old.values()) == {mean})

require(16*Q(1, 32)**2 == Q(1, 64))
require(64*(Q(1, 4)-Q(1, 8))**2 == 1)
require(1024*2**6*64 == 2**22 and 2**3*(2*3-4) == 16)
for r in range(2, 47):
    s = Q(r**4, 16)
    for j in range(1, 41):
        k = j*s/41
        require(k/(s-k)+1 == s/(s-k))
        if k <= s/2:
            require(k/(s-k) <= 1)
for m in range(1, 129):
    for j in range(1, 9):
        require(2**m * Q(1, 2**(j+1))**(8*m) <= Q(1, 2**j)**(8*m))
print(f"Wilson kinetic tails: {checks} exact checks passed")

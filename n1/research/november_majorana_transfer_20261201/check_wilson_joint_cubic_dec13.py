"""Exact ordered cubic checks for both mass signs."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import comb, factorial

checks = 0


def require(ok):
    global checks
    if not ok:
        raise ArithmeticError(checks)
    checks += 1


def inversions(order):
    return sum(x > y for x, y in combinations(order, 2))


for l in range(6):
    k = l+1
    counts = [0]*3
    # Input labels 0..2 from B, 3..k+2 equations, k+3.. end ordinary.
    slots = (0, 1, 2)+tuple(range(k+3, k+3+l))
    for u, v in combinations(range(l+3), 2):
        kind = int(u >= 3)+int(v >= 3)
        paired = [i for i in range(l+3) if i not in (u, v)]
        for order in permutations(paired):
            word = []
            for j, i in enumerate(order):
                word.extend((3+j, slots[i]))
            word.extend((slots[u], slots[v]))
            require(len(set(word)) == len(word) == k+l+3)
            require((inversions(word)-inversions(order)
                     -3*k-k*(k-1)//2-u-v-1) % 2 == 0)
            counts[kind] += 1
    require(counts == [factorial(k)*t for t in (3, 3*l, comb(l, 2))])
    linear = (0,)+tuple(range(k+1, k+l+1))
    for order in permutations(linear):
        word = []
        for i, v in enumerate(order):
            word.extend((1+i, v))
        require((inversions(word)-inversions(order)-k-k*(k-1)//2) % 2 == 0)
    for h in range(11):
        power = Q(-1, 2)+Q(3*k, 2)+Q(5*l, 2)+4*h
        require(power == 4*(l+h)+1)
        require(power-4*(l+h+1) == -3)
        require(power-4*(l+h) == 1)
        require(power-4*(l+h+1)+4 == 1)
        for kind in (1, 2):
            if l >= kind:
                require(l-kind+h+1+kind == l+h+1)
                require(3-(2-kind)+(l-kind) == k)
require(4*3*(48+96)//4 == 432)
require(432*2 == 864 and 9*864 == 7776)
require(4*432 == 2*864)
require((3**3*(3*3-4), 1024*3**6) == (135, 746496))

# Nonnormal two-site accretive sandwich with arbitrary diagonal weights.
for n in range(1, 85):
    b, d, s = Q(n+1, 5), Q(n % 6+1, 4), Q(n-44, 13)
    det = b*d+s*s
    f, z = Q(2*n-1, 19), Q((-1)**n, 6)
    u, v = (d*f-s*z)/det, (s*f+b*z)/det
    require(b*u+s*v == f and -s*u+d*v == z)
    require(b*u*u+d*v*v <= f*f/b+z*z/d)
    require((abs(u)+abs(v))**2 <= (1/b+1/d)*(b*u*u+d*v*v))
    for i in range(9):
        x, y = Q(i-4, 9), Q(2*i, 17)
        require((x*u+y*v)**2 <= (x*x/b+y*y/d)*(f*f/b+z*z/d))
for n in (3, 6, 9, 12):
    for step in (-1, 0, 1):
        shifts = [(i+step) % n for i in range(n)]
        require(sorted(shifts) == list(range(n)))
        weights = [Q(1+i//3, 12) for i in range(n)]
        for length in range(n+1):
            loc = shifts[:length]
            profile = [Q((-1)**i*(i+1), 9) for i in range(n)]
            require(sum(abs(profile[i]) for i in loc)**2 <=
                    sum(1/weights[i] for i in loc)
                    * sum(weights[i]*profile[i]**2 for i in range(n)))
print(f"Wilson joint cubic: {checks} exact checks passed")

"""Exact finite checks of the interval expansion and high-slot inequalities."""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
from math import prod

count = 0


def check(x):
    global count
    assert x
    count += 1


for l in range(2, 30):
    h = Q(2*l-1, 2*((2*l)**(2*l+1)-1))
    a = [Q(0)]
    for j in range(2*l+1):
        a.append(2*l*a[-1]+2*h)
        B, M = a[-2:]
        check(M/2-l*B == h)
        check((M-B)/2 >= h)
        check(1-M/2 >= 0)
        check(1-l*B >= h)
    check(a[-1] == 1)
    if l <= 4:
        choices = product if l == 2 else combinations_with_replacement
        assignments = (choices(range(2*l+3), repeat=2*l) if l == 2
                       else choices(range(2*l+3), 2*l))
        for bands in assignments:
            gap = next(j for j in range(1, 2*l+2) if j not in bands)
            check(all(y < gap or y > gap for y in bands))
            check(a[gap]/2 - l*a[gap-1] == h)
            check((a[gap]-a[gap-1])/2 >= h)


def signs(perm):
    return (-1)**sum(x > y for i, x in enumerate(perm) for y in perm[i+1:])


def pairings(L):
    if not L:
        yield ()
    else:
        for j in range(1, len(L)):
            for rest in pairings(L[1:j]+L[j+1:]):
                yield (L[0], L[j])+rest


def pf(rows, slots, T):
    total = 0
    for p in pairings(slots):
        # Signs use the inherited relative order of the increasing sublist.
        total += signs(p)*prod(pair(rows[i], rows[j], T)
                               for i, j in zip(p[::2], p[1::2]))
    return total


def pair(u, v, T):
    return sum(a*T[i][j]*b for i, a in enumerate(u) if a
               for j, b in enumerate(v) if b)


for seed in range(1, 6):
    n, h = 6, 4
    T = [[(i-j)*(seed+i+j) for j in range(n)] for i in range(n)]
    # A dense real skew matrix with additional independent skew entries.
    for i in range(0, n, 2):
        T[i][i+1] += 7*seed
        T[i+1][i] -= 7*seed
    rows = [[((i+1)*(j+2)+seed*j*j) % 13-6 for j in range(n)] for i in range(h)]
    total = 0
    for slots in product(range(n), repeat=h):
        v = [[a if j == slots[i] else 0 for j, a in enumerate(row)]
             for i, row in enumerate(rows)]
        gap = next(j for j in range(1, 6) if j not in slots)
        low = [i for i in range(h) if slots[i] < gap]
        high = [i for i in range(h) if slots[i] > gap]
        total += pf(v, list(range(h)), T)
        kept = 0
        for p in pairings(list(range(h))):
            if all((i in low) == (j in low) for i, j in zip(p[::2], p[1::2])):
                kept += signs(p)*prod(pair(v[i], v[j], T)
                                      for i, j in zip(p[::2], p[1::2]))
        check(kept == signs(low+high)*pf(v, low, T)*pf(v, high, T))
    check(total == pf(rows, list(range(h)), T))
    check(total != 0)

for p in range(1, 10):
    for r in range(1, 4):
        u = [[(i+2*j) % 3-1 for j in range(r)] for i in range(p)]
        v = [[(3*i+j) % 5-2 for j in range(4)] for i in range(p)]
        sums = 0
        for eps in product((-1, 1), repeat=p):
            sums += sum(sum(e*v[i][a]*u[i][b] for i, e in enumerate(eps))**2
                        for a in range(4) for b in range(r))
        check(sums == 2**p*sum(sum(x*x for x in w)*sum(x*x for x in y)
                               for w, y in zip(u, v)))
check(1-Q(2, 3) == Q(2, 3)/2)
print("Overlap spectral interval rational checks passed:", count)

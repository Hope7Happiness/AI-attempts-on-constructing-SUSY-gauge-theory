"""Finite site counting and ordered transfer checks, with integer arithmetic."""
from itertools import product
from math import prod
from pathlib import Path
from fractions import Fraction as F


def check(result):
    global checks
    if not result:
        raise ArithmeticError(checks)
    checks += 1


def reflect(l, j):
    n = len(l)
    q = n//2
    left = [(j-i) % n for i in range(q)]
    right = [(j+i+1) % n for i in range(q)]
    fixed = [] if n % 2 == 0 else [(j-q) % n]
    check(sorted(left+right+fixed) == list(range(n)))
    a, b = [0]*n, [0]*n
    for x, y in zip(left, right):
        a[x] = a[y] = l[x]
        b[x] = b[y] = l[y]
    return a, b, fixed


def count(l):
    return sum(k >= 2 or (k == 1 and (l[i-1]+l[(i+1) % len(l)] > 0))
               for i, k in enumerate(l))


def tr_cyclic(l, block):
    # Positive T with off-diagonal entries. The signed C matrices are diagonal.
    p, q, r, s = 1, 0, 0, 1
    (x, y, z) = ((4, -1, 3), (3, 2, 5))[block]
    for k in l:
        v, w = ((1, 1), (2, -1), (-1, 1), (1, -2))[k]
        p, q, r, s = (p*v*x+q*w*y, p*v*y+q*w*z, r*v*x+s*w*y, r*v*y+s*w*z)
    return p+s


def thermal(l):
    return tr_cyclic(l, 0)+tr_cyclic(l, 1)


def signed(l):
    return tr_cyclic(l, 0)-tr_cyclic(l, 1)


checks = 0
check(Path(__file__).with_name('wilson_holonomy_reflection_dec20.md').is_file())
for n in range(3, 15):
    for l in product((0, 1), repeat=n):
        if count(l):
            continue
        total = sum(l)
        losses = gains = 0
        for j in range(n):
            a, b, fixed = reflect(l, j)
            f = sum(l[i] for i in fixed)
            check(sum(a)+sum(b) == 2*(total-f))
            check(count(a)+count(b) >= 2*(l[j]+l[(j+1) % n]))
            losses += f
            gains += l[j]+l[(j+1) % n]
        check(losses == total*(n % 2))
        check(gains == 2*total)
        if total:
            check(2*gains > 3*losses)

for n in range(3, 7):
    odd = thermal([0]*n)-signed([0]*n)
    check(odd > 0)
    for l in product(range(4), repeat=n):
        za, zp = thermal(l), signed(l)
        check(abs(za-zp) <= odd*prod(1+k for k in l))
        for j in range(n):
            a, b, fixed = reflect(l, j)
            f = sum(l[i] for i in fixed)
            d = prod(1+l[i] for i in fixed)
            check(sum(a)+sum(b) == 2*(sum(l)-f))
            check(thermal(a) >= 0 and thermal(b) >= 0)
            check(max(za*za, zp*zp) <= d*d*thermal(a)*thermal(b))

for delta in [F(1, 1024), F(1, 8000)]:
    check(16*delta < F(1, 48))
    for k in range(1, 500):
        check(delta+F(max(0, k-11), 288) >= k*min(delta/11, F(1, 288)))
for beta in [4, 9, 100, 10000]:
    for k in range(12, 76):
        check(F(k, 216*beta+k) >= F(1, 36*beta))
        for j in range(k+1):
            for out in range(abs(j-1), j+2, 2):
                check(k-1+out <= k+j)
                # Each decreased potential loses at most one factor q_k.
                drop = int(k >= 12) + int(12 <= j and j > out)
                check(drop <= 2)
                check((k+1)*(j+1) <= 4*k*(out+1))
print(f'PASS {checks} exact assertions')

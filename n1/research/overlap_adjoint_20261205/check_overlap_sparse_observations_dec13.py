"""Exact packing and original transport diagnostics, including spin signs."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import prod

count = 0


def check(x):
    global count
    assert x
    count += 1


def add(x, y, n, s=1):
    return tuple((u+s*v) % n for u, v in zip(x, y))


# All coarse translations, with arbitrary lists and designated words.
for n in (2, 3, 4, 5):
    sites = list(product(range(n), repeat=4))
    for step in (1, 3, 17):
        S = list(dict.fromkeys(sites[(i*step+3) % len(sites)]
                               for i in range(min(6, n**4))))
        for Y in S:
            forbidden = {add(y, Y, n, -1) for y in S}
            neighbors = forbidden | {add(Y, y, n, -1) for y in S}
            left = set(sites)
            T = []
            for t in sites:
                if t not in left:
                    continue
                T.append(t)
                left.difference_update(add(t, x, n) for x in neighbors)
            check(2*len(T)*len(S) >= len(sites) and not left)
            targets = {add(Y, t, n) for t in T}
            check(len(targets) == len(T))
            for t in T:
                check(targets.intersection({add(y, t, n) for y in S}) == {add(Y, t, n)})
            for b in (3, 9, 27):
                p = len(T)*(b//3)**3
                check(p*54*len(S)*b >= (n*b)**4)
                # Possible transverse offsets of two copies, including a wrap.
                for u in range(-b+3, b, 3):
                    if u:
                        check(min(abs(u), b-abs(u)) >= 3)

# An increasing path is a full concatenation in descending ternary width.
# Test every longitudinal coordinate including a translated temporal seam.
for b in (3, 9, 27, 81):
    N = 32*b
    for x in range(b):
        starts = []
        w = b
        while w > 1:
            w //= 3
            d = (x//w) % 3
            starts.extend(range(len(starts), len(starts)+w*d))
        check(starts == list(range(x)))
        for L in range(1, b):
            if x < b-L:
                check(all(y < b-L for y in starts))
        for shift in (0, N-1, N-b//2):
            seam = prod(-1 if (y+shift) % N == N-1 else 1 for y in starts)
            check(seam == (-1)**((x+shift)//N))
    for L in range(1, b):
        check(Q(L*b**3, b**4) == Q(L, b))
    for m in (Q(1), Q(1, N), Q(1, N**2)):
        c = (1-Q(1, b))/2
        check(0 <= c <= Q(1, 2))
        for i in range(8):
            check((m*b)**(-i)*m**i == Q(1, b**i))
            for l in range(i, 8):
                check(c**(l-i)/(b*m)**i <= (1+1/(b*m))**l)

# Exact proper signed permutation rotations in the adjoint. Their first
# moment vanishes. Their alternating cubic expectation need not vanish.
rotations = []
for p in permutations(range(3)):
    parity = (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])
    for s in product((-1, 1), repeat=3):
        if parity*prod(s) == 1:
            rotations.append([[s[i]*int(p[i] == j) for j in range(3)] for i in range(3)])
check(len(rotations) == 24)
for i, j in product(range(3), repeat=2):
    check(sum(R[i][j] for R in rotations) == 0)
    for k, l in product(range(3), repeat=2):
        check(sum(R[i][j]*S[k][l] for R in rotations for S in rotations) == 0)
check(sum(R[0][0]*R[1][1]*R[2][2] for R in rotations) == 4)

check(Q(1, 220)-Q(1, 880) == Q(3, 880))
check(Q(3, 880)/6 == Q(1, 1760))
check(1+4*Q(7, 6) == Q(17, 3))
for j in range(101):
    a = Q(j, 88000)
    L = 1+Q(1, 220)-Q(1, 880)
    k = a-Q(3, 880)
    check(k+L-1 >= 0)
    check(k <= -Q(2, 880))
    check(-a-Q(1, 880)+k-1 == -1-Q(1, 220))
print("Overlap sparse observation checks passed:", count)

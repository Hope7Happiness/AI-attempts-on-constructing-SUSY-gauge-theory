"""Finite checks of the cell and witness estimates, including overlaps."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

checks = 0


def check(value):
    global checks
    if not value:
        raise AssertionError(checks)
    checks += 1


def width(target, M):
    W = 1
    while W < target:
        W *= M
    return W


# A growing coefficient radius enters only at the last scale.
for M, r0 in product((2, 4, 8, 16, 32), (2, 3, 5, 8, 17, 37)):
    base = width(r0, M)
    check(r0 <= base < M*r0)
    for j in range(1, 257):
        W = width(max(j, base), M)
        check(W <= M*max(j, r0))
        a = j
        while W > base:
            W //= M
            a = (a+M-1)//M
            check(a <= W)
            check(2*a+r0 <= 3*W)
        check(a <= base)
        check((2*(2*a+r0)+1)**4 <= (4*M+3)**4*(1+r0)**4)
    # Count touched subbands exactly for a child in a parent
    # band with subband width base. Two moving mirrors double it.
    for offset in range(-8*base, (M+8)*base):
        lo = max(0, offset-3*base)
        hi = min(M*base-1, offset+3*base)
        touched = max(0, hi//base-lo//base+1)
        check(touched <= 8)

# All projections to regularly selected cells preserve the mean.
# A strictly long side gets no gauge indicator.
for n in (8, 16):
    for regular in (n-1, n):
        for v in (2, 5, 7):
            S = {q for q in product(range(regular), repeat=4)
                 if sum((j+1)*x for j, x in enumerate(q)) % v == 0}
            counts = [0, 0, 0]
            for cell in product(range(n), repeat=4):
                if max(cell) >= regular:
                    counts[2] += 1
                elif cell in S:
                    counts[1] += 1
                else:
                    counts[0] += 1
            check(sum(counts) == n**4)
            check(counts[1] == len(S))
            check(counts[0]+counts[1] == regular**4)
            check(counts[2] <= 4*n**3)
            check(F(n**4*counts[1], n**4) == len(S))

# Finite overlapping lists. Use log beta = 1 in the linear
# comparison and assign rational multiples to beta E / D.
faces = range(5)
sets = [frozenset(u) for sz in range(1, 4)
        for u in combinations(faces, sz)]
for F1, F2 in product(sets, repeat=2):
    third = frozenset((0, 1, 2))
    family = (F1, F2, third)
    B = max(sum(i in s for s in family) for i in faces)
    for energy in ((6, 2, 4, 1, 5), (0, 0, 1, 3, 0), (1, 2, 3, 4, 5)):
        hits = [s for s in family if sum(energy[i] for i in s) > 1+len(s)]
        for j in range(1, len(hits)+1):
            for chosen in combinations(hits, j):
                A = frozenset().union(*chosen)
                total = sum(map(len, chosen))
                check(B*sum(energy[i] for i in A) > j+total)
                check(len(A) <= total <= B*len(A))
                C0, C = 9, 31
                D = 16*B*max(C, 2*C0+4)
                check(C*len(A)+2*j*C0-F(D, 16*B)*(j+total) <= -4*j)

for k in range(13):
    for price in (F(1, 2), F(1, 5), F(1, 11)):
        # Witness choices are summed within a terminal integral.
        check(sum(comb(k, j)*price**(4*j) for j in range(k+1))
              == (1+price**4)**k)
        # Cell labels are summed after averaging log bounds.
        check(sum(price**sum(mask) for mask in product((0, 1), repeat=k))
              == (1+price)**k)

eps = F(1, 1760)
ell = F(1, 2)+eps
check((1+eps)/2-ell == -F(1, 3520))
check(8+2*(1+eps)+1 < 16)
check(4*ell-10 < 0)
check(4*ell-F(221, 220) < 1)
print("Wilson cell products:", checks, "exact checks")

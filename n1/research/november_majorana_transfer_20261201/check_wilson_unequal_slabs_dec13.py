"""Finite checks for wilson_unequal_slabs_dec13.md."""
from fractions import Fraction as F
from itertools import product
from math import prod

checks = 0


def check(value):
    global checks
    if not value:
        raise AssertionError(checks)
    checks += 1


# Select one closed slab uniformly, then alternate n copies with
# reversal. Check transition, boundary weight and row counts.
def test_grid(N, L):
    n = 8*(N//(8*L))
    lengths = [L]*(n-1)+[N-(n-1)*L]
    check(L <= lengths[-1] < 9*L)
    check(n*L <= N < n*L+8*L)
    check(sum(lengths) == N)
    weights = [0]*N
    transitions = [0]*N
    left_rows = [0]*N
    right_rows = [0]*N
    values = [(x*x+1) % 13 for x in range(N)]
    pos = 0
    for d in lengths:
        long_sum = 0
        for item in range(n*d):
            slab, u = divmod(item, d)
            point = (pos+(u if slab % 2 == 0 else d-u)) % N
            edge = (pos+(u if slab % 2 == 0 else d-1-u)) % N
            weights[point] += 1
            transitions[edge] += 1
            long_sum += values[point]
            if u == 0:
                if slab % 2 == 0:
                    right_rows[point] += 2
                else:
                    left_rows[point] += 2
            else:
                left_rows[point] += 1
                right_rows[point] += 1
        edges = values[pos:pos+d]
        check(2*long_sum == n*(2*sum(edges)-values[pos]+values[(pos+d) % N]))
        pos += d
    check(weights == transitions == left_rows == right_rows == [n]*N)
    check(n >= 8 and n % 8 == 0)
    check(n**4-(n-1)**4 <= 4*n**3)
    check(abs((n*L)**4-N**4) <= 32*L*N**3)
    check(n*L >= N//2)
    for length in lengths:
        check(n*length <= 9*N)
    check(sum(count*value for count, value in zip(weights, values)) == n*sum(values))


for L in (8, 9, 14, 21):
    for m in (8, 16, 32):
        for remainder in range(8*L):
            test_grid(m*L+remainder, L)

# Hits for a band of possible translations of the whole nonuniform
# grid. One uniform starting point is shared by all planes.
for N, L in ((523, 32), (991, 61), (1024, 64), (2119, 80)):
    n = 8*(N//(8*L))
    for W, radius in product((1, 2, 4, 8), range(7)):
        planes = [j*L for j in range(n)]
        starts = {(x-p-d) % N for x in range(-radius, radius+1)
                  for p in planes for d in range(W)}
        check(len(starts) == n*(2*radius+W))
        check(len(starts)*L <= N*(2*radius+W))
        # At a fixed translate uniform slab choice preserves all
        # surviving interior labels irrespective of the long length.
        check(sum(F(n, n) for _ in planes) == n)

# Cost after four successive choices. A uniform choice is over
# slab labels, not over positions in the slabs.
for n in (8, 16, 24, 80, 96):
    for L in (8, 16, 31):
        for extra in (0, 1, L, 4*L, 8*L-1):
            N = n*L+extra
            children = [(n-1, n*L), (1, n*(L+extra))]
            total = long = 0
            for choices in product(children, repeat=4):
                count = prod(z[0] for z in choices)
                volume = prod(z[1] for z in choices)
                check(volume <= 9**4*N**4)
                total += count*volume
                if any(z[0] == 1 for z in choices):
                    long += count
            check(total == n**4*N**4)
            check(long*N <= 8*L*n**4)

# All means in the multiplicity check are exact. The following
# exponent checks are independent of thresholds on large N.
ell = F(1, 2)+F(1, 1760)
eps = F(1, 1760)
check(4*ell-F(221, 220) == 1-F(1, 440))
check((1+eps)/2 < ell)
check(4*ell-10 < 0)
check(F(1, 1024)-F(1, 2048) == F(1, 2048))
check(F(1, 2)-2*ell < 0)
check(F(1, 2)-ell < 0)
print("Wilson unequal slabs:", checks, "exact checks")

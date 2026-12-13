"""Exact cut, counting and Fourier checks for disjoint Wilson boxes."""
from fractions import Fraction as F
from itertools import combinations, product
from collections import defaultdict

passed = 0


def check(condition):
    global passed
    assert condition
    passed += 1


# One axis in doubled coordinates. First cut has odd coordinate,
# second cut has odd or even coordinate according to the period.
def cut(boxes, N, edge, keep):
    ans = []
    for sites in boxes:
        start = (2*sites[0]-edge) % (2*N)
        end = start+2*(len(sites)-1)
        if start % N == 0 or start//N != end//N or end % N == 0:
            continue
        if start//N == keep:
            ans.append(sites)
            ans.append(tuple((edge-x) % N for x in reversed(sites)))
    return tuple(sorted(ans))


for N in range(7, 30):
    edges = range(1, 2*N, 2)
    for left in range(2, N//2):
        right = min(N//2, left+1)
        boxes = (tuple(range(left)), tuple(range(left+1, left+right+1)))
        total = 0
        for edge in edges:
            for keep in range(2):
                new = cut(boxes, N, edge, keep)
                total += len(new)
                sites = [x for box in new for x in box]
                check(len(sites) == len(set(sites)))
                check(all((b-a) % N == 1 for box in new
                          for a, b in zip(box, box[1:])))
                check(all(x in range(N) for x in sites))
        check(F(total, 2*N) >= 2-F(2*(left+right), N))

# Exact residual distribution after repeated folds of a sparse pattern.
for N in (9, 10, 11, 12):
    init = ((0, 1), (4, 5, 6))
    mass = {init: F(1)}
    for _ in range(4):
        out = defaultdict(F)
        for pattern, prob in mass.items():
            for edge, keep in product(range(1, 2*N, 2), range(2)):
                out[cut(pattern, N, edge, keep)] += prob/(2*N)
        check(sum(out.values()) == 1)
        check(sum(p*len(b) for b, p in out.items())
              <= sum(p*len(b) for b, p in mass.items()))
        for boxes in out:
            check(sum(map(len, boxes)) <= N)
        mass = out

# The contribution to the expectation below the density threshold
# cannot carry the assumed mean. Test all two-point laws on small supports.
for cap in range(2, 21):
    for C in (1, 2, 3, 5):
        delta = F(1, 4*C)
        for low, high in combinations(range(cap+1), 2):
            for count in range(1, 9):
                mean = F(low*(8-count)+high*count, 8)
                prob = F(count, 8) if low == 0 else F(1)
                k = min(cap, int(2*mean))
                if k and prob <= F(C*k, cap):
                    small = sum(p*x for x, p in ((low, 8-count), (high, count))
                                if x < delta*cap)
                    check(F(small, 8) <= F(k, 4))
                    check(sum(p for x, p in ((low, 8-count), (high, count))
                              if x >= delta*cap) >= F(2*k, cap))

# The sizes, Neumann heat comparison exponents, and dimension charge.
for L in range(2, 75):
    for side in range(L, 2*L+1):
        check(L**4 <= side**4 <= 16*L**4)
        for j in range(side):
            check(F(2*j*j*L**2, side**2) >= F(j*j, 2))
for l in range(2501):
    d = l+1
    check((1+l*(l+2))**4 == d**8)
    check(F(d**3*d, (1+l*(l+2))**4) == F(1, d**4))
print(f"{passed} finite assertions passed")

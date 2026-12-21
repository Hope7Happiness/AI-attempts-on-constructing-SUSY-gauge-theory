"""Integer tests of the semicircle construction and both induction cases."""
from itertools import combinations_with_replacement, product
from pathlib import Path
from random import Random


def check(ok):
    global count
    if not ok:
        raise ArithmeticError(count)
    count += 1


def balanced(points, N):
    n = len(points)
    # Perturb by (i+1)/(20n), preserving distinct entry/exit residues.
    unit = 20*n
    length = unit*N
    half = length//2
    pts = [u*unit+i+1 for i, u in enumerate(points)]
    jumps = {(u-d) % length: i for i, u in enumerate(pts) for d in (0, half)}
    check(len(jumps) == 2*n)
    p = (n+1)//2
    data = None
    for t, selected in jumps.items():
        before = [(u-t) % length < half for u in pts]  # at equality at t, still inside
        after = [0 < (u-t) % length <= half for u in pts]
        check(abs(sum(after)-sum(before)) == 1)
        if sum(after) == p and (n % 2 == 0 or after[selected]):
            data = (t, selected, after)
            break
    check(data is not None)
    t, selected, after = data
    start = (t//unit)*2+1  # doubled cut coordinate, always odd
    shifts, moved = [], []
    for x, keep in zip(points, after):
        y = (2*x-start) % (2*N)
        if 0 < y < N and keep or N < y < 2*N and not keep:
            delta = 0
        else:
            def right_side(delta):
                v = (y+2*delta) % (2*N)
                return 0 < v < N if keep else N < v < 2*N
            delta = next(z for z in (-1, 1, -2, 2) if right_side(z))
        shifts.append(delta)
        moved.append((y+2*delta) % (2*N))
    check(max(map(abs, shifts)) <= 2)
    check(all(x not in (0, N) for x in moved))
    check(all((v < N) == k for v, k in zip(moved, after)))
    check(min(abs(moved[selected]-v) for v in (0, N, 2*N)) <= 2)
    # The selected site belongs to the larger half for an odd count.
    for side in [False, True]:
        r = after.count(side)
        smin = int(after[selected] == side)
        check(2*r-smin <= n)
        if 2*r-smin == n:
            check(smin == n % 2)
    check(sum(after) in (n//2, n-n//2))


count = 0
check(Path(__file__).with_name('wilson_holonomy_groups_dec20.md').is_file())
for N in range(5, 13):
    for n in range(1, 6):
        for points in combinations_with_replacement(range(N), n):
            balanced(points, N)
rng = Random(270)
for N in [31, 32, 75, 128, 729, 1000]:
    for n in range(1, 23):
        for _ in range(12):
            balanced([rng.randrange(N) for _ in range(n)], N)
        balanced([0, N//2]*(n//2)+[0]*(n % 2), N)

for N in range(5, 32):
    # Start from mirrored positions measured in half steps.
    for x, y in combinations_with_replacement(range(1, N, 2), 2):
        pair = [x, y, 2*N-x, 2*N-y]
        dist = min(t % N for t in pair)
        slide = 2*((dist+1)//2-1)
        check(slide >= 0 and slide % 2 == 0)
        check([0 < t-slide < N for t in pair] == [True, True, False, False])
        check(min((t-slide) % N for t in pair) in (1, 2))
        for i, j in product(range(2), range(2, 4)):
            # An axial near neighbor across the mirror came from sites
            # no farther apart on the same side.
            x1, x2 = pair[i], 2*N-pair[j]
            axial = min(x1+x2, 2*N-x1-x2)
            check(abs(x1-x2) <= axial)

for K, k in product(range(100), range(1, 90)):
    check(144*2*K+287*k <= 287*(2*K+k))
    check(2*K+2*k <= 2*(2*K+k))
for n in range(2, 35):
    r, q = (n+1)//2, n//2
    for s, t in product(range(1, r+1), range(q+1)):
        a, b = 2*r-s, 2*q-t
        check(max(a, b) <= n)
        check(min(a, b) < n)
        if a == n:
            check(n % 2 == 1 and s == 1)
        if b == n:
            check(n % 2 == 0 and t == 0)
print(f'PASS {count} exact assertions')

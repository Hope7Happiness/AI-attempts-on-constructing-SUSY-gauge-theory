"""Exact finite tests of first crossings and exceptional cube costs."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random

count = 0


def check(value):
    global count
    assert value
    count += 1


def walk(deltas, ends, size, period, radius, target):
    # True entries of ends are Q steps. Joins have zero displacement.
    assert ends[-1] and sum(deltas) >= target and 0 <= target <= period
    b = sum(ends)
    first, starts = [], []
    x = 0
    for j, d in enumerate(deltas):
        starts.append(x)
        x += d
        next_level = (len(first)+1)*size
        if x >= next_level and next_level <= target:
            check(starts[-1] < next_level <= starts[-1]+size)
            first.append(j)
    check(len(first) == target//size)
    selected = {i for i in first if not ends[i]}
    rest = [i for i in range(len(ends)) if i not in selected and not ends[i]]
    selected.update(rest[:2])
    check((len(selected)+b-1)*size+abs(deltas[-1]) >= target)
    selected.add(len(ends)-1)
    if len(deltas) > 8:
        for site in set(starts[j] % period for j in selected):
            overlap = sum(min((starts[j]-site) % period,
                              (site-starts[j]) % period) <= 2*radius
                          for j in selected)
            check(overlap <= 3+2*(2+(4*radius+size)//size))


for length in range(1, 5):
    for seq in product(range(-2, 3), repeat=length):
        if sum(seq) < 0:
            continue
        for marks in product((False, True), repeat=length-1):
            for target in range(sum(seq)+1):
                walk(seq, marks+(True,), 2, 17, 3, target)

random = Random(270)
for size, ratio in product((2, 3, 7, 18), (1, 2, 6, 19)):
    period = 101*size+1
    for j in range(36):
        # Multiple full lifts, backward runs and a final short Q step.
        steps = [random.randint(-size, size) for _ in range(250)]
        steps += [size for _ in range(315)]+[j % size]
        marks = [random.randrange(5) == 0 for _ in steps]
        marks[-1] = True
        walk(steps, marks, size, period, size*ratio, period)
        walk(steps, marks, size, period, size*ratio, period//2)

# Rectangular lists of equal-size cubes with coincident centers and
# bounded overlap. Greedy packing on cyclic coordinates.
for p, r in product((17, 28, 33), (1, 2, 3)):
    for mult in (1, 2, 3):
        centers = [i for i in range(0, p, r+1) for _ in range(mult)]
        cubes = [{(i+j) % p for j in range(-r, r+1)} for i in centers]
        overlap = max(sum(i in c for c in cubes) for i in range(p))
        for seed in range(10):
            random.shuffle(cubes)
            used, size = set(), 0
            for cube in cubes:
                if not cube & used:
                    size += 1
                    used |= cube
            check(len(cubes) <= 3*overlap*size)
            check(size <= len(cubes))

# Fourth moments can be multiplied only with appropriate Holder powers.
for n in range(1, 22):
    tiny = F(1, 2**64)
    scale = F(2**10)
    terms = sum(comb(n, i)*scale**(4*i)*tiny**i for i in range(n+1))
    check(terms == (1+scale**4*tiny)**n)
    check(terms <= F(1001, 1000))
    check((F(1, 2)**4+scale**4*tiny)**n <= 1)

for i in range(21, 1025):
    sigma = F(1, i)
    A = max(10**8, 1000/sigma)
    gamma = F(1, 200000)
    check((1-8*sigma)*A-(1-3*sigma)*A+3 < -101)
    check((gamma-F(1, 50000))*A+3 < -101)
    check(2*A-30*A == -28*A)
    check(F(1, 40000) > gamma)
print(count, "exact assertions")

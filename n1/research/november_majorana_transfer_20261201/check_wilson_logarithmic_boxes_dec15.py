"""Exact support and cost checks with logarithmically many links per cube."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def faces(left, size):
    for i, j in combinations(range(4), 2):
        for x in product(*(range(a, a+size+int(k not in (i, j)))
                           for k, a in enumerate(left))):
            yield (i, j, x)


def sharing():
    for size in (1, 2, 3, 4):
        cells = []
        for origin in product((0, size), repeat=4):
            cell = set(faces(origin, size))
            test("cube", len(cell) == 6*size**2*(size+1)**2)
            cells.append(cell)
        weight = Counter(y for cell in cells for y in cell)
        test("shared_planes", max(weight.values()) == 4)
        # Extra translated cube with allowed overlap. A nonnegative
        # integer weighting on distinct faces verifies the union price.
        cells.append(set(faces((1, 1, 1, 1), size)))
        energy = {f: (f[0]+7*f[1]+sum(f[2])) % 13 for f in set.union(*cells)}
        costs = [sum(energy[f] for f in c) for c in cells]
        for offset in range(5):
            for stride in (1, 2, 3, 5):
                selected = range(offset, len(cells), stride)
                weight = Counter(f for j in selected for f in cells[j])
                b = max(weight.values())
                charge = sum(energy[f] for f in weight)
                test("union_upper", sum(costs[j] for j in selected) <= b*charge)
                test("union_lower", min(costs[j] for j in selected)*len(selected)
                     <= b*charge and b <= 5)


def moments():
    c2 = F(1, 2*6*4**4)
    for a, b, C3 in product((1, 10, 4*10**9), (1, 16, 3456), (20, 1000000)):
        D = 100*(a+100)
        T = ceil(b*(C3+4*D+1)/c2)
        test("threshold", C3-c2*T/b <= -4*D)
        test("fourth_power", 4*a-D+4 < -40)
        test("seminorm", a-F(D, 2)+4 <= -40)
        for j in range(1, 33):
            test("square_gain", -2*D*j+j <= -(2*D-2)*j)
            # Extra loss at most 1/4 of the occurrences and 1 per initial.
            test("root", 1-F(3, 4)*(D-1) <= -F(D, 2))
    test("short_floor", F(4, 8)-F(221, 220) < 0)
    test("large_failure", 2-F(221, 220) < 1)
    test("cost", F(5, 4)+1+2-7 == -F(11, 4))


def bands():
    for j, r0, hop in product(range(1, 15), (2, 7, 11, 44), (1, 2, 4)):
        B = 10*(hop+r0+2)
        width, small = B*(j+1)*2**j, B*j*2**(j-1)
        test("bands", width-2*small == B*2**j > 2*hop*2**(j-1)+2*r0+2)
        radius = hop*2**(j-1)+r0+1
        for x in (-radius, 0, small-1+radius, width-small-radius, width-1):
            hits = sum(int(y-radius <= x < y+small+radius)
                       for y in (0, width-small))
            test("exclusive", hits <= 1)
        for d in (2**(j-1)+1, 2**j):
            for l in {1, d//2, d-1}:
                for shift in (0, -hop*l, hop*l):
                    test("inside", abs(shift)+hop*(d-l)+r0 <= hop*d+r0)
    for links in (4, 31, 500):
        for crossed in range(links+1):
            for left in {0, (links-crossed)//2, links-crossed}:
                right = links-crossed-left
                test("mean", F((2*left+crossed)+(2*right+crossed), 2*links) == 1)


if __name__ == "__main__":
    sharing()
    moments()
    bands()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")

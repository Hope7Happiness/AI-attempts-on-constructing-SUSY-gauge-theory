"""Finite arithmetic for wilson_spatial_contacts_dec19.md, independent of fields."""
from fractions import Fraction as Q
from itertools import combinations, product

count = 0


def test(truth):
    global count
    if not truth:
        raise AssertionError(count)
    count += 1


def add(x, direction, length):
    return tuple((u+(i == direction)) % length for i, u in enumerate(x))


def row_rank_mod_two(rows):
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length()-1
            if i not in pivots:
                pivots[i] = row
                break
            row ^= pivots[i]
    return len(pivots)


def curls(length):
    axes = range(4)
    sites = list(product(range(length), repeat=4))
    edges = list(product(sites, axes))
    labels = {edge: i for i, edge in enumerate(edges)}
    faces = []
    internal = []
    free = set(range(len(edges)))
    for x, (i, j) in product(sites, combinations(axes, 2)):
        boundary = ((x, i), (add(x, i, length), j),
                    (add(x, j, length), i), (x, j))
        row = sum(1 << labels[e] for e in boundary)
        faces.append(row)
        if x[i]+1 == length or x[j]+1 == length:
            free.difference_update(labels[e] for e in boundary)
        else:
            internal.append(row)
    mask = sum(1 << j for j in free)
    # This finite dimension check is over the two-element field only.
    test(row_rank_mod_two(faces) == 3*(length**4-1))
    test(row_rank_mod_two(internal) ==
         4*(length-1)*length**3-length**4+1)
    test(len(free) == 4*(length-1)*(length-2)**3)
    test(row_rank_mod_two(row & mask for row in faces) ==
         row_rank_mod_two(row & mask for row in internal))
    test(row_rank_mod_two(faces)-row_rank_mod_two(
        row & mask for row in internal) <= len(edges)-len(free))
    test(2*row_rank_mod_two(faces)-2*row_rank_mod_two(internal)
         <= 2*(len(faces)-len(internal)))
    for x in sites:
        for i, j in combinations(axes, 2):
            if x[i] == length-1 or x[j] == length-1:
                continue
            test(add(add(x, i, length), j, length) ==
                 add(add(x, j, length), i, length))


def symbols():
    values = [Q(0), Q(1, 13), Q(1, 2), Q(1), Q(2), Q(3), Q(4)]
    for square in product(values, repeat=4):
        w = sum(square)/2
        f = w**2+sum(x*(1-x/4) for x in square)
        mixed = sum(x*y for x, y in combinations(square, 2))
        test(f == 2*w+mixed/2)
        for rho, lam in ((2, Q(5, 4)), (23, Q(7, 6))):
            value = rho*f-lam*w
            test(value == (2*rho-lam)*w+rho*mixed/2)
            test(0 <= value <= 9*rho*w)
            for n in (1, 5, 17):
                scaled = value/(96*rho)
                test(0 <= 1-(1-scaled)**(2*n) <= 2*n*scaled)


def scales():
    # H <= beta^(1/12), d=C H^(5/2)/sqrt(beta).
    width = Q(5, 24)-Q(1, 2)
    test(width < 0)
    test(2*width+Q(1, 2) == -Q(1, 12))
    test(4*width+1 == -Q(1, 6))
    for power in range(1, 16):
        h = (1 << power)**4
        d = Q(1, 1 << power)
        test(d*d == 1/(h*d*d))


if __name__ == "__main__":
    for length in (2, 3, 4, 5):
        curls(length)
    symbols()
    scales()
    print(f"Wilson spatial contacts: {count} exact checks passed.")

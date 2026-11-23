"""Exact center transformations and a flat adjoint sector with magnetic flux."""

from itertools import combinations, product


# Signed integers encode 1, i, j, k and their negatives in the unit quaternions.
TABLE = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))
PERIODS = (4, 3, 2, 2)
SITES = tuple(product(*(range(length) for length in PERIODS)))


def multiply(left, right):
    entry = TABLE[abs(left) - 1][abs(right) - 1]
    return entry if left * right > 0 else -entry


def inverse(value):
    return value if abs(value) == 1 else -value


def shift(site, axis, distance):
    dest = list(site)
    dest[axis] = (site[axis] + distance) % PERIODS[axis]
    return tuple(dest)


def rectangle(links, start, mu, nu, width, height):
    site, value = start, 1
    for axis, length in ((mu, width), (nu, height), (mu, -width), (nu, -height)):
        for _ in range(abs(length)):
            if length < 0:
                site = shift(site, axis, -1)
                value = multiply(value, inverse(links[site, axis]))
            else:
                value = multiply(value, links[site, axis])
                site = shift(site, axis, 1)
    assert site == start
    return value


def adjoint(value):
    return tuple(multiply(multiply(value, unit), inverse(value)) for unit in (2, 3, 4))


def check_center_action():
    links = {(x, k): (-1)**(x[k] + k) * (1 + (sum(x) + 3*k + x[k]) % 4)
             for x in SITES for k in range(4)}
    planes = tuple(combinations(range(4), 2))
    loops = {(x, i, j, w, h): rectangle(links, x, i, j, w, h)
             for x in SITES for i, j in planes
             for w, h in ((1, 1), (-1, 1), (1, -1), (-1, -1), (3, -3), (-2, 3), (5, 1))}
    for mu, period in enumerate(PERIODS):
        if period % 2:
            continue
        for nu in range(4):
            if nu == mu:
                continue
            transformed = {(x, k): v * ((-1)**x[mu] if k == nu else 1)
                           for (x, k), v in links.items()}
            assert all(adjoint(v) == adjoint(transformed[key]) for key, v in links.items())
            for (x, i, j, w, h), original in loops.items():
                sign = -1 if {i, j} == {mu, nu} and (w*h) % 2 else 1
                assert rectangle(transformed, x, i, j, w, h) == sign * original
    assert multiply(2, 3) == -multiply(3, 2)
    return len(loops)


def check_flux_sector():
    # Place i and j on the closing links of the first and second circles.
    links = {(x, k): k + 2 if k < 2 and x[k] == PERIODS[k] - 1 else 1
             for x in SITES for k in range(4)}
    plaquettes = {}
    for x in SITES:
        for i, j in combinations(range(4), 2):
            value = rectangle(links, x, i, j, 1, 1)
            seam = (i, j) == (0, 1) and all(x[k] == PERIODS[k] - 1 for k in (i, j))
            assert value == (-1 if seam else 1)
            assert adjoint(value) == (2, 3, 4)
            plaquettes[x, i, j] = value
    for x in SITES:
        for i, j, k in combinations(range(4), 3):
            cube = 1
            for normal, pair in ((i, (j, k)), (j, (i, k)), (k, (i, j))):
                cube *= plaquettes[(x,) + pair] * plaquettes[(shift(x, normal, 1),) + pair]
            assert cube == 1
    for z, t in product(range(PERIODS[2]), range(PERIODS[3])):
        flux = 1
        for x, y in product(range(PERIODS[0]), range(PERIODS[1])):
            flux *= plaquettes[(x, y, z, t), 0, 1]
        assert flux == -1
    rotations = tuple(adjoint(u) for u in (2, 3))
    characters = tuple(tuple(row[k] // (k + 2) for row in rotations) for k in range(3))
    assert characters == ((1, -1), (-1, 1), (-1, -1))
    return characters


if __name__ == "__main__":
    count = check_center_action()
    print(f"{count} oriented rectangles for each of nine periodic involutions passed.")
    print("Flat sector: plane flux -1, all cube products +1, adjoint characters", check_flux_sector())

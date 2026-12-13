"""Finite exact diagnostics for the whole first-coarse neighborhood proof."""

from fractions import Fraction as F
from itertools import product
from math import factorial, prod


counts = {}


def check(label, statement):
    if not statement:
        raise AssertionError(label)
    counts[label] = counts.get(label, 0) + 1


def quaternion(left, right):
    a, b, c, d = left
    w, x, y, z = right
    return (a*w-b*x-c*y-d*z, a*x+b*w+c*z-d*y,
            a*y+c*w+d*x-b*z, a*z+d*w+b*y-c*x)


def inverse_unit(value):
    return (value[0], -value[1], -value[2], -value[3])


def move(site, mu, amount, period):
    coordinate = site[mu] + amount
    sign = -1 if mu == 3 and (coordinate // period) % 2 else 1
    return site[:mu] + (coordinate % period,) + site[mu+1:], sign


def geometry():
    unit = (1, 0, 0, 0)
    # Four directions and two cells on every axis, with a signed time wrap.
    period = 6
    sites = list(product(range(period), repeat=4))
    roots = list(product(range(0, period, 3), repeat=4))
    tree = set()
    solved = set()
    partners = set()
    coarse = {}
    links = {}
    for origin in roots:
        for mu in range(4):
            nu = (mu+1) % 4
            end = move(origin, mu, 2, period)[0]
            neighbor = move(end, nu, 1, period)[0]
            solved.add((end, mu))
            partners.add((neighbor, mu))
            axis = (mu + sum(origin)//3) % 3
            value = (F(3, 5),) + tuple(F(4*(i == axis), 5) for i in range(3))
            coarse[origin, mu] = value
            links[end, mu] = value
            links[neighbor, mu] = inverse_unit(value)
            check("group", quaternion(value, inverse_unit(value)) == unit)
        for offsets in product(range(3), repeat=4):
            x = origin
            for mu, length in enumerate(offsets):
                for _ in range(length):
                    tree.add((x, mu))
                    x = move(x, mu, 1, period)[0]
    check("geometry", not ((tree & solved) | (tree & partners) | (solved & partners)))
    check("geometry", len(tree) == 80 * len(roots))
    check("geometry", len(partners) == len(solved) == 4 * len(roots))
    check("geometry", 4*len(sites)-len(tree)-len(solved) == 240*len(roots))
    check("group", quaternion(coarse[roots[0], 0], coarse[roots[0], 1]) !=
          quaternion(coarse[roots[0], 1], coarse[roots[0], 0]))
    for (origin, mu), value in coarse.items():
        x = origin
        word = unit
        for _ in range(3):
            check("geometry", (x, mu) not in partners)
            word = quaternion(word, links.get((x, mu), unit))
            x = move(x, mu, 1, period)[0]
        check("group", word == value)

    # Symbolic rows are sparse maps from arbitrary input sites to coefficients.
    # Use different diagonal entries for each solved start.
    for mu in range(4):
        nu = (mu+1) % 4
        diagonal = {x: i+1 for i, x in enumerate(sorted(x for x, k in solved if k == mu))}
        paired = {move(x, nu, 1, period)[0]: a for x, a in diagonal.items()}
        for x in sites:
            def row(path):
                position, sign = x, 1
                for step in path:
                    if step == 0:
                        sign *= diagonal.get(position, 0)
                    else:
                        position, seam = move(position, abs(step)-1,
                                              1 if step > 0 else -1, period)
                        sign *= seam
                return position, sign

            j, k = nu+1, mu+1
            check("shifts", row([j, k]) == row([k, j]))
            check("shifts", row([j, -j]) == (x, 1))
            out, sign = row([k])
            # Expand the two lattice differences in formula (4) independently.
            right = {}
            for multiplier, path in [(1, [j, -j, 0, k]), (-1, [-j, 0, k]),
                                      (-1, [-j, 0, k, j]), (1, [-j, 0, k])]:
                endpoint, weight = row(path)
                right[endpoint] = right.get(endpoint, 0) + multiplier * weight
            expected = sign * (diagonal.get(x, 0) - paired.get(x, 0))
            check("shifts", right.pop(out, 0) == expected and not any(right.values()))


def add(*matrices):
    return tuple(tuple(sum(entries) for entries in zip(*rows)) for rows in zip(*matrices))


def multiply(left, right):
    return tuple(tuple(sum(a*b for a, b in zip(row, column))
                       for column in zip(*right)) for row in left)


def inverse(matrix):
    (a, b), (c, d) = matrix
    det = a*d-b*c
    return ((F(d, det), F(-b, det)), (F(-c, det), F(a, det)))


def factorization():
    one = ((1, 0), (0, 1))
    for i, j in product(range(1, 12), repeat=2):
        free = ((F(1, i), 0), (0, F(1, i+1)))
        grad = ((F(-1, i), 0), (0, F(-1, i+1)))
        left_coeff = ((F(i, 101), F(1, 37)), (F(j, 257), 0))
        right_coeff = ((0, F(-i, 127)), (F(1, 211), F(j, 317)))
        error = ((F(1, 1024), 0), (0, F(-1, 1024)))
        left = multiply(multiply(right_coeff, grad), inverse(free))
        right = multiply(inverse(free), multiply(grad, left_coeff))
        cross = multiply(multiply(left, free), right)
        remainder = add(error, tuple(tuple(-v for v in row) for row in cross))
        middle = multiply(multiply(inverse(add(one, left)), remainder), inverse(add(one, right)))
        exact = add(free, multiply(grad, left_coeff), multiply(right_coeff, grad), error)
        check("factors", multiply(multiply(add(one, left), add(free, middle)),
                                  add(one, right)) == exact)
        check("factors", multiply(left, right) != multiply(right, left))


def interpolation():
    for n in range(2, 41):
        points = [F(1, 2)+F(i, 8*n) for i in range(n)]
        weights = [prod(-u/(t-u) for u in points if u != t) for t in points]
        upper = F((16*n)**(n-1), factorial(n-1))
        check("interpolation", sum(map(abs, weights)) <= upper <= 100**n)
        check("interpolation", 2*(n-1)*F(1, 8*n) < F(1, 4))
        for degree in range(n):
            check("interpolation", sum(a*t**degree for a, t in zip(weights, points))
                  == int(degree == 0))
        for pole in [8, 9, 23]:
            difference = F(1, pole) - sum(a/(pole-t) for a, t in zip(weights, points))
            check("interpolation", difference == F(1, pole)*prod(-t/(pole-t) for t in points))
            check("interpolation", abs(difference) <= F(1, 7**n))


def sweep():
    for n in (2, 3, 6):
        tree = set()
        interior = set()
        wraps = set()
        for x in product(range(n), repeat=4):
            for mu in range(4):
                if x[mu] == n-1:
                    wraps.add((x, mu))
                elif not any(x[mu+1:]):
                    tree.add((x, mu))
                else:
                    interior.add((x, mu))
        check("sweep", len(tree) == n**4-1)
        check("sweep", len(wraps) == 4*n**3)
        check("sweep", len(interior) == 3*n**4+1-4*n**3)
        prior = tree.copy()
        faces = set()
        for x, mu in sorted(interior, key=lambda edge: (-edge[1], sum(edge[0]))):
            nu = max(k for k in range(mu+1, 4) if x[k])
            y = move(x, nu, -1, n)[0]
            z = move(y, mu, 1, n)[0]
            check("sweep", {(y, mu), (y, nu), (z, nu)} <= prior)
            check("sweep", (y, mu, nu) not in faces)
            faces.add((y, mu, nu))
            prior.add((x, mu))


def constants():
    check("constants", 3 * 4 * 32 == 384 and 384*22 == 8448)
    check("constants", 3 * (4*64 + 16*32**2) < 2**16)
    check("constants", 4*(2**16+8448**2) < 2**29)
    check("constants", 2**29 * 14 < 2**48)
    check("constants", 4*156**2 == 97344)
    for i in range(1, 21):
        n = 32*3**i
        volume = n**4
        cells = volume // 81
        check("constants", F(4*3*cells-3*(cells-1), 2) == F(volume, 18)+F(3, 2))
        check("constants", F(9*volume+3, 2)-360*cells == F(volume, 18)+F(3, 2))
        check("constants", 2*int(720*cells//2) == 720*cells)
    # Full four-dimensional free Wilson scalar identity for rational unit phases.
    for ratios in product([F(0), F(1, 3), F(1), F(2)], repeat=4):
        laps = [2*t*t/(1+t*t) for t in ratios]
        sines = [2*t/(1+t*t) for t in ratios]
        check("constants", (sum(laps)-1)**2 + sum(t*t for t in sines) ==
              1 + 2*sum(laps[i]*laps[j] for i in range(4) for j in range(i)))


if __name__ == "__main__":
    geometry()
    factorization()
    interpolation()
    sweep()
    constants()
    print("Exact checks passed", sum(counts.values()), counts)

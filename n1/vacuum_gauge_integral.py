"""Exact tree fillings, the constrained gauge Hessian and the adjoint Gaussian moment."""

from collections import Counter
from itertools import combinations, permutations, product
from math import factorial

from sympy import Matrix, Rational, diff, exp, integrate, log, ones, oo, pi, sqrt, symbols, zeros


AXES = range(4)
CELL = tuple(product(range(3), repeat=4))


def move(point, axis, step=1):
    return tuple(value + (step if i == axis else 0) for i, value in enumerate(point))


def reduce_cell(point):
    return tuple(value % 3 for value in point)


def tree_path(point):
    return [i + 1 for i, value in enumerate(point) for _ in range(value)]


def edge_chain(word, start=(0, 0, 0, 0)):
    terms = Counter()
    point = start
    for instruction in word:
        axis = abs(instruction) - 1
        sign = 1 if instruction > 0 else -1
        end = move(point, axis, sign)
        terms[point if sign == 1 else end, axis] += sign
        point = end
    return terms, point


def boundary_terms(point, mu, nu):
    return (((point, mu), 1), ((move(point, mu), nu), 1),
            ((move(point, nu), mu), -1), ((point, nu), -1))


def check_tree_fillings():
    forest = set()
    fixed = set()
    max_row = 0
    column_counts = Counter()
    for x in CELL:
        if any(x):
            last = max(i for i in AXES if x[i])
            forest.add((move(x, last, -1), last))
    for axis in AXES:
        fixed.add((move((0, 0, 0, 0), axis, 2), axis))
    assert len(forest) == 80 and len(fixed) == 4 and not (forest & fixed)
    forced = forest | fixed
    for x in CELL:
        for axis in AXES:
            if (x, axis) in forced:
                continue
            target = move(x, axis)
            back = [-s for s in reversed(tree_path(reduce_cell(target)))]
            word = tree_path(x) + [axis + 1] + back
            if target[axis] == 3:
                word += [-(axis + 1)] * 3
            original, endpoint = edge_chain(word)
            assert not any(endpoint) and len(word) <= 20
            surface = Counter()
            for j in range(1, len(word)):
                k = j
                while k > 0 and abs(word[k-1]) > abs(word[k]):
                    a, b = word[k-1:k+1]
                    _, corner = edge_chain(word[:k-1])
                    for step in (a, b):
                        if step < 0:
                            corner = move(corner, -step - 1, -1)
                    # Axes before the swap are in decreasing order.
                    surface[corner, abs(b)-1, abs(a)-1] += -1 if a*b > 0 else 1
                    word[k-1], word[k] = b, a
                    k -= 1
            sorted_chain, _ = edge_chain(word)
            assert not any(sorted_chain.values())
            boundary = Counter()
            for (p, i, j), value in surface.items():
                for edge, sign in boundary_terms(p, i, j):
                    boundary[edge] += sign * value
                column_counts[reduce_cell(p), i, j] += abs(value)
            assert not any((original[key] - boundary[key]) for key in original.keys() | boundary.keys())
            unfixed_edges = Counter()
            for (p, i), value in original.items():
                if (reduce_cell(p), i) not in forced:
                    unfixed_edges[reduce_cell(p), i] += value
            assert {edge: v for edge, v in unfixed_edges.items() if v} == {(x, axis): 1}
            max_row = max(max_row, sum(map(abs, surface.values())))
    assert 0 < max_row <= 190
    return forced, max_row, max(column_counts.values())


def check_wilson_response(forced):
    # Exact Green function for the three transverse fine axes on the 3^3 torus.
    transverse = tuple(product(range(3), repeat=3))
    index = {point: i for i, point in enumerate(transverse)}
    laplace = zeros(27)
    for point, row in index.items():
        laplace[row, row] = 6
        for axis in range(3):
            for step in (-1, 1):
                laplace[row, index[reduce_cell(move(point, axis, step))]] -= 1
    projector = ones(27) / 27
    green = ((laplace + projector).inv() - projector)[:, 0]
    direct = sum(Rational(1, 3 * sum(v != 0 for v in n)) for n in transverse if any(n)) / 81
    assert green[0] / 3 == direct == Rational(44, 729)

    for source in AXES:
        field = {}
        for x in CELL:
            transverse_site = tuple(v for i, v in enumerate(x) if i != source)
            for axis in AXES:
                field[x, axis] = (green[0] - green[index[transverse_site]]) / 3 if axis == source else 0
        # Pass to the actual tree coordinates by an exact periodic gradient.
        gauge = {(0, 0, 0, 0): 0}
        for x in CELL[1:]:
            last = max(i for i in AXES if x[i])
            parent = move(x, last, -1)
            gauge[x] = gauge[parent] - field[parent, last]
        for x, axis in field:
            field[x, axis] += gauge[reduce_cell(move(x, axis))] - gauge[x]
        assert all(field[edge] == 0 for edge in forced)

        gradient = Counter()
        for x in CELL:
            for i, j in combinations(AXES, 2):
                derivative = [((reduce_cell(p), axis), sign)
                              for ((p, axis), sign) in boundary_terms(x, i, j)]
                curl = sum(sign * field[edge] for edge, sign in derivative)
                for edge, sign in derivative:
                    gradient[edge] += sign * curl
        for (x, axis) in field.keys() - forced:
            assert gradient[x, axis] == (Rational(1, 81) if axis == source else 0)
        for axis in AXES:
            mean = Rational(1, 81) * sum(field[x, axis] for x in CELL)
            assert mean == (direct if axis == source else 0)
    return direct


def check_gram_moment():
    # Independent centered unit normals enter a 3x3 minor once per column.
    contributions = 0
    for rows in combinations(AXES, 3):
        for first, second in product(permutations(rows), repeat=2):
            if all(i == j for i, j in zip(first, second)):
                contributions += 1  # both determinant signs then agree
    assert contributions == 4 * factorial(3)
    return 4 * contributions


def check_general_coarse_mean():
    # The Gaussian expectation on a polynomial is its terminating heat series.
    # Check each coefficient on all twelve independent mean coordinates.
    entries = symbols("x0:12")
    mean = Matrix(4, 3, entries)
    gram = mean.T * mean
    determinant = gram.det().expand()
    second_elementary = ((gram.trace()**2 - (gram * gram).trace()) / 2).expand()

    def half_laplacian(polynomial):
        return sum(diff(polynomial, entry, 2) for entry in entries).expand() / 2

    assert (half_laplacian(determinant) - 2 * second_elementary).expand() == 0
    assert (half_laplacian(second_elementary) - 6 * gram.trace()).expand() == 0
    assert half_laplacian(gram.trace()) == 12


def check_mass_bound():
    radius = symbols("j", positive=True)
    assert ((2*radius+1)**4 - (2*radius-1)**4).expand() == 64*radius**3 + 16*radius
    x = symbols("x", positive=True)
    gaussian = integrate(((1+x)**3).expand()*exp(-x*x), (x, 0, oo))
    assert gaussian == 2 + 5*sqrt(pi)/4
    assert 80 * 6 * (1 + integrate(x**-3, (x, 1, oo))) == 720
    sites, constant = symbols("N K", positive=True)
    coupling_squared = constant / log(sites)
    mass_log = 2 * log(sites)
    bound = coupling_squared * (1 + (coupling_squared**2 + sites**-4)*mass_log)
    assert (bound - constant/log(sites) - 2*constant**3/log(sites)**2 - 2*constant/sites**4).expand() == 0
    # Fundamental plaquette energy is counted once for each of the six planes.
    edges_used = Counter()
    for site in CELL:
        for i, j in combinations(AXES, 2):
            for (p, axis), _ in boundary_terms(site, i, j):
                edges_used[reduce_cell(p), axis] += 1
    assert len(edges_used) == 4 * len(CELL) and set(edges_used.values()) == {6}


if __name__ == "__main__":
    forced, row_bound, column_bound = check_tree_fillings()
    assert (row_bound, column_bound) == (18, 36)
    variance = check_wilson_response(forced)
    moment = check_gram_moment()
    check_general_coarse_mean()
    check_mass_bound()
    print("240 tree-gauge links: every integer plaquette filling verified, absolute row/column bounds",
          row_bound, column_bound)
    print("Four exact 240-coordinate constrained Wilson responses; one-cell variance", variance)
    print("Leading normalized Majorana coefficient:", moment, "* (sigma^2/V_c)^3")
    print("General coarse mean: all coefficients of 4(det Q + 2 nu e2(Q) + 6 nu^2 tr Q + 24 nu^3) passed.")
    print("Massive physical limit: integer shell 64j^3+16j, heat bound 720/s^2, six plaquettes per link.")

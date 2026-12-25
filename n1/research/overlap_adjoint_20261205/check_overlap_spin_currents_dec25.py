"""Exact E01 rectangular ranks and E04 site-space derivative, standard library.

All entries up to the final common radical of E04 are Gaussian integers.
The E01 ranks use fraction-free operations on the real cubic coordinates.
"""
from itertools import combinations, combinations_with_replacement, permutations, product
from math import gcd
from typing import NamedTuple


class Gaussian(NamedTuple):
    re: int
    im: int = 0

    def __add__(self, other):
        if isinstance(other, int):
            return Gaussian(self.re + other, self.im)
        return Gaussian(self.re + other.re, self.im + other.im)

    __radd__ = __add__

    def __neg__(self):
        return Gaussian(-self.re, -self.im)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if isinstance(other, int):
            return Gaussian(self.re * other, self.im * other)
        return Gaussian(self.re * other.re - self.im * other.im,
                        self.re * other.im + self.im * other.re)

    __rmul__ = __mul__

    def conjugate(self):
        return Gaussian(self.re, -self.im)


def check(ok, message):
    if not ok:
        raise AssertionError(message)


ONE, I, ZERO = Gaussian(1), Gaussian(0, 1), Gaussian(0)
AXES = tuple(range(4))
# Nonzero column and value of each row, in the basis of verify_overlap.
GAMMA = (
    ((3, -I), (2, -I), (1, I), (0, I)),
    ((3, -ONE), (2, ONE), (1, ONE), (0, -ONE)),
    ((2, -I), (3, I), (0, I), (1, -I)),
    ((2, ONE), (3, ONE), (0, ONE), (1, ONE)),
)
CHIR = (1, 1, -1, -1)
CHARGE = ((1, -ONE), (0, ONE), (3, ONE), (2, -ONE))


def rank(rows):
    basis = {}
    for row in rows:
        while any(row):
            j = next(i for i, x in enumerate(row) if x)
            if j not in basis:
                div = gcd(*row)
                basis[j] = [x // div for x in row]
                break
            pivot = basis[j]
            row = [pivot[j] * x - row[j] * y for x, y in zip(row, pivot)]
    return len(basis)


def blade_entry(labels, row, column, charged=False):
    val = ONE
    if charged:
        row, val = CHARGE[row]
    for axis in labels:
        row, factor = GAMMA[axis][row]
        val = val * factor
    return val if row == column else ZERO


def cubic(labels):
    coeff = []
    for i, j in product(AXES, repeat=2):
        check(blade_entry(labels, i, j, True) == blade_entry(labels, j, i, True),
              "Majorana symmetrization")
    for out in AXES:
        for i, j, k in combinations_with_replacement(AXES, 3):
            val = sum(blade_entry(labels, u, v, True) * blade_entry(labels, out, w)
                      for u, v, w in ((i, j, k), (i, k, j), (j, k, i)))
            check(not val.im, "real cubic coordinate")
            coeff.append(val.re)
    return coeff


def mixing():
    planes = list(combinations(AXES, 2))
    jets = list(product(AXES, planes))
    blades = [(axis,) for axis in AXES] + planes
    tensors = {blade: cubic(blade) for blade in blades}

    def move(p, labels):
        return tuple(sorted(p[j] for j in labels))

    def dimension(group, items, act):
        # Average the trace of the permutation action.
        count = sum(act(p, item) == item for item in items for p in group)
        check(count % len(group) == 0, "orbit count")
        return count // len(group)

    expected = {
        "abcd": (16, 6, 24, 5, 13, 16),
        "aabc": (32, 4, 14, 3, 9, 8),
        "aabb": (64, 3, 8, 2, 6, 4),
        "aaab": (96, 2, 6, 1, 5, 2),
        "aaaa": (384, 1, 2, 0, 2, 0),
    }
    for lengths, target in expected.items():
        group = [p for p in permutations(AXES)
                 if all(lengths[j] == lengths[p[j]] for j in AXES)]
        plane_dim = dimension(group, planes, move)
        jet_dim = dimension(group, jets, lambda p, x: (p[x[0]], move(p, x[1])))
        sums = {blade: [sum(col) for col in zip(*(tensors[move(p, blade)] for p in group))]
                for blade in blades}
        cubic_dim = rank(sums.values())

        def relation(terms, axis=None):
            # B=-A after the ordinary divergence. The nonzero g^2/4 is
            # absorbed by an invertible scaling of the cubic block for rank only.
            row = [0] * len(jets)
            for p in group:
                for weight, j, plane in terms:
                    row[jets.index((p[j], move(p, plane)))] += weight
            return row + ([0] * 80 if axis is None else [-x for x in sums[(axis,)]])

        rel = [relation([(1, j, tuple(k for k in triple if j != k)) for j in triple])
               for triple in combinations(AXES, 3)]
        rel.extend(relation([(1 if j in pl else -1, j, pl) for j in AXES])
                   for pl in planes)
        rel.extend(relation([(1, j, (j, k)) for j in AXES if j != k], k) for k in AXES)
        loss = rank(rel)
        result = (16 * len(group), plane_dim, jet_dim, cubic_dim, loss,
                  jet_dim + cubic_dim - loss)
        check(result == target, (lengths, result))
        print("E01", lengths, *result)


SITES = tuple(product((0, 1), repeat=4))
SLOTS = tuple(product(SITES, AXES, range(3)))


def adjacent(x, j):
    return x[:j] + (1 - x[j],) + x[j + 1:]


def wilson(v):
    # At the identity each signed direction shift has adjoint equal to its negative.
    out = {}
    for x, i, color in SLOTS:
        val = 3 * v[x, i, color]
        for j in AXES:
            k, g = GAMMA[j][i]
            val += (1 - 2 * x[j]) * g * v[adjacent(x, j), k, color]
        out[x, i, color] = CHIR[i] * val
    return out


def twice_derivative(v, base):
    # Twice the derivative of the Hermitian Wilson kernel on one link of axis 1.
    out = dict.fromkeys(SLOTS, ZERO)
    y = adjacent(base, 0)
    seam = 1 - 2 * base[0]
    for x, other, diag in ((base, y, -1), (y, base, 1)):
        for i, (k, g) in enumerate(GAMMA[0]):
            for color, gen in ((0, -1), (1, 1)):
                out[x, i, color] = (CHIR[i] * seam * gen *
                                    (diag * v[other, i, 1-color] + g * v[other, k, 1-color]))
    return out


def derivative():
    for j, slot in enumerate(SLOTS):
        e = dict.fromkeys(SLOTS, ZERO)
        e[slot] = ONE
        he = wilson(e)
        check(wilson(he) == {p: 13 * e[p] for p in SLOTS}, ("H square", j))
        check(all((CHIR[i] + CHIR[slot[1]]) * he[x, i, c] == 6 * e[x, i, c]
                  for x, i, c in SLOTS), ("anticommutator", j))
    phase = {x: (ONE, I, -ONE, -I)[sum(x) % 4] for x in SITES}
    v = {(x, i, c): phase[x] if (i, c) == (2, 1) else ZERO for x, i, c in SLOTS}
    hv = wilson(v)

    def project(w):
        # Row u^T C chir, omitting the two Fourier normalizers 1/4.
        k, factor = CHARGE[0]
        return sum(phase[x].conjugate() * factor * CHIR[k] * w[x, k, 0] for x in SITES)

    check(project(v) == project(hv) == ZERO, "vanishing two-source coefficient")
    total = ZERO
    for x in SITES:
        direct = twice_derivative(v, x)
        triple = wilson(twice_derivative(hv, x))
        # -u^T C chir (13 H' - H H' H) v / (104 sqrt(13)).
        # Restore both Fourier normalizers and divide the doubled derivative by 2.
        numerator = project(triple) - 13 * project(direct)
        check(numerator * 832 == 3 * (ONE - I) * (104 * 16 * 2), ("link", x, numerator))
        total += numerator
    check(total * 52 == 3 * (ONE - I) * (104 * 16 * 2), "uniform direction")
    print("E04 192 columns, 16 individual derivatives 3(1-i)/(832 sqrt(13))")


if __name__ == "__main__":
    mixing()
    derivative()

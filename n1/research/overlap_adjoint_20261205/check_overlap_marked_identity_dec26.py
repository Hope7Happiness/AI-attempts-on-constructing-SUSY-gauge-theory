"""Finite checks for overlap_marked_identity_dec26.md.

Marked source functionals on small Grassmann algebras, with left derivatives.
Run: python3 -I -B -W error check_overlap_marked_identity_dec26.py
"""

import math
from fractions import Fraction
from itertools import combinations

import numpy as np

COUNT = 0
RNG = np.random.default_rng(20261226)
SOURCES, MARKS = 4, 3
# generators: sources 0-3, classical field 4-7, marks 8-10, the two halves of g 11-12, letters 13-16
CLASSICAL, MARK, GAUGE, LETTER = SOURCES, 2 * SOURCES, 2 * SOURCES + MARKS, 2 * SOURCES + MARKS + 2
LETTERS = 4
SIGMA = np.array([[0.0, 1.0], [-1.0, 0.0]])
CHARGE = np.kron(np.diag([1.0, -1.0]), SIGMA)                     # skew and orthogonal


def check(condition, text):
    global COUNT
    COUNT += 1
    if not condition:
        raise AssertionError(text)


class Form:
    """An element of the Grassmann algebra: a dictionary from bit masks to numbers."""

    __slots__ = ('part',)

    def __init__(self, part=None):
        self.part = part or {}

    def __add__(self, other):
        other = other if isinstance(other, Form) else Form({0: other})
        out = dict(self.part)
        for mask, value in other.part.items():
            out[mask] = out.get(mask, 0) + value
        return Form(out)

    def __neg__(self):
        return self * -1

    def __sub__(self, other):
        return self + other * -1

    def __mul__(self, other):
        if not isinstance(other, Form):
            return Form({mask: value * other for mask, value in self.part.items()})
        out = {}
        for left, value in self.part.items():
            for right, factor in other.part.items():
                if left & right:
                    continue
                crossings, rest = 0, left >> 1
                while rest:
                    crossings += (rest & right).bit_count()
                    rest >>= 1
                out[left | right] = out.get(left | right, 0) + (-1) ** crossings * value * factor
        return Form(out)

    def body(self):
        return self.part.get(0, 0)

    def size(self):
        return max([abs(value) for value in self.part.values()] or [0.0])

    def left(self, index):
        """The left derivative."""
        bit = 1 << index
        return Form({mask ^ bit: (-1) ** (mask & (bit - 1)).bit_count() * value
                     for mask, value in self.part.items() if mask & bit})

    def without(self, indices):
        """The value at zero of some generators."""
        block = sum(1 << index for index in indices)
        return Form({mask: value for mask, value in self.part.items() if not mask & block})


def one(value=1.0):
    return Form({0: value})


def generator(index):
    return Form({1 << index: 1.0})


def total(items):
    out = Form()
    for item in items:
        out = out + item
    return out


def nilpotent(form):
    return Form({mask: value for mask, value in form.part.items() if mask})


def series(form, coefficient):
    """The power series with these coefficients at the nilpotent part of an even element."""
    out, power, order = one(coefficient(0)), one(), 0
    while True:
        power, order = power * form, order + 1
        power = Form({mask: value for mask, value in power.part.items() if value})
        if not power.part:
            return out
        out = out + power * coefficient(order)


def exponential(form):
    return series(nilpotent(form), lambda k: 1 / math.factorial(k)) * math.exp(form.body())


def logarithm(form):
    body = form.body()
    return series(nilpotent(form) * (1 / body), lambda k: (-1) ** (k + 1) / k if k else 0.0) + math.log(body)


def inverse(form):
    body = form.body()
    return series(nilpotent(form) * (1 / body), lambda k: (-1.0) ** k) * (1 / body)


def substitute(form, images):
    """Replace the source generators by odd elements."""
    out = Form()
    for mask, value in form.part.items():
        term = one(value)
        for index in range(SOURCES):
            if mask >> index & 1:
                term = term * images[index]
        out = out + term * Form({mask >> SOURCES << SOURCES: 1.0})
    return out


ETA = [generator(i) for i in range(SOURCES)]
PHI = [generator(CLASSICAL + i) for i in range(SOURCES)]
TAU = [generator(MARK + i) for i in range(MARKS)]
STEP = generator(GAUGE) * generator(GAUGE + 1)                      # an even parameter with square zero
LAMBDA = [generator(LETTER + i) for i in range(LETTERS)]
TOP = sum(1 << LETTER + i for i in range(LETTERS))


def integrate(form):
    return Form({mask ^ TOP: value for mask, value in form.part.items() if mask & TOP == TOP})


def polynomial(degrees, scale=1.0):
    """A random polynomial in the letters."""
    out = Form()
    for degree in degrees:
        for chosen in combinations(range(LETTERS), degree):
            term = one(scale * RNG.normal())
            for index in chosen:
                term = term * LAMBDA[index]
            out = out + term
    return out


def legendre(z):
    """W, the inverse source, Gamma and the inverse Hessian, by the iteration of the source amputation, section 3."""
    w = logarithm(z) - logarithm(z.without(range(SOURCES)))
    field = [w.left(j) for j in range(SOURCES)]
    linear = np.array([[field[k].part.get(1 << j, 0.0) for j in range(SOURCES)] for k in range(SOURCES)])
    back = np.linalg.inv(linear)
    source = [total(PHI[k] * back[j, k] for k in range(SOURCES)) for j in range(SOURCES)]
    for _ in range(12):
        error = [substitute(field[k], source) - PHI[k] for k in range(SOURCES)]
        source = [source[j] - total(error[k] * back[j, k] for k in range(SOURCES)) for j in range(SOURCES)]
    check(max((substitute(field[k], source) - PHI[k]).size() for k in range(SOURCES))
          < 1e-9 * (1 + max(f.size() for f in field)), 'the inverse source')
    gamma = substitute(w, source) - total(source[j] * PHI[j] for j in range(SOURCES))
    hessian = [[field[k].left(j) for j in range(SOURCES)] for k in range(SOURCES)]      # row k, column j
    result = [[one(back[j, k]) for k in range(SOURCES)] for j in range(SOURCES)]
    for _ in range(4):                                               # Newton, exact after finitely many steps
        product = matrix(hessian, result)
        rest = [[one(2.0 * (j == k)) - product[j][k] for k in range(SOURCES)] for j in range(SOURCES)]
        result = matrix(result, rest)
    return w, source, gamma, result


def matrix(a, b):
    return [[total(a[i][m] * b[m][j] for m in range(SOURCES)) for j in range(SOURCES)] for i in range(SOURCES)]


def mark_at_fixed_field(form, index, w, back):
    """(17) of the two-current identity for an odd mark."""
    other = w.left(index)
    return form.left(index) + total(back[j][k] * other.left(k) * form.left(j)
                                    for j in range(SOURCES) for k in range(SOURCES))


def even_at_fixed_field(form, w, back):
    """(17) of the two-current identity for an even parameter."""
    def rate(x):
        return x.left(GAUGE).left(GAUGE + 1)
    return rate(form) - total(back[j][k] * rate(w.left(k)) * form.left(j)
                              for j in range(SOURCES) for k in range(SOURCES))


def close(a, b, scale, text, bound=1e-8):
    check((a - b).size() <= bound * (1 + scale), text)


def sample():
    """Three gauge configurations with positive weights, local fields for all sets of marks, and numbers."""
    fields, pairs = [], LAMBDA[0] * LAMBDA[1] + LAMBDA[2] * LAMBDA[3]      # a positive vacuum
    for _ in range(3):
        fields.append({'weight': RNG.uniform(.5, 1.5), 'action': pairs * 1.5 + polynomial((2, 4), .4),
                       'even': polynomial((0, 2, 4), .6),
                       'row': RNG.normal(size=(SOURCES, LETTERS)),
                       (0,): polynomial((1, 3)), (1,): polynomial((1, 3)), (2,): polynomial((1, 3)),
                       (0, 1): polynomial((0, 2)), (0, 2): polynomial((0, 2)), (1, 2): polynomial((0, 2)),
                       (0, 1, 2): polynomial((1,)),
                       'mixed': [polynomial((1, 3), .7) for _ in range(MARKS)]})
    number = {(0, 1): RNG.normal(), (0, 2): RNG.normal(), (1, 2): RNG.normal()}
    return fields, number


SETS = [(0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)]


def functional(fields, number, insertion=None, marks=True):
    """(2) of the note, or with an insertion."""
    out = Form()
    for data in fields:
        exponent = data['action'] + STEP * data['even']
        for i in range(SOURCES):
            exponent = exponent + total(ETA[i] * LAMBDA[j] * data['row'][i, j] for j in range(LETTERS))
        if marks:
            for chosen in SETS:
                sign = one()
                for index in chosen:
                    sign = sign * TAU[index]
                exponent = exponent + sign * (data[chosen] - number.get(chosen, 0.0))
            for a in range(MARKS):
                exponent = exponent + STEP * TAU[a] * data['mixed'][a]
        value = exponential(exponent)
        if insertion is not None:
            value = value * insertion(data)
        out = out + integrate(value) * data['weight']
    return out


def center(form, pairing):
    """(6): the exponential of minus one half of the pairing with two left derivatives in the letters."""
    out, power, order = form, form, 0
    while power.part:
        order += 1
        power = total(power.left(LETTER + j).left(LETTER + i) * (-pairing[i, j] / (2 * order))
                      for i in range(LETTERS) for j in range(LETTERS))
        power = Form({mask: value for mask, value in power.part.items() if value})
        out = out + power
    return out


def skew():
    m = RNG.normal(size=(LETTERS, LETTERS))
    return m - m.T


def coefficient(form, chosen):
    """The coefficient behind the marks of a set in increasing order, at zero for all others."""
    for index in chosen:
        form = form.left(MARK + index)
    return form.without([MARK + i for i in range(MARKS)])


def marked(data):
    out = Form()
    for chosen in SETS:
        sign = one()
        for index in chosen:
            sign = sign * TAU[index]
        out = out + sign * data[chosen]
    return out


def center_marks(data):
    """The exponent of the centered marks of one gauge configuration."""
    changed = nilpotent(logarithm(center(exponential(marked(data)), skew())))
    marks, letters = sum(1 << MARK + i for i in range(MARKS)), TOP
    check(all(mask & marks and mask & ~(marks | letters) == 0 and
              ((mask & marks).bit_count() - (mask & letters).bit_count()) % 2 == 0
              for mask, value in changed.part.items() if abs(value) > 1e-10), 'the exponent is of the form (1)')
    out = dict(data)
    for chosen in SETS:
        out[chosen] = coefficient(changed, chosen)
    close(marked(out), changed, changed.size(), 'the exponent is recovered from its fields')
    check(max((out[c] - data[c]).size() for c in SETS) > 1e-2, 'centering changes the marks')
    return out


def check_centering():
    """(6), (7), the pairing with the block field, and locality."""
    for _ in range(4):
        pairing, rows = skew(), RNG.normal(size=(2, LETTERS))
        linear = [total(LAMBDA[i] * row[i] for i in range(LETTERS)) for row in rows]
        fine = total(ETA[i] * ETA[j] * (-pairing[i, j] / 2) for i in range(4) for j in range(4))
        source = total(ETA[i] * LAMBDA[i] for i in range(LETTERS))
        close(center(exponential(source), pairing), exponential(fine) * exponential(source), 1.0, '(6)')
        # (7): the coefficient of the two marks, with a local term
        local, number = polynomial((2,)), RNG.normal()
        clovers = float(np.dot(rows[0], np.dot(pairing, rows[1])))
        exponent = TAU[0] * linear[0] + TAU[1] * linear[1] + TAU[0] * TAU[1] * local
        shifted = center(exponential(exponent), pairing) * exponential(TAU[0] * TAU[1] * -number)
        product = coefficient(shifted, (0, 1)) * -1
        right = linear[0] * linear[1] + clovers - center(local, pairing) + number
        close(product, right, right.size(), '(7)')
        check(abs(clovers) > 1e-3 and (center(local, pairing) - local).body() != 0, 'the two numbers are present')
        # the slot of a mark is paired with the block field
        block = RNG.normal(size=(SOURCES, LETTERS))
        field = total(ETA[i] * LAMBDA[j] * block[i, j] for i in range(SOURCES) for j in range(LETTERS))
        both = logarithm(center(exponential(field + TAU[0] * linear[0]), pairing))
        cross = both.left(MARK).without([LETTER + i for i in range(LETTERS)])
        vector = np.dot(block, np.dot(pairing, rows[0]))
        close(cross, total(ETA[i] * vector[i] for i in range(SOURCES)), 1.0, 'the pairing with the block field')
        check(cross.size() > 1e-3, 'it is not zero')
        # chains: no new term for two marks that share no letter with the same stencil
        split = np.kron(np.eye(2), SIGMA) * RNG.normal()
        first = LAMBDA[0] * RNG.normal() + LAMBDA[1] * RNG.normal()
        second = LAMBDA[2] * RNG.normal() + LAMBDA[3] * RNG.normal()
        for other, zero in ((second, True), (second + LAMBDA[1], False)):
            exponent = logarithm(center(exponential(TAU[0] * first + TAU[1] * other), split))
            size = coefficient(exponent, (0, 1)).size()
            check(size < 1e-12 if zero else size > 1e-4, 'only connected chains')


def check_identity(centered=False):
    """Theorem 1: (4), the general rules, and their compatibility."""
    fields, number = sample()
    if centered:
        fields = [center_marks(data) for data in fields]
    z = functional(fields, number)
    w, source, gamma, back = legendre(z)
    contact = gamma + logarithm(z.without(range(SOURCES)))
    all_marks = [MARK + i for i in range(MARKS)]
    plain = functional(fields, number, marks=False)
    normal = inverse(plain)

    def mean(insertion):
        return functional(fields, number, insertion, marks=False) * normal

    def field(data, a):
        return data[a,] + STEP * data['mixed'][a]                     # at this value of the even parameter

    w0, source0, _, back0 = legendre(plain)
    for a, b in ((0, 1), (0, 2), (1, 2)):
        left = contact.left(MARK + a).left(MARK + b).without(all_marks)
        first, second = mean(lambda data: field(data, a)), mean(lambda data: field(data, b))
        product = mean(lambda data: field(data, a) * field(data, b) - data[a, b] + number[a, b])
        exchange = total(first.left(j) * back0[j][k] * second.left(k)
                         for j in range(SOURCES) for k in range(SOURCES))
        right = substitute(first * second - product + exchange, source0)
        close(left, right, left.size(), '(4)')
        check(exchange.size() > 1e-3, 'the exchange is present')
        bare = substitute(first * second - mean(lambda data: field(data, a) * field(data, b)) + exchange, source0)
        check((left - bare).size() > 1e-3, 'the local term is needed')
    # the rules at fixed classical field against direct differentiation of the functional
    absolute = w + logarithm(z.without(range(SOURCES)))
    first = [absolute.left(MARK + a) for a in range(MARKS)]
    for a in range(MARKS):
        close(substitute(first[a], source), contact.left(MARK + a), contact.size(), 'one mark')
        for b in range(MARKS):
            if a == b:
                continue
            second = mark_at_fixed_field(first[a], MARK + b, w, back)
            close(substitute(second, source), contact.left(MARK + a).left(MARK + b), contact.size(), 'two marks')
            swapped = mark_at_fixed_field(first[b], MARK + a, w, back)
            close(second, swapped * -1, contact.size(), 'odd derivatives anticommute')
            c = 3 - a - b
            third = mark_at_fixed_field(second, MARK + c, w, back)
            direct = contact.left(MARK + a).left(MARK + b).left(MARK + c)
            close(substitute(third, source), direct, contact.size() * 10, 'three marks')
        mixed = even_at_fixed_field(first[a], w, back)
        direct = contact.left(MARK + a).left(GAUGE).left(GAUGE + 1)
        close(substitute(mixed, source).without([GAUGE, GAUGE + 1]), direct.without([GAUGE, GAUGE + 1]),
              contact.size() * 10, 'a mark and an even parameter')
    return contact.size()


def check_limit():
    """Theorem 3: a product law with a small error."""
    back = -CHARGE                                                    # the inverse of the charge matrix
    check(np.allclose(np.dot(back, CHARGE), np.eye(4)) and np.allclose(CHARGE.T, -CHARGE), 'the charge matrix')
    quadratic = total(ETA[i] * ETA[j] * (back[i, j] / 4) for i in range(4) for j in range(4))
    target = total(PHI[i] * PHI[j] * CHARGE[i, j] for i in range(4) for j in range(4))
    z = one()
    for chosen in SETS:
        if len(chosen) % 2 == 0:
            z = z + TAU[chosen[0]] * TAU[chosen[1]] * (one(RNG.normal()) + STEP * RNG.normal())
    z = z + STEP * RNG.normal()
    noise = Form()
    even = list(range(SOURCES)) + [MARK + i for i in range(MARKS)]
    for degree in (0, 2, 4, 6):
        for chosen in combinations(even, degree):
            term = one(RNG.normal())
            for index in chosen:
                term = term * generator(index)
            noise = noise + term * (one() + STEP * RNG.normal())
    connected = logarithm(z)
    record = []
    for small in (1e-3, 1e-4, 1e-5):
        full = exponential(quadratic) * z + noise * small
        w, source, gamma, hessian = legendre(full)
        scalar = logarithm(full.without(range(SOURCES)))
        contact = gamma + scalar
        first = [(w + scalar).left(MARK + a) for a in range(MARKS)]
        pair = first[0].left(MARK + 1)
        exchange = mark_at_fixed_field(first[0], MARK + 1, w, hessian) - pair
        third = mark_at_fixed_field(mark_at_fixed_field(first[0], MARK + 1, w, hessian), MARK + 2, w, hessian)
        trees = third - pair.left(MARK + 2)
        response = even_at_fixed_field(first[0], w, hessian) - first[0].left(GAUGE).left(GAUGE + 1)
        limit = contact.left(MARK).left(MARK + 1) - connected.left(MARK).left(MARK + 1)
        record.append([(gamma - target).size() / small, limit.size() / small, exchange.size() / small ** 2,
                       trees.size() / small ** 2, response.size() / small ** 2])
    record = np.array(record)
    check(np.all(record > 1e-3) and np.all(record < 1e4), 'the stated powers')
    check(np.allclose(record[1], record[2], rtol=2e-2), 'the powers are exact')
    return record[-1]


def check_noise():
    """The contact of one block field, and block rows with links."""
    for power in range(1, 12):
        births = sum(Fraction(3) ** (level - 1) for level in range(1, power + 1))
        width = Fraction(3) ** power
        check(births == (width - 1) / 2, 'the births of joint (2)')
        noise = births / width
        check(noise == (1 - 1 / width) / 2, 'the noise of the source amputation (2)')
        check(noise + 1 / width == (1 + 1 / width) / 2, 'its sum with the fine contact')
        check(noise / 3 + Fraction(1, 3) == (1 - 1 / (3 * width)) / 2, 'one more step')
    size, colors = 9, 3

    def rotation():
        q, r = np.linalg.qr(RNG.normal(size=(colors, colors)))
        q = q * np.sign(np.diag(r))
        return q * np.linalg.det(q)

    def rows(width, links):
        """Block averages on a line of sites, transported to the first site of the cell."""
        out = np.zeros((size // width * colors, size * colors))
        for cell in range(size // width):
            path = np.eye(colors)
            for step in range(width):
                site = cell * width + step
                out[cell * colors:(cell + 1) * colors, site * colors:(site + 1) * colors] = path / math.sqrt(width)
                path = np.dot(path, links[site])
        return out

    seen = []
    for _ in range(3):
        links = [rotation() for _ in range(size)]
        fine, coarse = rows(3, links), rows(9, links)
        check(np.allclose(np.dot(fine, fine.T), np.eye(9)) and np.allclose(np.dot(coarse, coarse.T), np.eye(3)),
              'one width: no link in the contact')
        seen.append(np.dot(coarse, fine.T))
    check(np.abs(seen[0] - seen[1]).max() > 1e-2, 'two widths: links in the contact')


def main():
    scale = max(check_identity(centered) for centered in (False, False, True))
    print(f'the identity at a cutoff holds, largest coefficient {scale:.0f}')
    record = check_limit()
    print('coefficients of the stated powers', ' '.join(f'{value:.2f}' for value in record))
    check_noise()
    check_centering()
    print('PASS', COUNT)


if __name__ == '__main__':
    main()

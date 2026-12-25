"""Finite checks of the counting in overlap_antiperiodic_radius_dec25.md.

The label algebra is a toy with exact rational arithmetic. No estimate of the
packets, no limit and no interacting integral is tested.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import e, factorial, log2, prod

import numpy as np

WIDTH = 4          # sites per cell at the fine level
DECAY = Q(1, 16)   # price of one unit of cover
LINEAR = Q(1, 3)   # linear factor of one step at every degree
STEPS = 3
REACH = 4          # largest cover of a product


def norm(array):
    """Supremum over roots of the sum over label sets, the same in degree two
    and higher, and the full sum."""
    rooted, high = {}, {}
    for (root, labels), cost in array.items():
        rooted[root] = rooted.get(root, 0) + cost
        if len(labels) > 1:
            high[root] = high.get(root, 0) + cost
    return max(rooted.values()), max(high.values()), sum(rooted.values())


def step(array, sites, degree=3):
    """One exact step: a linear part and a product of two disjoint label sets."""
    out, near = {}, {}
    for (root, labels), cost in array.items():
        key = root // 2, labels
        out[key] = out.get(key, 0) + LINEAR * cost
        near.setdefault(root, []).append((labels, cost))
    for (r1, l1), c1 in array.items():
        for shift in range(-REACH, REACH + 1):
            for l2, c2 in near.get((r1 + shift) % sites, ()):
                if l1 & l2 or len(l1) + len(l2) > degree:
                    continue
                key = r1 // 2, l1 | l2
                out[key] = out.get(key, 0) + c1 * c2 * DECAY ** abs(shift)
    return out


def marks(cells, split, radius):
    """Labels in every cell, the radius of a cell divided into split parts."""
    # all labels of a cell sit at one interior site, the worst case
    return {(cell * WIDTH + 1, frozenset([(cell, part)])): radius / split
            for cell in range(cells) for part in range(split)}


def rooted_norms(radius=Q(1, 40)):
    """The norm per root ignores the number of cells and the number of labels."""
    table = {}
    for cells in (16, 32):
        for split in (1, 2, 3):
            array, sites, history = marks(cells, split, radius), cells * WIDTH, []
            for _ in range(STEPS):
                array = step(array, sites)
                sites //= 2
                history.append(norm(array))
            table[cells, split] = history
    for split in (1, 2, 3):
        for short, long in zip(table[16, split], table[32, split]):
            assert short[:2] == long[:2] and 2 * short[2] == long[2]
        # exact first step: partners in the same cell and in its two neighbours
        first = radius ** 2 * (1 - Q(1, split) + 2 * DECAY ** WIDTH)
        assert table[16, split][0][:2] == (LINEAR * radius + first, first)
    for k in range(STEPS):
        values = [table[16, split][k][0] for split in (1, 2, 3)]
        # the bound per root for unrestricted sums, blind to the labels
        bound, single = majorant(k + 1, radius), (2 * LINEAR) ** (k + 1) * radius
        # a repeated label is zero, so dividing a cell can only add terms
        assert values == sorted(values) and values[-1] <= bound
        # products alone, against the product part of the majorant
        high = [table[16, split][k][1] for split in (1, 2, 3)]
        assert high == sorted(high) and high[-1] <= bound - single
    return sum(len(h) for h in table.values())


def majorant(steps, value):
    """Two children and all partners within reach, label sets independent."""
    reach = 1 + 2 * sum(DECAY ** k for k in range(1, REACH + 1))
    for _ in range(steps):
        value = 2 * (LINEAR * value + reach * value ** 2)
    return value


def symmetric(rng, trials=200):
    """e_p(q) <= 1/p!, p^p <= e^p p!, and the sum over lists (11)."""
    for _ in range(trials):
        n = int(rng.integers(1, 9))
        q = rng.random(n)
        q *= rng.random() / q.sum()
        growth, constant = 1 + 20 * rng.random(), 1 + 5 * rng.random()
        rho, total = 1 / (2 * growth), 0
        for p in range(n + 1):
            elementary = sum(prod(q[list(i)]) for i in combinations(range(n), p))
            assert elementary <= 1 / factorial(p) + 1e-12
            total += constant * (growth * rho) ** p * factorial(p) * elementary
        assert total <= 2 * constant
    for p in range(1, 60):
        assert p ** p <= e ** p * factorial(p)
        for r in (.5, .01):
            # one cell of (10): p radii r/p cost at most A^p p! with A = 8e/r
            assert p * np.log(8 * p / r) <= p * np.log(8 * e / r) + sum(
                np.log(k) for k in range(1, p + 1)) + 1e-9
    return trials


def exponents():
    power = 4 - Q(36, 10) - Q(4, 5) - Q(1, 25)
    assert power == -Q(11, 25)
    linear = 1 - 3 * Q(2, 5)
    assert linear == -Q(1, 5)
    # tail in Theorem 1: the degree b(d) is finite and leaves at most one
    for d in (3, 9, 27, 81):
        bound = 2.5 * d ** 4          # logarithm of the bound at fixed period
        b = int(np.ceil(bound / np.log(2)))
        assert bound - b * np.log(2) <= 0 < bound - (b - 2) * np.log(2)
        assert abs(b - bound * log2(e)) <= 1


def chain(rng):
    """A word is bounded by its filled chain, at one price for all lengths."""
    size, count, lengths = 4, 0, (2, 4, 6, 12, 24)
    root = rng.random((size, size)) + np.eye(size)
    half = root @ root.T                       # transfer over half a cell
    transfer = half @ half
    vacuum = {m: np.trace(np.linalg.matrix_power(transfer, m)) for m in lengths}
    for p in range(6):
        values, prices = [], []
        for m in lengths:
            worst = price = 0
            for _ in range(20):
                word = half
                for _ in range(p):
                    mark = rng.normal(size=(size, size))
                    word = word @ (mark / np.linalg.norm(mark, 2)) @ half
                word = word @ half
                rest = np.linalg.matrix_power(transfer, m - 1)
                value = abs(np.trace(word @ rest)) / vacuum[m]
                filled = np.trace(np.linalg.matrix_power(
                    word @ word.T, m // 2)) / vacuum[m]
                assert value <= filled ** (1 / m) * (1 + 1e-9)
                worst, price = max(worst, value), max(price, filled ** (1 / m))
                count += 1
            values.append(worst)
            prices.append(price)
        # the empty word is the vacuum, at every length
        assert p or max(abs(v - 1) for v in values + prices) < 1e-9
        # the extensive cost of the filled chain, one factor for each cell
        top = np.linalg.eigvalsh(transfer)[-1]
        cost = np.linalg.norm(half, 2) ** (p + 2) / top * size ** .5
        assert max(prices) <= cost
        assert max(values) <= max(prices) * (1 + 1e-9)
    return count


if __name__ == '__main__':
    rng = np.random.default_rng(20261225)
    n_norm = rooted_norms() + rooted_norms(Q(1, 8))
    n_list = symmetric(rng)
    exponents()
    n_chain = chain(rng)
    print(f'PASS: {n_norm} rooted norms, {n_list} lists, '
          f'{n_chain} words on reflected chains')

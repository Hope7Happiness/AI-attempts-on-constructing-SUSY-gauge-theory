"""Exact finite checks for overlap_last_terminal_moment_dec13.md.

OpenAI Codex GPT-6 /root/audit, under Li Botao. Python standard library.
The auxiliary ensembles do not simulate the physical link integral.
"""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError("terminal moment identity failed")
    checks += 1


def matrix(n, entry):
    return tuple(tuple(F(entry(i, j)) for j in range(n)) for i in range(n))


def transpose(a):
    return tuple(zip(*a))


def multiply(a, b):
    cols = transpose(b)
    return tuple(tuple(sum(x * y for x, y in zip(r, c)) for c in cols)
                 for r in a)


def combine(a, b, x=1, y=1):
    return tuple(tuple(x * u + y * v for u, v in zip(r, s))
                 for r, s in zip(a, b))


def take(a, selected):
    return tuple(tuple(a[i][j] for j in selected) for i in selected)


def pf(a):
    if not a:
        return F(1)
    return sum((-1)**(j + 1) * v *
               pf(take(a, [i for i in range(1, len(a)) if i != j]))
               for j, v in enumerate(a[0]) if j and v)


def det(a):
    if not a:
        return F(1)
    return sum((-1)**j * v * det(tuple(r[:j] + r[j + 1:] for r in a[1:]))
               for j, v in enumerate(a[0]))


one = matrix(4, lambda i, j: i == j)
chir = matrix(4, lambda i, j: (i == j) * (1 if i < 2 else -1))
gamma4 = matrix(4, lambda i, j: j == (i + 2) % 4)
spin_j = matrix(4, lambda i, j: (j == i ^ 1) * (-1)**i)
charge = multiply(transpose(spin_j), chir)
g = multiply(gamma4, chir)
bulk = combine(one, g, F(1, 2), F(1, 2))


def distinguished(bits):
    return matrix(4, lambda i, j: (i == j) * (1 - bits[i // 2]))


def spin_checks():
    check(pf(charge) == -1)
    for d in [bulk] + [distinguished(pair) for pair in product(range(2), repeat=2)]:
        h = multiply(chir, combine(d, one, 2, -1))
        check(transpose(h) == h)
        check(multiply(h, h) == one)
        check(multiply(d, spin_j) == multiply(spin_j, d))
        check(multiply(transpose(d), charge) == multiply(charge, d))
        check(transpose(d) == multiply(chir, multiply(d, chir)))
        check(combine(d, transpose(d)) ==
              combine(multiply(transpose(d), d), one, 2, 0))
        for m in (F(0), F(1, 7), F(2, 3), F(1), F(2)):
            dm = combine(one, d, m, 1 - m)
            if d == bulk:
                expected = (1 + m**2) / 2
            else:
                expected = m**int(2 - d[0][0] - d[2][2])
            check(pf(multiply(charge, dm)) == pf(charge) * expected)
            if m > 0:
                inverse = block_inverse(d, m)
                check(multiply(dm, inverse) == one)


def block_inverse(d, m):
    if d == bulk:
        return combine(one, g, (1 + m) / (1 + m*m), (m - 1) / (1 + m*m))
    return matrix(4, lambda i, j: (i == j) / (m + (1 - m) * d[i][i]))


def strings(rank, delta, sign):
    for bits in product((0, 1), repeat=rank):
        weight = ((1 - delta) * (sum(bits) == 0)
                  + delta * F(2, 2**rank) * ((-1)**sum(bits) == sign))
        if weight:
            yield bits, weight


def law(rank, count, delta, x, sign):
    # Build all coefficients by a separate sum over complete bit strings.
    terms = {}
    for j in range(count + 1):
        coefficient = comb(count, j) * x**(2*j)
        terms[0, 2*j] = terms.get((0, 2*j), F(0)) + coefficient
        for bits, w in strings(rank, delta, sign):
            a = sum(bits)
            key = (a, rank - a + 2*j)
            terms[key] = terms.get(key, F(0)) + coefficient * w / delta**2
    return terms


def evaluation(terms, s, t):
    return sum(v * s**a * t**b for (a, b), v in terms.items())


def shell_tests():
    x = F(1, 5)
    for rank in (2, 4, 6, 8):
        count = rank + 2
        for delta in (F(1, 3), F(1, 17)):
            plus, minus = (law(rank, count, delta, x, sign) for sign in (1, -1))
            for terms, sign in ((plus, 1), (minus, -1)):
                for s, t in product((F(0), F(1, 9), F(1, 2), F(1)), repeat=2):
                    polynomial = (1 + x*x*t*t)**count * (
                        1 + ((1 - delta)*t**rank + delta * F(1, 2**rank) *
                             ((t + s)**rank + sign*(t - s)**rank)) / delta**2)
                    check(evaluation(terms, s, t) == polynomial)
                check(all(a <= rank and (a+b) % 2 == 0 and v >= 0
                          for (a, b), v in terms.items()))
            check(evaluation(plus, 1, 0) == 1 + F(2, 2**rank) / delta)
            check(evaluation(minus, 1, 0) == 1)
            for u in (F(1, 127), F(2, 9), F(1)):
                norm = evaluation(plus, u, u)
                check(norm == evaluation(minus, u, u))
                tops = [F(1), F(1)]
                for total in range(0, rank + 2*count + 1, 2):
                    shells = [[d.get((i, total-i), 0)*u**total/norm
                               for i in range(rank + 1)] for d in (plus, minus)]
                    for j in range(rank):
                        check(sum((a-b) * comb(i, j) for i, (a, b)
                                  in enumerate(zip(*shells))) == 0)
                    q, other = shells
                    p, e = sum(q), sum(i*v for i, v in enumerate(q))
                    check(e <= delta * total * p / 2)
                    if 0 < total <= rank:
                        for k, row in enumerate(shells):
                            tops[k] += norm * row[total] / u**total
                    if total == rank:
                        gap = q[-1] - other[-1]
                        check(gap == F(4, 2**rank)*min(e/rank, p-e/rank))
                        for i in range(rank+1):
                            check(q[i] - other[i] == gap*(-1)**i*comb(rank, i))
                        for row in shells:
                            parity = sum((-1)**i*v for i, v in enumerate(row))
                            lower = sum((-2)**j * sum(comb(i, j)*v
                                        for i, v in enumerate(row)) for j in range(rank))
                            check(parity - lower == 2**rank*row[-1])
                        check(min(other[i]/comb(rank, i) for i in range(1, rank, 2))
                              == gap)
                check(tops == [evaluation(plus, 1, 0), evaluation(minus, 1, 0)])


def direct_sum(blocks):
    return matrix(4*len(blocks), lambda i, j:
                  blocks[i//4][i % 4][j % 4] if i//4 == j//4 else 0)


def source_and_frame_checks():
    # Full fixture: four terminal lines, four distinguished companions,
    # two four-spin bulk blocks. The global charge orientation is positive.
    rank, count, delta, b = 4, 2, F(1, 7), 9
    x, sb, cb = F(2, b+1), F(b+1, 2*b), F(b-1, 2*b)
    weights = {sign: dict(strings(rank, delta, sign)) for sign in (1, -1)}
    n = 4 * (rank + count)
    rows = tuple(tuple(F((i+3)*(j+7) % 19 - 9, 11) for j in range(n))
                 for i in range(6))
    # Real rotations of quaternionic lines within each chirality,
    # mixing terminal, complementary and bulk slots.
    lines = n//2
    rotation = [list(r) for r in matrix(lines, lambda i, j: i == j)]
    for i in range(lines):
        j = (i + 4) % lines
        a, c = rotation[i], rotation[j]
        rotation[i] = [(3*u + 4*v)/5 for u, v in zip(a, c)]
        rotation[j] = [(4*u - 3*v)/5 for u, v in zip(a, c)]
    check(multiply(rotation, transpose(rotation)) ==
          matrix(lines, lambda i, j: i == j))
    for m in (F(1, 7), F(3, 5)):
        differences = {}
        for bits in product((0, 1), repeat=rank):
            coeff = weights[1].get(bits, 0) - weights[-1].get(bits, 0)
            def add(key, value):
                differences[key] = differences.get(key, 0) + coeff*value

            all_bits = bits + tuple(1-v for v in bits)
            blocks = [distinguished(all_bits[j:j+2]) for j in range(0, 2*rank, 2)]
            blocks += [bulk]*count
            dm = [combine(one, d, m, 1-m) for d in blocks]
            partition = prod(pf(multiply(charge, a)) for a in dm)
            check(partition == m**rank * ((1+m*m)/2)**count)
            cov = direct_sum([multiply(block_inverse(d, m), charge) for d in blocks])
            gram = multiply(multiply(rows, cov), transpose(rows))
            for h in range(1, rank):
                add(("ordered", h), partition * pf(take(gram, range(2*h))))
            noisy = combine(take(cov, range(2*rank)), direct_sum([charge]*(rank//2)),
                            F(1, b), cb)
            for h in range(1, rank):
                for ids in combinations(range(2*rank), 2*h):
                    add(("blocked", ids), partition * pf(take(noisy, ids)))
            expected_top = sb**rank*((1+m*m)/2)**count * (
                (m+(1-m)*x)**sum(bits)*m**(rank-sum(bits)))
            check(partition * pf(noisy) == expected_top)

            # The tilted bulk occupied line is spanned by (1,-m).
            def entry(i, j):
                if i < 2*rank:
                    return (i == j) * int((i % 2 == 0) != bool(all_bits[i]))
                if i//2 != j//2:
                    return 0
                return (-m)**(i % 2 + j % 2)/(1+m*m)

            occupied = matrix(lines, entry)
            check(multiply(occupied, occupied) == occupied)
            check(sum(occupied[i][i] for i in range(lines)) == lines//2)
            rotated = multiply(multiply(rotation, occupied), transpose(rotation))
            for h in range(1, rank):
                for ids in combinations(range(lines), h):
                    add(("occupied", ids), det(take(rotated, ids)))
        for value in differences.values():
            check(value == 0)


if __name__ == "__main__":
    spin_checks()
    shell_tests()
    source_and_frame_checks()
    print(f"{checks} exact terminal moment checks passed")

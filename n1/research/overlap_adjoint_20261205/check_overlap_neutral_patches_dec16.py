"""Exact finite checks for the neutral-patch estimate, issue #305.

Each rational chiral matrix below has two identical Kramers copies.
Its determinant is the positive square root of the doubled determinant.
These are overlap-circle test matrices, not lattice gauge samples.
"""

from fractions import Fraction as F
from itertools import product


def transpose(matrix):
    return list(zip(*matrix))


def multiply(left, right):
    columns = transpose(right)
    return [[sum(x * y for x, y in zip(row, col)) for col in columns]
            for row in left]


def add_scaled(left, scale, right):
    return [[x + scale * y for x, y in zip(row, other)]
            for row, other in zip(left, right)]


def identity(size):
    return [[F(i == j) for j in range(size)] for i in range(size)]


def determinant(matrix):
    rows = [list(row) for row in matrix]
    answer = F(1)
    for i in range(len(rows)):
        pivot = next((j for j in range(i, len(rows)) if rows[j][i]), None)
        if pivot is None:
            return F(0)
        if pivot != i:
            rows[i], rows[pivot] = rows[pivot], rows[i]
            answer *= -1
        answer *= rows[i][i]
        for j in range(i + 1, len(rows)):
            factor = rows[j][i] / rows[i][i]
            if factor:
                for k in range(i, len(rows)):
                    rows[j][k] -= factor * rows[i][k]
    return answer


def mixing(size, offset):
    """Rational orthogonal changes of frame, including unmixed zero modes."""
    result = identity(size)
    if offset:
        for j in range(size - 1):
            x = j + offset
            cosine, sine = F(1 - x*x, 1 + x*x), F(2*x, 1 + x*x)
            last = result[-1]
            row = result[j]
            result[j] = [cosine*a + sine*b for a, b in zip(row, last)]
            result[-1] = [-sine*a + cosine*b for a, b in zip(row, last)]
    assert multiply(result, transpose(result)) == identity(size)
    return result


def doubled_blocks(left, right):
    blank = [F(0)] * len(left)
    return [row + blank for row in left] + [blank + row for row in right]


def sample(size, plus, minus, offset):
    """Forced and accidental nullities in quaternionic dimensions."""
    matrix = identity(2*size)
    for i in list(range(plus)) + list(range(size, size+minus)):
        matrix[i][i] = F(0)
    for j in range(size - max(plus, minus)):
        a, b = plus + j, size + minus + j
        z = F(j + 1, j + 4)
        matrix[a][a] = matrix[b][b] = z*z / (1 + z*z)
        matrix[a][b] = z / (1 + z*z)
        matrix[b][a] = -matrix[a][b]
    change = doubled_blocks(mixing(size, offset), mixing(size, 2*offset))
    matrix = multiply(multiply(change, matrix), transpose(change))
    gram = multiply(transpose(matrix), matrix)
    assert add_scaled(gram, F(-1, 2), matrix) == [
        [x/2 for x in row] for row in transpose(matrix)]
    assert not any(x for row in gram[:size] for x in row[size:])
    return matrix, gram


def check_gram():
    size = 5
    cases = [(0, 0), (1, 1), (2, 2), (2, 0), (0, 2), (3, 1),
             (1, 3), (4, 0), (0, 4), (4, 2), (2, 4)]
    total = zeros = charged = strict = 0
    for (plus, minus), offset in product(cases, (0, 1, 3)):
        matrix, gram = sample(size, plus, minus, offset)
        charge = (plus - minus) // 2
        opposite = slice(size, 2*size) if charge >= 0 else slice(0, size)
        for width, rank in product((3, 27), (2, 4, 5)):
            row_gram = identity(size)
            for i in range(rank, size):
                row_gram[i][i] = F(0)
            probe = doubled_blocks(row_gram, row_gram)
            contact = F(width-1, 2*width)
            t = F(2, width-1)
            x = F(2, width+1)
            top = contact**(2*rank) * determinant(add_scaled(matrix, t, probe))
            perturbed = add_scaled(gram, x*x, probe)
            surviving = determinant([row[opposite] for row in perturbed[opposite]])
            bound = (contact*(1+t))**(2*rank) * x**(2*abs(charge)) * surviving
            assert F(0) <= top <= bound
            if max(plus, minus) > rank:
                assert top == 0
            if rank == size:
                # Exact doubled homogeneous mass identity with contact.
                mass_gram = add_scaled(gram, x*x, add_scaled(identity(2*size), -1, gram))
                reduced = determinant([row[opposite] for row in mass_gram[opposite]])
                assert top == (contact*(1+t))**(2*rank) * x**(2*abs(charge)) * reduced
            total += 1
            zeros += top == 0
            charged += bool(charge and top)
            strict += 0 < top < bound
    assert min(zeros, charged, strict) > 0
    print(f"Gram bounds {total}, zeros {zeros}, charged positive {charged}, strict positive {strict}")


def check_cost():
    assert F(1, 24) - F(1, 720) - F(1, 25) == F(1, 3600)
    # Independent dimensionless powers in (6) at rho = a^(2/3).
    assert 4 * F(2, 3) > 4 * (1 - F(2, 3)) > 0
    assert F(5, 3) < F(9, 5) < 2
    assert 4 - 3*F(5, 3) == -1
    assert F(221, 220) + 1 == F(441, 220)
    assert F(53, 50) + 1 == F(103, 50)
    # The following rational prices in units of pi^2 test the balance only.
    for price in (F(19, 10), F(199, 100), F(1999, 1000)):
        assert -2 - 4 + 3*price == -3*(2-price) < 0
    print("Strict cosine margin 1/3600, core powers 8/3 and 4/3, placement and tails passed")


if __name__ == "__main__":
    check_gram()
    check_cost()

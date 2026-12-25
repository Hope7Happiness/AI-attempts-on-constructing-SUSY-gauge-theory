"""Exact CAR, derivative and spectator-contact tests. All arrays use integers.

X is the centered operator column, with plus creation rotated by spinJ.
The projection and its tangent share one integer denominator. The ket and
its derivative also share one denominator which cancels throughout.
"""
from itertools import combinations
from functools import lru_cache


def create(ket, i):
    bit = 1 << i
    return {w | bit: c * (-1)**((w % bit).bit_count()) for w, c in ket.items() if not w & bit}


def wedge(columns):
    ket = {0: 1}
    for col in reversed(columns):
        out = {}
        for i, x in enumerate(col):
            if x:
                for w, value in create(ket, i).items():
                    out[w] = out.get(w, 0) + x * value
        ket = {w: x for w, x in out.items() if x}
    return ket


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def transpose(m):
    return list(zip(*m))


def multiply(m, b):
    columns = transpose(b)
    return [[dot(row, col) for col in columns] for row in m]


def case(n, rank):
    assert n % 4 == 0 and rank % 2 == 0
    slots = range(n)
    chir = [1 if i < n // 2 else -1 for i in slots]
    ident = [[int(i == j) for j in slots] for i in slots]
    jspin = [[(-1)**i * int((i ^ 1) == j) for j in slots] for i in slots]
    cinv = [[chir[i] * v for v in row] for i, row in enumerate(jspin)]
    charge = [[-a for a in row] for row in cinv]
    assert multiply(charge, cinv) == ident

    # Rational orthogonal reflection in pair space, repeated on both partners.
    vector = [1 + i // 2 for i in slots]
    scale = dot(vector[::2], vector[::2])
    columns = [[scale * int(i == j) - 2 * vector[i] * vector[j] * int(i % 2 == j % 2)
                for i in slots] for j in range(rank)]
    den = scale**2
    for k in range(0, rank, 2):
        assert columns[k + 1] == [-dot(row, columns[k]) for row in jspin]
    assert all(dot(a, b) == den * int(i == j)
               for i, a in enumerate(columns) for j, b in enumerate(columns))
    # Skew tangent commuting with spinJ. Differentiate every occupied column.
    generator = [[((i // 2)**2 - (j // 2)**2) * int(i % 2 == j % 2)
                  + ((i + j) // 2 + 1) * (-1)**i * int(i % 2 != j % 2)
                  for j in slots] for i in slots]
    assert all(generator[i][j] == -generator[j][i] for i in slots for j in slots)
    assert multiply(jspin, generator) == multiply(generator, jspin)
    changes = [[dot(row, c) for row in generator] for c in columns]
    ket, tang = wedge(columns), {}
    for j in range(rank):
        for w, value in wedge(columns[:j] + [changes[j]] + columns[j + 1:]).items():
            tang[w] = tang.get(w, 0) + value
    assert sum(x * tang.get(w, 0) for w, x in ket.items()) == 0
    pi = [[sum(c[i] * c[j] for c in columns) for j in slots] for i in slots]
    diff = [[sum(c[i] * b[j] + b[i] * c[j] for c, b in zip(columns, changes))
             for j in slots] for i in slots]
    d = [[(den * int(i == j) if chir[i] < 0 else 0) + chir[i] * pi[i][j]
          for j in slots] for i in slots]
    change = [[chir[i] * diff[i][j] for j in slots] for i in slots]
    field = multiply(charge, change)
    twice = multiply(change, cinv)
    for m in (field, twice):
        assert all(m[i][j] == -m[j][i] for i in slots for j in slots)
    first = multiply([[den * int(i == j) - d[i][j] for j in slots] for i in slots], cinv)
    trace = sum(change[i][i] for i in slots)
    reference = 2**(n // 2) - 1

    @lru_cache(maxsize=4096)
    def evaluate(word, differentiated=False):
        # Move the bra backwards through the ordered X letters.
        w, sign = reference, 1
        for i in word:
            plus = chir[i] > 0
            bit = 1 << (i ^ 1 if plus else i)
            if bool(w & bit) != plus:
                return 0
            sign *= (-1)**((w % bit).bit_count() + (i % 2 if plus else 0))
            w ^= bit
        state = tang if differentiated else ket
        return sign * state.get(w, 0)

    def derivatives(word):
        for u, j in enumerate(word):
            yield j, (-1)**u, word[:u] + word[u + 1:]

    nonzero = [0] * 7
    words = []
    for k in range(1, n, 2):
        # At n = 8 exhaust odd basis subsets. Include saturation and near-saturation at n = 12.
        for idx, word in enumerate(combinations(slots, k)):
            if n == 8 or idx % 19 == 0 or sum(chir[j] for j in word) in (
                    n // 2 - rank - 1, n // 2 - rank + 1):
                words.append(word)
        words.append(tuple(reversed(range(k))))
    words.extend(((0, 2, 0), (1, 1, 1), (0, 1, 2, 3, 0)))
    for word in words:
        for i in slots:
            # Fermion equation and full differentiated ket alongside the same word.
            left = sum(d[i][j] * evaluate((j,) + word) for j in slots)
            right = sum(first[i][j] * s * evaluate(short) for j, s, short in derivatives(word))
            assert left == right, (n, rank, "DX", i, word, left, right)
            nonzero[0] += bool(right)
            actual = 2 * den * evaluate((i,) + word, True)
            cubic = -sum(field[j][k] * evaluate((i, j, k) + word) for j in slots for k in slots)
            traced = trace * evaluate((i,) + word)
            single = -2 * sum(change[i][j] * evaluate((j,) + word) for j in slots)
            cross = local = double = 0
            for j, sj, short in derivatives(word):
                cross -= 2 * sj * sum(change[j][k] * evaluate((i, k) + short) for k in slots)
                local -= 2 * sj * twice[i][j] * evaluate(short)
                for k, sk, shorter in derivatives(short):
                    # First j, then k, i.e. partial_k partial_j.
                    double += sj * sk * twice[k][j] * evaluate((i,) + shorter)
            terms = cubic, traced, single, cross, local, double
            assert actual == sum(terms), (n, rank, i, word, actual, terms)
            for idx, term in enumerate(terms, 1):
                nonzero[idx] += bool(term)
    if 0 < rank < n and rank == n // 2:
        assert all(nonzero)
    if abs(n // 2 - rank) == 4 and 0 < rank < n:
        assert not evaluate(()) and any(nonzero[1:])
    return len(words) * n, nonzero


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    total = 0
    for n, ranks in ((8, (0, 2, 4, 6, 8)), (12, (2, 6, 10))):
        for rank in ranks:
            count, nonzero = case(n, rank)
            total += count
            print("dimension", n, "rank", rank, "tests", count, "nonzero terms", nonzero)
    print("PASS exact centered equation and derivative identities on", total, "slot-word choices")


if __name__ == "__main__":
    main()

"""Exact time-channel and field-order tests for overlap_gram_plane_dec25.md.

Four time rows, one spin quartet per row. Negative rows in reflected
order, then positive rows. Integer arithmetic. The interior factor is
1+2A on each half and the two seam factors are 1+4C. This tests the
algebraic Gram identity, not the time-slice error or a gauge integral.
"""
from itertools import product
import json

MASKS = range(256)
ROWS = range(2)
SPIN = range(4)
FILLED = 0x33
WORDS = [tuple(j for j in range(8) if m >> j & 1) for m in MASKS]
EMPTY = ()


def check(test, label):
    if not test:
        raise AssertionError(label)


def letter(state, j, create):
    if bool(state >> j & 1) == create:
        return None
    return state ^ (1 << j), (-1) ** ((state & ((1 << j) - 1)).bit_count())


def apply(vector, terms):
    """Left multiply a ket by a sum of ordered operator words."""
    result = {}
    for scale, word in terms:
        for start, value in vector.items():
            state = start
            sign = scale
            for j, create in reversed(word):
                step = letter(state, j, create)
                if step is None:
                    break
                state, factor = step
                sign *= factor
            else:
                result[state] = result.get(state, 0) + sign * value
    return {s: v for s, v in result.items() if v}


def seed(rows):
    return {sum(3 << (2*j) for j in range(2*rows) if m >> j & 1): 1
            for m in range(1 << (2*rows))}


def spin(j):
    return 1 if j % 4 < 2 else -1


def pair(j):
    return 1 if j % 2 == 0 else -1


def insertion(j, raw):
    # X or a + J a^dagger. Global i per letter is supplied on reading.
    terms = []
    if raw or spin(j) < 0:
        terms.append((1, ((j, False),)))
    if raw or spin(j) > 0:
        terms.append((pair(j), ((j ^ 1, True),)))
    return terms


def read_rows(raw, reflected):
    answer = []
    for word in WORDS:
        out = {FILLED: 1}
        for j in reversed(word) if reflected else word:
            # C gamma4 sends each coordinate to its spin reversal.
            sign = -spin(j) * pair(j) if reflected else 1
            terms = [(sign * c, ((k, not create),))
                     for c, ((k, create),) in insertion(j ^ 3 if reflected else j, raw)]
            out = apply(out, terms)
        answer.append(out)
    return answer


def mass(vector, offset, m):
    # exp(mB), B = a1^dagger a2^dagger - a3 a4 at each site
    for row in ROWS:
        j = offset + 4*row
        vector = apply(vector, [(1, EMPTY), (m, ((j, True), (j+1, True)))])
        vector = apply(vector, [(1, EMPTY), (-m, ((j+2, False), (j+3, False)))])
    return vector


def hermitian(terms, i, j, c):
    terms.extend([(c, ((i, True), (j, False))), (c, ((j, True), (i, False)))])


def interior(offset, reflected):
    terms = [(1, EMPTY)]
    for j in range(offset, offset+8):
        terms.append((6*spin(j), ((j, True), (j, False))))
    for j in SPIN:
        # 2 times the forward or backward Wilson hop
        hermitian(terms, offset+j, offset+4+j, -spin(j))
        hermitian(terms, offset+j, offset+4+(j ^ 2),
                  (-1 if reflected else 1)*spin(j))
    return terms


def seam(row, multiplier=1):
    # Compute the hop directly from the stencil, *without* R or channels.
    terms = [(1, EMPTY)]
    for j in SPIN:
        i = 4*row + j
        hermitian(terms, i, i+8, multiplier * (-1)**(1-row) * 2*spin(j))
        hermitian(terms, i, (i ^ 2)+8, multiplier * 2*spin(j))
    return terms


def channels(row):
    result = [[(1, EMPTY)]]
    for j, create in product(SPIN, (False, True)):
        i = 4*row + j
        result.append([(1, ((i, create),)), ((-1)**(1-row), ((i ^ 2, create),))])
    return result


def amplitudes(m):
    out = []
    for left, right in product(channels(0), channels(1)):
        ket = apply(apply(seed(2), right), left)
        out.append(mass(apply(ket, interior(0, False)), 0, m))
    return out


def joint(m, signs=(1, 1)):
    ket = apply(apply(seed(4), seam(1, signs[1])), seam(0, signs[0]))
    ket = apply(apply(ket, interior(8, False)), interior(0, True))
    return mass(mass(ket, 8, m), 0, m)


def value(ket, left, right, i, j):
    # Both bra halves start even. Positive letters cross the occupied
    # negative row with the parity of the reflected word.
    n, k = len(WORDS[i]), len(WORDS[j])
    total = sum(a*b*ket.get(s + 256*t, 0)
                for s, a in left[i].items() for t, b in right[j].items())
    if (n+k) % 2:
        check(total == 0, "opposite parities")
        return 0
    return (-1)**(n*k + (n+k)//2) * total


def test(m, raw):
    left, right = read_rows(raw, True), read_rows(raw, False)
    ket = joint(m)
    half = amplitudes(m)
    table = [[sum(a*v.get(s, 0) for s, a in row.items()) for v in half] for row in right]
    counts = dict(even=0, odd=0, mixed_degree=0)
    for i, j in product(MASKS, repeat=2):
        n, k = len(WORDS[i]), len(WORDS[j])
        got = value(ket, left, right, i, j)
        gram = sum(v*w for v, w in zip(table[i], table[j]))
        if (n+k) % 2:
            check(gram == 0, "parity channels")
        else:
            check(got == (-1)**((k-n)//2)*gram, (m, raw, i, j, got, gram))
        if got:
            counts["odd" if n % 2 else "even"] += 1
            counts["mixed_degree"] += int(n != k)
    check(min(counts.values()) > 0, "coverage")
    # A reversal replaced by order preservation changes the sign in degrees 2 mod 4.
    check(any(value(ket, left, right, i, i) > 0 for i in MASKS if len(WORDS[i]) % 4 == 2),
          "reversal control")
    if m == -1:
        check(value(ket, left, right, 0, 0) == 0, "zero vacuum fixture")
        check(max(value(ket, left, right, i, i) for i in MASKS
                  if len(WORDS[i]) == 4) == 2304, "nonzero higher degree")
    wrong = {}
    for signs in ((-1, 1), (1, -1)):
        bad = joint(m, signs)
        choices = [(value(bad, left, right, i, i), i)
                   for i in MASKS if len(WORDS[i]) % 2]
        wrong[str(signs)] = min(choices)
        check(min(choices)[0] < 0, (signs, "negative control"))
    return dict(m=m, raw=raw, entries=256**2, nonzero=counts, wrong_seam=wrong)


if __name__ == "__main__":
    print(json.dumps([test(m, raw) for m, raw in product((0, -1), (False, True))],
                     sort_keys=True))

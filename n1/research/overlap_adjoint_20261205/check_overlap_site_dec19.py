"""Exact finite site-transfer checks for #305. Li Botao, OpenAI Codex GPT-6.

Requires SymPy. The varying scalar blocks test the spin, pole and hopping
algebra. They are not samples of the gauge integral.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations

from sympy import I, Matrix, Rational, diag, eye, kronecker_product, zeros

checks = Counter()


def check(label, actual, expected):
    delta = actual - expected
    entries = list(delta) if hasattr(delta, "rows") else [delta]
    for value in entries:
        if value.expand() != 0:
            raise AssertionError((label, actual, expected))
    checks[label] += len(entries)


def expanded(matrix):
    return matrix.applyfunc(lambda z: z.expand())


def tensor(*args):
    return kronecker_product(*args)


epsilon = Matrix([[0, 1], [-1, 0]])
chir = tensor(Matrix([[0, 1], [1, 0]]), eye(2))
charge = -chir * diag(epsilon, epsilon)
coherent = Matrix.vstack(eye(4)[2:, :], -epsilon * eye(4)[:2, :])
poles = diag(-8, 8)


def pf(matrix):
    """Skew elimination with simultaneous row and column pivots."""
    result = 1
    while matrix.rows:
        j = next((i for i in range(1, matrix.rows) if matrix[0, i]), None)
        if j is None:
            return 0
        if j != 1:
            matrix = Matrix(matrix)
            matrix.row_swap(j, 1)
            matrix.col_swap(j, 1)
            result = -result
        pivot = matrix[0, 1]
        result *= pivot
        rows = matrix[:2, 2:]
        matrix = expanded(matrix[2:, 2:] - rows.T * epsilon * rows / pivot)
    return result.expand()


def annihilator(index):
    c = zeros(16)
    bit = 1 << index
    for state in range(16):
        if state & bit:
            c[state - bit, state] = (-1) ** (state & (bit - 1)).bit_count()
    return c


modes = [annihilator(i) for i in range(4)]


@lru_cache(None)
def fock(b, y, r):
    # A singular B uses complementary minors without any inverse.
    B = tensor(eye(2), b * eye(2) + 8 * r * Matrix.ones(2))
    A = tensor(epsilon, y * eye(2) - I * poles)
    power = zeros(16)
    for n in range(5):
        states = list(combinations(range(4), n))
        for left in states:
            for right in states:
                row = sum(1 << i for i in left)
                col = sum(1 << i for i in right)
                comp_right = [i for i in range(4) if i not in right]
                comp_left = [i for i in range(4) if i not in left]
                power[row, col] = ((-1) ** (sum(left) + sum(right))
                                   * B.extract(comp_right, comp_left).det())
    pair = sum((-A[i, j] * modes[i] * modes[j]
                for i, j in combinations(range(4), 2)), zeros(16))
    first = eye(16) + pair + pair**2 / 2
    return expanded(first * power * first.H)


def wilson(blocks, signs):
    size = 4 * len(blocks)
    W = zeros(size)
    for j, ((b, y), sign) in enumerate(zip(blocks, signs)):
        here = slice(4 * j, 4 * j + 4)
        k = (j + 1) % len(blocks)
        there = slice(4 * k, 4 * k + 4)
        W[here, here] = b * eye(4) + tensor(epsilon * y, eye(2))
        hop = sign if k else -sign
        W[here, there] = -hop * diag(0, 0, 1, 1)
        W[there, here] = -hop * diag(1, 1, 0, 0)
    return W


@lru_cache(None)
def insertion(b, y, indices):
    # Rows chosen in the w psi, bar psi w^T coordinates.
    # Recursive Wick expansion uses the physical identity contact.
    if not indices:
        return fock(b, y, 1)
    # Sum over all partial matchings with annihilators ordered first.
    def match(remaining, unmatched, factor):
        if not remaining:
            left = [j for j in unmatched if j < 2]
            right = [j for j in unmatched if j >= 2]
            inversions = sum(k >= 2 and j < 2 for s, k in enumerate(unmatched)
                             for j in unmatched[s + 1:])
            fs = fock(b, y, 1)
            for k in reversed(left):
                fs = (modes[2*k] + modes[2*k+1]) * fs
            for k in right:
                fs = fs * (modes[2*k-4] + modes[2*k-3]).T
            # i sqrt(2) w = 4i at both poles.
            return factor * (-1)**inversions * (4*I)**len(unmatched) * fs
        first = remaining[0]
        value = match(remaining[1:], unmatched + [first], factor)
        for h, other in enumerate(remaining[1:]):
            contact = int(other == first + 2) - int(first == other + 2)
            if contact:
                value += match(remaining[1:h+1] + remaining[h+2:], unmatched,
                               factor * (-1)**h * contact)
        return value
    return expanded(match(list(indices), [], 1))


def trace_word(blocks, signs, r, rows=()):
    indices = [tuple(i for j, i in rows if j == t) for t in range(len(blocks))]
    sign = (-1)**sum(t > s for k, (t, _) in enumerate(rows)
                     for (s, _) in rows[k+1:])
    value = eye(16)
    for (b, y), transport, selected in zip(blocks, signs, indices):
        F = insertion(b, y, selected) if selected else fock(b, y, r)
        G = diag(*(transport ** k.bit_count() for k in range(16)))
        value = expanded(value * F * G)
    return sign * value.trace().expand()


def quotient(blocks, signs):
    n = len(blocks)
    W = wilson(blocks, signs)
    H = tensor(eye(n), chir) * W
    C = tensor(eye(n), charge)
    check("Hermitian Wilson", H.H, H)
    S = 16 * H * (64 * eye(4*n) + H**2).inv()
    check("pole expansion", S, 8 * ((H+8*I*eye(4*n)).inv() + (H-8*I*eye(4*n)).inv()))
    W0 = tensor(W, eye(2)) - I*tensor(eye(n), chir, poles)
    E = tensor(eye(4*n), Matrix([[1, 1]]))
    den = trace_word(blocks, signs, 0)
    for r in (0, Rational(1, 3), 1):
        Wr = W0 + 8*r*E.T*E
        D = (eye(4*n) + r*tensor(eye(n), chir)*S)/(1+r)
        num = trace_word(blocks, signs, r)
        # Check the unsquared real orientation independently by Pfaffians.
        check("oriented trace", pf(tensor(C, eye(2))*Wr), num)
        check("physical quotient", pf(C*D)*den*(1+r)**(2*n), num)
    Cinv = -C
    frame = tensor(eye(n), coherent*chir)
    centered = -frame*(D.inv()-eye(4*n))*Cinv*frame.T
    words = [
        ((0, 0), (0, 2)), ((0, 2), (0, 0)), ((0, 0), (1, 2)),
        ((2, 1), (1, 3)), ((3, 2), (0, 0)), ((3, 0), (1, 1)),
        ((0, 0), (0, 2), (0, 1), (0, 3)), ((1, 3), (1, 2), (1, 0), (1, 1)),
        ((0, 0), (2, 0), (0, 2), (2, 2)), ((3, 1), (0, 3), (2, 2), (1, 0)),
        ((2, 1), (0, 0), (3, 2), (0, 2), (1, 3), (0, 0)),
        ((2, 1), (0, 0), (3, 2), (0, 2), (1, 3), (0, 1)),
    ]
    for rows in words:
        slots = [4*j+i for j, i in rows]
        check("ordered contacts", trace_word(blocks, signs, 1, rows),
              num*pf(centered.extract(slots, slots)))
    return den, num


def main():
    zero = [(0, 0)] * 4
    unit = (1, 1, 1, 1)
    quotient(zero, unit)
    quotient(zero, (1, 1, 1, -1))
    kernels = [zeros(3), zeros(3)]
    pulses = [(0, 0), (1, -1), (2, 1)]
    for j, left in enumerate(pulses):
        for k, right in enumerate(pulses):
            pair = quotient([(1, 1), left, (2, 0), right], unit)
            for matrix, value in zip(kernels, pair):
                matrix[j, k] = value
    for gram in kernels:
        check("reflection symmetry", gram, gram.T)
        for degree in range(1, 4):
            for subset in combinations(range(3), degree):
                assert gram.extract(subset, subset).det() >= 0
                checks["Gram minors"] += 1
    for n in (4, 6, 8, 32):
        W = wilson([(0, 0)] * n, (1,) * n)
        P = diag(*(int(i//4 in (0, n//2)) for i in range(4*n)))
        D = (eye(4*n)+W)/2
        R = P*(D.inv()-eye(4*n))*P
        check("flat sharpness", R, P*(-W)**(n//2)*P)
        check("endpoint norm", R.T*R, P)
        twist = wilson([(0, 0)] * n, (1,)*(n-1)+(-1,))
        assert (eye(4*n)+twist).nullspace()
        check("seam cancellation", (eye(4*n)+twist)*tensor(Matrix.ones(n, 1), eye(4)), zeros(4*n, 4))
    print(dict(checks))
    print(sum(checks.values()), "exact checks passed")


if __name__ == "__main__":
    main()

"""Cross deletions, ordered measurements and sharp CAR examples."""
from itertools import product
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from exterior import (K, Check, Model, adj, combine, eye, masks, mat, mix, multiply,
                      quadratic, sign, sparse, test_models, zero)


def column(matrix, j):
    return matrix[:, j:j+1]


def left(source):
    n = source.shape[0].bit_length() - 1
    return multiply({i: coeff for (i, _), coeff in source.to_dok().items()}, n)


def check_contacts(t, model):
    m = model
    vr = [K(i+1, 3-i) for i in range(4)]
    ur = [K(1-i, i+1) for i in range(4)]
    v = combine(vr, m.bare)
    act = combine(ur, m.a)
    v0 = combine(vr, m.e)
    cross = v0 - v
    t.eq(cross, combine(vr, mix(m.C.inv(), m.a)), "cross sign")
    t.eq(m.T * v, v0 * m.T, "fold of link tangent")
    t.eq(m.T * act, act * m.T, "fold of shift")
    # Two independent differentiated coefficients, with both products
    # retained. Use the basis to test every pair including collisions.
    terms = [column(m.I, j) for j in range(m.size)]
    letters = [left(x) for x in terms]
    dx = [K(j+3) * v + act for j in range(m.size)]
    dy = [K(2*j-1) * v + act for j in range(m.size)]
    for i, j in product(range(m.size), repeat=2):
        a, b = K(i+3), K(2*j-1)
        k = K((-1)**i.bit_count())
        law = ((a+b) * v + act) * (letters[i] * terms[j])
        first = left(dx[i] * terms[i]) * terms[j]
        last = k * letters[i] * dy[j] * terms[j]
        lost = b * left(cross * terms[i]) * terms[j] + (a*k) * letters[i] * cross * terms[j]
        t.eq(law, first + last - lost, "binary contact on every pair")
        t.eq(letters[i] * terms[j], K(sign(i, j)) * terms[i | j], "ordered product")
    t(cross != m.O, "nonzero deletion operator")
    # [-2 tr T_a Q(U)U^-1] in the quaternion frame at a rational link.
    ii = K(0, 1)
    pauli = [mat([[0, 1], [1, 0]]), mat([[0, -ii], [ii, 0]]), mat([[1, 0], [0, -1]])]
    T = [(-ii/2) * x for x in pauli]
    U = (K(3) * eye(2) + K(8) * T[1]) / 5
    t.eq(U * adj(U), eye(2), "unit link")
    for i in range(3):
        for j in range(3):
            x = T[i] * T[j] * U * adj(U)
            t.eq(-2 * (x[0, 0].element + x[1, 1].element), K(int(i == j)), "color read")
            t.eq((T[i]*U)*adj(U) - U*(adj(U)*T[i]), zero(2), "joint variation cancels")


def check_weight(t, model, dx):
    m = model
    gamma = m.mark(dx)
    V = combine([K(1), K(-2), K(7, 1), K(0, 2)], m.bare)
    vbare = combine([K(1), K(-2), K(7, 1), K(0, 2)], m.e)
    uf = [K(2, 3), K(-1), K(7, -1), K(4)]
    U = combine(uf, m.a)
    CL = combine(uf, mix(m.C, m.L))
    Shift = combine(uf, mix(m.C * m.D, m.bare))
    for w, dw, grad in [(K(0), K(0), K(2)), (K(2), K(-3), K(4)), (K(1), K(2), K(-1))]:
        # Abstract even variation of the test represented by grad * I.
        density = V * ((dw + w*grad) * m.I + w * gamma) + w * CL
        multiplier = dw * V + w * (V * gamma + Shift)
        t.eq(density, w * (grad * V + U) + multiplier, "density split")
        direct = vbare * ((dw + w*grad) * m.G + w * quadratic(m.C * dx, m.e) * m.G)
        t.eq(m.G * density, direct + w * U * m.G, "direct original weighted tangent")
        t.eq(m.value * CL, sparse({}, 1, m.size), "undivided shift")


def check_rotations(t, m):
    # Exact two-pair perturbation, including full- and partial-slot cases.
    c, d = K(12)/13, K(5)/13
    old = m.e
    new = [c * old[i] + (d * (-1)**i) * m.a[i ^ 1] for i in range(4)]
    for i, j in product(range(4), repeat=2):
        t.eq(new[i] * new[j] + new[j] * new[i], m.O, "new isotropy")
        t.eq(new[i] * adj(new[j]) + adj(new[j]) * new[i], m.I if i == j else m.O,
             "new CAR")
    # Test the exact row polar correction against a known non-diagonal
    # positive stretch on the doubled frame. Blocks mix creation and deletion.
    H = mat([[(10 if i == j else 1 if i == (j ^ 1) else 0) for j in range(4)]
             for i in range(4)]) / 10
    W = doubled_rows(new)
    G = mat([[(H[i % 4, j % 4].element if i//4 == j//4 else
               K(int(i % 4 == j % 4))/10) for j in range(8)] for i in range(8)])
    V = G * W
    t.eq(W * adj(W), eye(8), "row isometry")
    t.eq(V * adj(V), G * G, "positive square")
    t.eq(G.inv() * V, W, "exact polar repair")
    t(V * adj(V) != eye(8), "unrepaired data fail")
    for mask in range(1, m.size):
        idx = masks(mask)
        Mp = sum((new[i] * adj(new[i]) for i in idx), m.O)
        P, Pp = m.I, m.I
        for i in idx:
            P = P * (m.I - old[i] * adj(old[i]))
            Pp = Pp * (m.I - new[i] * adj(new[i]))
        H0 = [(m.I + Mp).inv() * adj(new[i]) for i in idx]
        original = sum((old[i] * h for i, h in zip(idx, H0, strict=True)), m.O)
        correction = sum(((new[i]-old[i]) * h for i, h in zip(idx, H0, strict=True)), m.O)
        t.eq(m.I - P - original, Pp - P + correction, "original residual identity")
        if mask in (3, 15):
            pairs = len(idx)//2
            t.eq(Pp[0, 0].element, c**(2*pairs), "rotated empty probability")
            expected = sum((K(comb(pairs, j)) * d**(2*j) * c**(2*(pairs-j)) / (2*j)
                            for j in range(1, pairs+1)), K.zero)
            actual = sum(((adj(h)*h)[0, 0].element for h in H0), K.zero)
            t.eq(actual, expected, "sharp homotopy cost")


def doubled_rows(new):
    # Extract each creation coefficient from the vacuum and each deletion
    # coefficient from a one-letter state. Use the same order on adjoints.
    operators = [*new, *(adj(x) for x in new)]
    return mat([[x[1 << i, 0].element for i in range(4)] +
                [x[0, 1 << i].element for i in range(4)] for x in operators])


def main():
    t = Check()
    for name, c, d, dx, _ in test_models():
        m = Model(c, d)
        check_weight(t, m, dx)
        if name == "tilted":
            check_contacts(t, m)
            check_rotations(t, m)
    print("PASS", t.count, "exact ordered and perturbation assertions")


if __name__ == "__main__":
    main()

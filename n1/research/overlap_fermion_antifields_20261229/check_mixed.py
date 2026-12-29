"""First and second perturbations of the full homotopy, over exact coefficients."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from exterior import K, Check, Model, adj, masks, mix, test_models


def check_selection(t, m, dot, ddot, mask):
    idx = masks(mask)
    I, O = m.I, m.O
    L, star = m.L, m.star
    g, g1 = m.mark(dot), m.mark(ddot)

    def comm(a, x):
        return a * x - x * a

    first, second = mix(dot, m.bare), mix(ddot, m.bare)
    # Covariant derivatives of the *adjoints* need not vanish.
    Y = {i: adj(first[i]) + comm(g, star[i]) for i in idx}
    Y2 = {i: adj(second[i]) + comm(g1, star[i]) + K(2) * comm(g, adj(first[i]))
          + comm(g, comm(g, star[i])) for i in idx}
    H, H1, H2 = [], [], []
    M = sum((L[i] * star[i] for i in idx), O)
    M1 = sum((L[i] * Y[i] for i in idx), O)
    M2 = sum((L[i] * Y2[i] for i in idx), O)
    P, P1, P2 = I, O, O
    for i in idx:
        p, y, z = I - L[i] * star[i], -L[i] * Y[i], -L[i] * Y2[i]
        P, P1, P2 = P * p, P1 * p + P * y, P2 * p + K(2) * P1 * y + P * z
    for k in (1, 2):
        G = (M + K(k) * I).inv()
        h = {i: G * star[i] for i in idx}
        r = {i: G * (Y[i] - M1 * h[i]) for i in idx}
        rr = {i: G * (Y2[i] - M2 * h[i] - K(2) * M1 * r[i]) for i in idx}
        H.append(h)
        H1.append(r)
        H2.append(rr)
        # Direct derivative of the noncovariant M and of the inverse.
        Mdot = sum((first[i] * star[i] + L[i] * adj(first[i]) for i in idx), O)
        for i in idx:
            direct = G * (adj(first[i]) - Mdot * h[i]) + comm(g, h[i])
            t.eq(direct, r[i], "derivative-free commutator")
    t.eq(P1 * P, P1, "boundary-preserving connection")
    t.eq(P * P1, O, "derivative lies in image")
    for A, pi in ((H1, P1), (H2, P2)):
        diag = sum((L[i] * A[0][i] for i in idx), O)
        t.eq(diag, -pi, "differentiated homotopy at degree zero")
        t.eq(sum((L[i] * A[0][i] * P for i in idx), O), -pi * P, "section correction")
        diag1 = sum((L[i] * A[1][i] for i in idx), O)
        for i, j in product(idx, repeat=2):
            t.eq(L[i] * A[1][j] + A[0][j] * L[i] + (diag1 if i == j else O),
                 O, "differentiated homotopy at degree one")
    for i, j in product(idx, repeat=2):
        t.eq(H1[1][i] * H[0][j] + H[1][i] * H1[0][j]
             + H1[1][j] * H[0][i] + H[1][j] * H1[0][i], O, "perturbed homotopy square")
    return P1 != O


def main():
    t = Check()
    for name, c, d, dot, ddot in test_models():
        if name not in ("real", "tilted"):
            continue
        m = Model(c, d)
        hits = [check_selection(t, m, dot, ddot, mask) for mask in range(1, m.size)]
        t(hits[-1] and any(hits[:-1]), "uncorrected section fails")
        print(name, sum(hits), "nonconstant covariant projections", flush=True)
    print("PASS", t.count, "exact mixed derivative assertions")


if __name__ == "__main__":
    main()

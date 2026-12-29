"""Replay finite-dimensional centered Euler, spectator and link identities."""
from itertools import product as cartesian
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from exterior import (K, Check, Model, adj, exponential, eye, masks, mix, multiply,
                      product, quadratic, sparse, test_models, zero)


def anticommutator(x, y):
    return x * y + y * x


def commutator(x, y):
    return x * y - y * x


def check_model(t, m):
    c, d, k = m.C, m.D, m.K
    n, I, O = m.n, m.I, m.O
    t.eq(c.transpose(), -c, "skew charge")
    t.eq(adj(c) * c, eye(n), "unit charge")
    t.eq(c * d, d.transpose() * c, "Majorana compatibility")
    t.eq(d * adj(d) + k * adj(k), eye(n), "unit overlap")
    t.eq(k.transpose(), -k, "skew contact")
    t.eq(m.value * adj(m.value), eye(1), "unit functional, all ranks")
    leading = mix(c.inv(), m.a)
    z = c * (eye(n) - K(2) * adj(d))
    t.eq(z.transpose(), -z, "skew change of dual")
    t.eq(z * adj(z), eye(n), "unit change of dual")
    for i in range(n):
        t.eq(m.T * m.bare[i], m.e[i] * m.T, "folded bare letter")
        t.eq(m.T * m.a[i], m.a[i] * m.T, "folded deletion")
        t.eq(m.G * m.L[i], leading[i] * m.G, "positive exponent Euler row")
        t.eq(m.value * m.L[i], sparse({}, 1, m.size), "undivided Schwinger-Dyson")
        t.eq(m.B[i], m.star[i] + mix(z, m.L)[i], "spectator formula")
        t.eq(m.e[i], m.L[i] - mix(k, m.B)[i], "centered product")
        for j in range(n):
            unit = I if i == j else O
            t.eq(anticommutator(m.L[i], m.L[j]), O, "Euler anticommutator")
            t.eq(anticommutator(m.L[i], m.star[j]), unit, "Euler CAR")
            t.eq(anticommutator(m.L[i], m.B[j]), unit, "algebraic dual")
            t.eq(anticommutator(m.B[i], m.B[j]), O, "dual isotropy")
            t.eq(anticommutator(m.L[i], m.e[j]), k[i, j].element * I, "cross deletion")

    a, b, centered = (m.readings(ops) for ops in [m.star, m.B, m.e])
    t.eq(a * adj(a), I, "complete normalized coordinates")
    contractions = multiply(exponential(z.transpose()), n)
    t.eq(b, contractions * a, "all complementary bare moments")
    t.eq(a, multiply(exponential(z), n) * b, "inverse Wick removal")
    t.eq(b.rank(), m.size, "bare rank")
    t.eq(centered.rank(), 1 << k.rank(), "centered radical codimension")
    null = k.transpose().nullspace()
    for row in null.to_list():
        t.eq(centered * mix(sparse({(0, j): x for j, x in enumerate(row)}, 1, n), m.e)[0],
             O, "ordinary exterior radical inclusion")
    return a


def check_marks(t, m, dx, ddx):
    """First and second jets, including the differentiated exponent square."""
    gamma = m.mark(dx)
    dot = quadratic(m.C * dx, m.e)
    ddot = quadratic(m.C * ddx, m.e)
    t.eq(m.G * gamma, dot * m.G, "lift of first jet")
    t.eq(m.G * (gamma * gamma + m.mark(ddx)), (dot * dot + ddot) * m.G,
         "lift of both second-jet terms")
    if dx != zero(m.n):
        t(gamma * gamma != m.O, "nontrivial simultaneous marks")
    dl = mix(dx, m.bare)
    d2l = mix(ddx, m.bare)
    for i in range(m.n):
        t.eq(commutator(gamma, m.bare[i]), m.O, "bare transport")
        t.eq(dl[i] + commutator(gamma, m.L[i]), m.O, "flat Euler transport")
        t.eq(d2l[i] + commutator(m.mark(ddx), m.L[i]) + commutator(gamma, dl[i]),
             m.O, "second derivative of flat equation")


def check_homotopy(t, m, a, mask):
    """Use unnormalized polynomial antifields. Index the coefficient blocks by slot."""
    s = masks(mask)
    I, O, L, star = m.I, m.O, m.L, m.star
    projs = [L[i] * star[i] for i in s]
    M = sum(projs, O)
    P = product((I - x for x in projs), I)
    retained = sparse({(j, j): 1 for j in range(m.size) if not mask & j}, m.size, m.size)
    t.eq(P, adj(a) * retained * a, "complement Parseval")
    t.eq(P.rank(), 1 << (m.n - len(s)), "harmonic dimension")
    t.eq(M * P, O, "zero occupation")
    if not s:
        t.eq(P, I, "empty equations")
        return
    H = []
    for r in range(4):
        inverse = (M + K(r + 1) * I).inv()
        H.append({i: inverse * star[i] for i in s})
        # q h and h q on every coefficient of p^alpha, |alpha|=r.
        pair = {(i, j): L[i] * H[r][j] for i, j in cartesian(s, repeat=2)}
        diag = sum((pair[i, i] for i in s), O)
        if r == 0:
            t.eq(diag, I - P, "degree-zero contraction")
            t.eq(sum((adj(H[0][i]) * H[0][i] for i in s), O),
                 (M + P).inv() - P, "least-norm primitive Gram")
            continue
        for i, j in cartesian(s, repeat=2):
            coeff = pair[i, j] + H[r - 1][j] * L[i]
            if i == j:
                t.eq(diag + K(r) * coeff, I, "coefficient of each pure power")
            else:
                t.eq(coeff, O, "each off-diagonal transfer")
            t.eq(H[r][i] * H[r - 1][j] + H[r][j] * H[r - 1][i], O, "homotopy square")


def main():
    t = Check()
    for name, c, d, dx, ddx in test_models():
        m = Model(c, d)
        initial = t.count
        a = check_model(t, m)
        check_marks(t, m, dx, ddx)
        for mask in range(m.size):
            check_homotopy(t, m, a, mask)
        print(name, "ranks", d.rank(), m.K.rank(), "checks", t.count - initial, flush=True)
    print("PASS", t.count, "exact matrix assertions")


if __name__ == "__main__":
    main()

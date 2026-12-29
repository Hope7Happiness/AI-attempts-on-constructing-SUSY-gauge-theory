"""Exact SU(2) frame, gauge ghosts and mixed antifield sign tests.

Use a loop in quaternion coordinates and one adjoint odd vector. These
are small algebra tests. The three-slot variation probes the two endpoint
types and the bracket, with no claim to be a four-spinor lattice.
"""
from fractions import Fraction
from itertools import permutations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from polynomial import Ring

I = range(3)
eps = {(i, j, k): 1 if j == (i + 1) % 3 else -1 for i, j, k in permutations(I)}
a0 = "s"
U, Z, L, B, C = [[f"{prefix}{j}" for j in I] for prefix in "uzlbc"]
r = Ring([a0, *U, *Z], [*L, *B, *C])
s = r[a0]
u, z, lam, b, c = [r.variables(names) for names in (U, Z, L, B, C)]
half = Fraction(1, 2)
checks = 0


def check(ok, label):
    global checks
    if not ok:
        raise AssertionError(label)
    checks += 1


def dot(v, w):
    return sum((x * y for x, y in zip(v, w, strict=True)), r.zero)


def cross(v, w):
    return [v[(i+1) % 3] * w[(i+2) % 3] - v[(i+2) % 3] * w[(i+1) % 3] for i in I]


def grad(x, labels):
    return [x.d(k) for k in labels]


def X(i, x):
    # U = s + u_j (-i sigma_j), X_i U = (-i sigma_i/2) U.
    return half * (-u[i] * x.d(a0) + s * x.d(U[i]) +
                   sum(e * u[j] * x.d(U[k]) for (a, j, k), e in eps.items() if a == i))


def gauge(i, x):
    # Simultaneous conjugation on the loop, dual fields and adjoint coefficient.
    return sum(e * r[names[j]] * x.d(names[k]) for names in (U, Z, L, B)
               for (a, j, k), e in eps.items() if a == i)


def ce(x):
    return sum(c[i] * gauge(i, x) for i in I) + half * sum(
        e * c[i] * c[j] * x.d(C[k]) for (i, j, k), e in eps.items())


def delta(x):
    return (sum(x.d(Z[i]).d(L[i]) + X(i, x.d(B[i])) for i in I)
            - half * sum(e * b[k] * x.d(B[i]).d(B[j]) for (i, j, k), e in eps.items()))


def act(field, x):
    v, w = field
    return sum(v[i] * X(i, x) + w[i] * x.d(L[i]) for i in I)


def insert(field, odd=True):
    v, w = field
    return dot(b, v) + (1 if odd else -1) * dot(z, w)


def lie(field, x):
    y = insert(field)
    return delta(y * x) - y * delta(x)


def tangent(field, x):
    """Independent generator formula for the divergence-free Lie action."""
    v, w = field
    y = act(field, x)
    for i in I:
        db = sum(b[j] * X(i, v[j]) + z[j] * X(i, w[j]) for j in I) + sum(
            e * b[k] * v[j] for (j, a, k), e in eps.items() if a == i)
        dz = sum(-b[j] * v[j].d(L[i]) + z[j] * w[j].d(L[i]) for j in I)
        y = y + db * x.d(B[i]) + dz * x.d(Z[i])
    return y


def bracket(q, p):
    v, w = q
    h, t = p
    f = cross(v, h)
    return ([act(q, h[i]) + act(p, v[i]) - f[i] for i in I],
            [act(q, t[i]) + act(p, w[i]) for i in I])


def main():
    norm = s * s + dot(u, u)
    adj = [(s * s - dot(u, u)) * lam[i] + 2 * u[i] * dot(u, lam)
           + 2 * s * cross(u, lam)[i] for i in I]
    q = (lam, u)
    p = (adj, [2 * s * x for x in u])
    joined = tuple([[x + y for x, y in zip(v, w, strict=True)]
                    for v, w in zip(q, p, strict=True)])
    for i in I:
        check(X(i, norm) == 0, "sphere preserved")
        check(gauge(i, norm) == 0, "gauge conjugation")
    for i, j, y in product(I, I, [s, *u]):
        comm = X(i, X(j, y)) - X(j, X(i, y))
        check(comm + sum(e * X(k, y) for (a, d, k), e in eps.items()
                         if i == a and j == d) == 0, "right-invariant sign")
    for i, j in product(I, I):
        expect = norm * norm if i == j else r.zero
        check(dot(grad(adj[i], L), grad(adj[j], L)) == expect, "actual adjoint rotation")
    for field in (q, p, joined):
        check(delta(insert(field)) == 0, "zero divergence per endpoint type")
        check(ce(insert(field)) == 0, "gauge invariant antifield source")
    # A marked polynomial density with a zero and a nonconstant odd exponent.
    A = dot(u, cross(lam, lam)) * half
    density = s * s * A.exp_nil()
    word = u[2] * lam[0] + s * lam[1]
    for field in (q, p, joined):
        check(lie(field, density * word) == act(field, density) * word
              + density * act(field, word), "undivided first insertion")
        check(lie(field, density) == 2 * s * act(field, s) * A.exp_nil()
              + density * act(field, A), "both density terms")
    check(act(joined, density) != 0, "nonzero master coefficient")

    cases = [r.one, s, *u, *lam, *z, *b, *c,
             u[1] * u[0] * b[0] * b[1], s * b[0] * b[1] * b[2],
             u[0] * b[0] * lam[1] * z[1], z[2] * z[2] * lam[2] * b[1] * c[1],
             u[1] * u[2] * z[0] * z[1] * lam[0] * lam[1] * b[0] * b[2],
             lam[1] * b[0] * c[1] * z[2] * u[0], density * word]
    for t, x in enumerate(cases):
        check(delta(delta(x)) == 0, ("BV square", t))
        check(ce(ce(x)) == 0, ("CE square", t))
        check(ce(delta(x)) + delta(ce(x)) == 0, ("gauge equivariance", t))
        for field in (q, p):
            check(lie(field, x) == tangent(field, x), ("generator rule", t))
            check(ce(lie(field, x)) + lie(field, ce(x)) == 0, ("gauge mixed", t))
            check(delta(lie(field, x)) + lie(field, delta(x)) == 0, ("BV mixed", t))
    print("generator and square checks", checks)
    curvature = bracket(q, p)
    obstruction = insert(curvature, odd=False)
    check(obstruction != 0, "even obstruction present")
    for x in [s, *u, *lam, u[1] * lam[0] * lam[1]]:
        check(act(q, act(p, x)) + act(p, act(q, x)) == act(curvature, x),
              "actual frame in bracket")
    for x in (r.one, b[2], z[1], s * b[1] * z[1] * lam[1], u[2] * b[0] * b[2] * z[2]):
        check(lie(q, insert(p) * x) - insert(p) * lie(q, x) == -obstruction * x,
              "graded Cartan formula")
        check(lie(q, lie(p, x)) + lie(p, lie(q, x)) ==
              delta(obstruction * x) + obstruction * delta(x), "mixed curvature sign")

    t = insert(joined)
    c2 = -half * insert(bracket(joined, joined), odd=False)
    for x in (r.one, lam[2], b[2] * z[0] * u[1], lam[1] * z[1] * b[0]):
        y = t * x
        d0, d1, d2 = delta(x), delta(y), delta(t * y)
        check(half * d2 - t * d1 + half * t * t * d0 == c2 * x, "second ghost")
        check(delta(t * t * y) - 3 * t * d2 + 3 * t * t * d1
              - t * t * t * d0 == 0, "third commutator")
        check(lie(joined, lie(joined, x)) + delta(c2 * x) + c2 * delta(x) == 0,
              "curved differential square")
    print("PASS", checks, "exact frame, gauge and master assertions")


if __name__ == "__main__":
    main()

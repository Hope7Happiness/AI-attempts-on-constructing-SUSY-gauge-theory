"""One invariant frame and one site CE factor. Test the signed change of coordinates."""
from fractions import Fraction
from functools import reduce
from operator import mul
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_master import B, C, I, X, b, c, delta, dot, eps, half, r, s, u

checks = 0


def check(ok, label):
    global checks
    if not ok:
        raise AssertionError(label)
    checks += 1


def pure(x):
    return delta(x) + half * sum(e * c[i] * c[j] * x.d(C[k])
                                 for (i, j, k), e in eps.items())


def action(i, x):
    return X(i, x) - sum(e * b[k] * x.d(B[j]) for (a, j, k), e in eps.items() if a == i)


def total(x):
    return pure(x) + sum(c[i] * action(i, x) for i in I)


def rank(columns):
    # Rational elimination of sparse columns with independent leading terms.
    pivots = {}
    for col in columns:
        y = col
        while y.data:
            i = min(y.data)
            if i not in pivots:
                pivots[i] = y * (Fraction(1) / y.data[i])
                break
            y = y - y.data[i] * pivots[i]
    return len(pivots)


def main():
    A = dot(c, b)
    exp, inv = A.exp_nil(), (-A).exp_nil()
    check(exp * inv == 1, "finite inverse")
    basis = {}
    for mask in range(64):
        g = (mask >> 3).bit_count() - (mask & 7).bit_count()
        y = reduce(mul, (v for i, v in enumerate(b+c) if mask & (1 << i)), r.one)
        basis.setdefault(g, []).append(y)
        for factor in (r.one, s, u[0], u[1], u[2], s*u[0] + u[1]*u[2]):
            x = factor * y
            check(exp * pure(inv * x) == total(x), ("Cartan conjugation", mask))
            check(total(total(x)) == 0, ("gauge square", mask))
    check(exp * pure(inv * s) != inv * pure(exp * s), "sign is visible")
    for differential in (pure, total):
        boundaries = [differential(x) for x in basis[-1]]
        image = rank(boundaries)
        dimension = len(basis[0]) - rank([differential(x) for x in basis[0]]) - image
        check(dimension == 2, "constant frame H^0 dimension")
        top = reduce(mul, c+b, r.one)
        check(differential(top) == 0, "ghost and link volume")
        check(rank([*boundaries, r.one, top]) == image + 2, "independent zero classes")
    print("PASS", checks, "exact signed gauge and cohomology assertions")


if __name__ == "__main__":
    main()

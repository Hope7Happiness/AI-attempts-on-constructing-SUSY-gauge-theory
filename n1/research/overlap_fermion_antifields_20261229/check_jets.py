"""Absolute marked Legendre jets tested by original ordered Berezin extraction."""
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from polynomial import Ring

E = [f"e{i}" for i in range(4)]
L = [f"l{i}" for i in range(4)]
extra = ["t", "h", "a", "k"]
# t,h gauge and even contact, a odd spectator, k fresh odd insertion
r = Ring(["t", "h"], ["a", "k", *E, *L], square_zero=["t", "h"])
e, l = r.variables(E), r.variables(L)
t, h, a, k = r.variables(extra)
checks = 0


def check(ok, label):
    global checks
    if not ok:
        raise AssertionError(label)
    checks += 1


def apply(p, point):
    return p.sub(dict(zip(E, point, strict=True)))


def kill(p, names):
    return p.sub(dict.fromkeys(names, r.zero))


def grad(p):
    return [p.d(i) for i in E]


def dot(a1, a2):
    return sum((p * q for p, q in zip(a1, a2, strict=True)), r.zero)


def linear_solve(m, rhs):
    # Finite Gaussian elimination over the full marked algebra.
    n = len(m)
    tab = [[*row, y] for row, y in zip(m, rhs, strict=True)]
    for i in range(n):
        j = next(j for j in range(i, n) if tab[j][i].body())
        tab[i], tab[j] = tab[j], tab[i]
        factor = tab[i][i].inv()
        tab[i] = [q * factor for q in tab[i]]
        for j in range(n):
            if j == i:
                continue
            f = tab[j][i]
            tab[j] = [y - f * x for x, y in zip(tab[i], tab[j], strict=True)]
    return [row[-1] for row in tab]


def inverse_map(m):
    j = [[r.fold(x.body()) for x in grad(u)] for u in m]
    point = [r.zero] * 4
    # There are four marked variables and four independent odd sources.
    for _ in range(9):
        gap = [e[i] - apply(u, point) for i, u in enumerate(m)]
        if not any(v.data for v in gap):
            return point
        corr = linear_solve(j, gap)
        point = [x + y for x, y in zip(point, corr, strict=True)]
    raise AssertionError("source inverse did not terminate")


def integrate(p):
    # Orientation chosen so the nonzero Pfaffian at D=1 is positive.
    for name in L:
        p = p.d(name)
    return -p


def model(width):
    # D=diag(d,d,f,f) and C12=-1, C34=1. The real tilt has different
    # values on the four backgrounds. Form each singular polynomial first.
    b, q = width * width, F(1, width)
    noise = F(b-1, 2*b) * (e[0] * e[1] - e[2] * e[3])
    z, nz, nh, nt, nht = (r.zero,) * 5
    for d, f, w, tilt in [(1, 1, 2, 2), (1, 0, 3, -1), (0, 1, 5, 3), (0, 0, 7, 4)]:
        A = -d * l[0] * l[1] + f * l[2] * l[3]
        O = l[1] + (tilt + 1) * l[0] * l[2] * l[3]
        H = tilt * l[0] * l[1] + l[0] * l[3]
        Y = l[0] + tilt * l[3]
        basic = (A + noise + q * dot(e, l) + t * tilt + a * Y).exp_nil()
        base = integrate(basic)
        check(base.body() == d * f, "rank-sensitive body")
        if not d * f:
            check(kill(base, extra) != 0, "saturated singular contribution")
        marked = (A + noise + q * dot(e, l) + t * tilt + a * Y + k * O + h * H).exp_nil()
        z += w * base
        nz += w * integrate(marked)
        nh += w * integrate(basic * H)
        nt += w * integrate(basic * O)
        nht += w * integrate(basic * H * O)
    check(z.body() == 2, "integrated scalar")
    check(kill(nz, ["h", "k"]) == z, "unmarked law")
    check(kill(nz.d("h"), ["k"]) == nh, "even label")
    check(kill(nz.d("k"), ["h"]) == nt, "odd label following an odd mark")
    check(nz.d("h").d("k") == nht, "ordered mixed numerator")
    return z, nz, nh, nt, nht


def transform(z):
    scalar = kill(z, E)
    w = (z * scalar.inv()).log_unit()
    mean = grad(w)
    y = inverse_map(mean)
    check([apply(p, y) for p in mean] == e, "right inverse")
    check([apply(p, mean) for p in y] == e, "left inverse")
    gamma = apply(w, y) - dot(y, e)
    check(grad(gamma) == y, "full nonlinear Legendre gradient")
    return mean, y, gamma, (scalar * (1 / scalar.body())).log_unit()


def run(width):
    z, nz, nh, nt, nht = model(width)
    m, y, g, _ = transform(z)
    _, _, marked, scalar = transform(nz)
    check(kill(marked, ["k", "h"]) == g, "same background")
    check(any(kill(u, E) != 0 for u in y), "odd mark displaces mean")
    check(any(mask.bit_count() == 3 for u in y for mask, _ in kill(u, extra).data),
          "non-Gaussian inverse")
    subtractions = []
    for fresh, other, numerator in (("h", "k", nh), ("k", "h", nt)):
        raw = numerator * z.inv()
        absolute = apply(raw, y)
        vertex = kill(marked.d(fresh), [other])
        correction = kill(scalar.d(fresh), [other])
        check(correction == kill(raw, E), "vacuum subtraction before substitution")
        check(absolute == vertex + correction, "absolute jet from marked gamma")
        check(z * apply(absolute, m) == numerator, "two directions of jet transport")
        subtractions.append(correction)
        at0 = lambda p: kill(p, ["t"])
        u = [at0(v) for v in y]
        j = [[at0(apply(aij, y)) for aij in grad(mi)] for mi in m]
        coeff = linear_solve(j, [at0(apply(mi.d("t"), y)) for mi in m])
        check([-v for v in coeff] == [v.d("t") for v in y],
              "fixed-classical-field inverse derivative")
        held = at0(apply(raw.d("t"), y))
        exchange = dot(coeff, [at0(apply(dv, u)) for dv in grad(raw)])
        check(absolute.d("t") == held - exchange, "nonlinear exchange and its sign")
        check(exchange != 0, "exchange needed")
    check(all(v != 0 for v in subtractions), "both scalar terms needed with odd spectator")
    check(subtractions[0].body() != 0, "nonzero body on the even mark")
    check(apply(nht * z.inv(), y) != (marked + scalar).d("h").d("k"),
          "whole product differs from connected multi-mark")
    b = width * width
    jac = [[d.body() for d in grad(v)] for v in y]
    for i, row in enumerate(jac):
        check(all(not x for j, x in enumerate(row) if j != i ^ 1), "paired derivative")
        check(abs(row[i ^ 1]) <= F(2*b, b+1), "one-leg amputation")
    print("width", b, "cumulative checks", checks)


if __name__ == "__main__":
    for root in (1, 3, 9):
        run(root)
    print("PASS", checks, "exact source and inverse assertions")

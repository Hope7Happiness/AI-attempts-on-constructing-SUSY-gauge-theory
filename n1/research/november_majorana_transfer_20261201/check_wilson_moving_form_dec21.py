"""Finite rational checks for wilson_moving_form_dec21.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

checks = Counter()


def check(key, ok):
    assert ok, (key, checks)
    checks[key] += 1


def powers():
    # Exponents of beta, omitting fixed constants and logarithms only
    # where a strict inequality is tested.
    e, h = F(1, 10**9), F(1, 12)
    d, r = F(5, 2)*h-F(1, 2), 6000*e
    for v in (2*e-12*e, 2*e-F(1, 16), 74*e-F(1, 4)):
        check("features", v < -2*e)
    check("features", 4*e+9*24*e < 300*e)
    check("chart", d+130*e < -202*e)
    check("chart", r < h)
    for v in (r+d, F(1, 2)+2*d, 1+4*d):
        check("chart", 2500*e+v < -4*e)
    for v in (2000*e-h, (1556+512)*e-h,
              (1556+512)*e+max(h/4, 64*e)-h):
        check("trace", v < -4*e)
    for v in (4008*e-h, 4008*e-4*r, 4010*e-4*r):
        check("concentration", v < 0)
    check("concentration", -4004*2+2*2000 == -4008)
    for v in (4200*e-1+2*r, 4200*e-1+6*r, 4200*e+4*r-1):
        check("tiles", v < -4*e)
    for v in (2-8, 2-32+8, 2-32+12, 2+32-6000):
        check("reference", v < -4)
    check("reference", 2+4*5*32 < 1300)
    check("reference", 13*e-1 < -4*e)
    for v in (2125*e-r, 2060*e+2*r-1, 1900*e-1, (520+64-1000)*e):
        check("walls", v < -2*e)
    for v in (4500+2260, 4500+520+4, 4260, 2260+4, 4+4):
        check("rank", v < 12000)
    check("rank", 12000 < 40000)
    check("rank", 40000*e < F(1, 20000))
    check("rank", 3000+260 < 8000)
    check("perturbation", -99+7300*e < -4*e)


def inner(a, b):
    return sum(x*y for x, y in zip(a, b))


def solve(matrix, rhs):
    a = [list(map(F, row)) + [F(b)] for row, b in zip(matrix, rhs)]
    for i in range(len(a)):
        check("pin", a[i][i] > 0)
        a[i] = [x/a[i][i] for x in a[i]]
        for j, row in enumerate(a):
            if j != i:
                a[j] = [x-row[i]*y for x, y in zip(row, a[i])]
    return [row[-1] for row in a]


def pinned_reference():
    # Reduced open rectangles, one generator on a fixed transverse
    # component. The ordered second difference is first x of the y row.
    for w, h in ((2, 2), (2, 3), (3, 3)):
        m = w*h
        edges = [(x, x+step) for x in range(m) for step in (1, w)
                 if (step == w and x+w < m) or (step == 1 and x%w+1 < w)]
        for rho, lam in ((2, F(5, 4)), (4, F(3, 2))):
            def output(v, angles):
                rows = {(i, j): v[j]-v[i]+a for (i, j), a in zip(edges, angles)}
                return list(rows.values()) + [
                    rows[i+1, i+1+w]-rows[i, i+w]
                    for i in range(m-w) if i%w+1 < w]

            weights = [(2*rho-lam)/2]*len(edges) + [F(rho, 2)]*((h-1)*(w-1))

            def dot(a, b):
                return inner(a, [y*c for y, c in zip(b, weights)])

            free = [output([int(j==i) for j in range(m)], [0]*len(edges))
                    for i in range(m)]
            for index in range(-1, len(edges)):
                ang = [int(i==index) for i in range(len(edges))]
                if index < 0:
                    ang = [j*j-i*i for i, j in edges]
                fixed = output([0]*m, ang)
                minimum = None
                for pin in range(m):
                    cols = [c for i, c in enumerate(free) if i != pin]
                    mat = [[dot(x, y) for y in cols] for x in cols]
                    rhs = [-dot(x, fixed) for x in cols]
                    phi = solve(mat, rhs)
                    v = phi[:pin]+[0]+phi[pin:]
                    residual = output(v, ang)
                    cost = dot(residual, residual)
                    check("normal", all(dot(x, residual) == 0 for x in free))
                    check("Schur", cost == dot(fixed, fixed)-inner(rhs, phi))
                    check("trial", 0 <= cost <= dot(fixed, fixed))
                    check("gauge", (cost == 0) == (index == -1))
                    if minimum is None:
                        minimum = cost
                    check("pin", minimum == cost)


def return_weights():
    for length in range(1, 6):
        for steps in product((-2, 0, 1), repeat=length):
            for start in (-2, 0, 1):
                end = start+sum(steps)
                check("return", end**2 <= 2*start**2+2*length*inner(steps, steps))
    for h, w, tau in product(range(1, 7), range(0, 12), range(1, 5)):
        v = F(h, 7)
        b = F(w, 8)
        threshold = F(tau, 9)
        rank = int(b > threshold*v)
        check("spectral", b <= threshold*v+b*rank)
        check("spectral", rank <= b*b/(threshold*v)**2)


if __name__ == "__main__":
    powers()
    pinned_reference()
    return_weights()
    print(dict(checks))
    print(f"PASS {sum(checks.values())} exact assertions")

"""Finite determinant and thermal identities for overlap_row_pressure_dec21."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

tools = run_path(str(Path(__file__).with_name("check_overlap_row_conditioning_dec21.py")))
mul, tr, sub, add, inverse, unit, scale, det, proj = (
    tools[k] for k in ("mul", "tr", "sub", "add", "inverse", "unit", "scale", "det", "proj"))
hits = Counter()


def check(k, b):
    if not b:
        raise ArithmeticError(k)
    hits[k] += 1


def determinant():
    # The real subalgebra of quaternionic lines. Double each real entry
    # in complex coordinates to see the single-Majorana square root.
    eye = unit(4)
    q = (eye[0], eye[2])
    p = mul(tr(q), q)
    plus = mul(tr(eye[:2]), eye[:2])
    for v in (((1, 0), (0, 1), (2, 1), (-2, 2)),
              ((1, 2), (2, 4), (0, 1), (1, 1)),
              ((0, 0), (0, 0), (1, 0), (0, 1))):
        plane = proj(v)
        d = add(mul(plus, plane), mul(sub(eye, plus), sub(eye, plane)))
        check("circle", add(d, tr(d)) == scale(2, mul(d, tr(d))))
        check("noncommuting", mul(p, d) != mul(d, p) or d == scale(0, eye))
        for m in (F(1, 2), F(1, 7), F(3, 19)):
            dm = add(d, scale(m, sub(eye, d)))
            resp = scale(m, mul(sub(eye, d), inverse(dm)))
            b = mul(q, mul(resp, tr(q)))
            coeff = Counter()
            for selected in combinations(range(4), 2):
                mismatch = set(selected) ^ {0, 1}
                submat = tuple(tuple(plane[i][j] for j in selected) for i in selected)
                coeff[len(mismatch & {0, 2})] += det(submat)*m**len(mismatch)
            check("mass", sum(coeff.values()) == det(dm) > 0)
            check("first derivative", sum(x*i for i, x in coeff.items()) ==
                  (b[0][0]+b[1][1])*det(dm))
            for k in range(1, 16):
                w = F(k, 4)
                tilt = add(eye, scale(w-1, p))
                target = sum(x*w**i for i, x in coeff.items())
                full = add(d, scale(m, mul(sub(eye, d), tilt)))
                small = add(unit(2), scale(w-1, b))
                check("mass square", det(full) == target == det(dm)*det(small))
                doubled = tuple(tuple(x*int(i == j) for x in row for j in (0, 1))
                                for row in small for i in (0, 1))
                check("two complex components", target**2 == det(dm)**2*det(doubled))
                ident = scale((w+1)/2, add(unit(2),
                              scale((w-1)/(w+1), sub(scale(2, b), unit(2)))))
                check("log argument", small == ident and abs((w-1)/(w+1)) < 1)


def powers(a, n):
    result = [unit(len(a))]
    for _ in range(n):
        result.append(mul(result[-1], a))
    return result


def telescope():
    f = ((0, 1, 0, 0), (-1, 0, 0, 0), (0, 0, 0, 1), (0, 0, -1, 0))
    a = ((F(2, 3), F(1, 3)), (F(-1, 3), F(2, 3)))
    g = ((F(3, 5), 0), (0, F(-4, 5)), (F(4, 5), 0), (0, F(3, 5)))
    check("isometry", mul(tr(g), g) == unit(2))
    d = sub(mul(g, a), mul(f, g))
    ap, fp = powers(a, 25), powers(f, 25)
    for k in range(1, 26):
        v = scale(0, g)
        for i in range(k):
            v = add(v, mul(mul(fp[i], d), ap[k-i-1]))
        check("ordered telescope", v == sub(mul(g, ap[k]), mul(fp[k], g)))
        y = mul(tr(g), mul(fp[k], g))
        check("diagonal trace", y[0][0]+y[1][1] == fp[k][0][0]+fp[k][1][1])


def aliases():
    # Group exponents before evaluating any root. Averaging the phases
    # over aliases keeps only differences divisible by the cell side.
    for a in (1, 3, 9, 27, 81):
        for n in (32, 96):
            for seam in (-1, 1):
                coeff = defaultdict(F)
                for x, y in product(range(a), repeat=2):
                    diff = x-y
                    if diff % a == 0:
                        k, residue = divmod(diff//a, n)
                        coeff[residue] += F(seam**k, a)
                    else:
                        colors = Counter((j*diff) % a for j in range(a))
                        check("full nontrivial subgroup", len(colors) > 1 and
                              min(colors.values()) == max(colors.values()))
                check("cell normalization", dict(coeff) == {0: 1})
                for l in (-n//2, -2, 0, 1, n//2-1):
                    powers2 = [(2*l + int(seam == -1)+2*j*n) % (2*n*a)
                               for j in range(-(a//2), a//2+1)]
                    check("root list", len(set(powers2)) == a and
                          all((j-(2*l+int(seam == -1))) % (2*n) == 0 for j in powers2))
    for q2, z in product(range(320), (F(1, 2), F(2), F(5, 7))):
        y = z*z/(z*z+F(q2, 4))
        check("half symbol", y == 4*z*z/(4*z*z+q2) and 0 < y <= 1)
        check("Clifford product", y*y+(y/(2*z))**2*q2 == y)
    for a in (3, 9, 27, 81, 243):
        v = (32*a)**4
        r = 6*v//a**4
        for t in range(20):
            check("tilted exception", (12*t+1)*v//a**4-t*r > t*r)
        check("relative size", F(r, v//a**2) == F(6, a*a))
    check("mesoscopic exponents", F(1, 2) < F(3, 5) < F(5, 8))


if __name__ == "__main__":
    determinant()
    telescope()
    aliases()
    print(dict(sorted(hits.items())))
    print("PASS", sum(hits.values()), "exact assertions")

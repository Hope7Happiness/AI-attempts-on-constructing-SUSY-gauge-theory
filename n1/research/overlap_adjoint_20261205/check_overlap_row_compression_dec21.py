"""Exact finite tests of overlap_row_compression_dec21."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path

ops = run_path(str(Path(__file__).with_name("check_overlap_row_resolvent_dec21.py")))
add, sub, mul, scale, unit, inverse, tr, n2 = (
    ops[k] for k in ("add", "sub", "mul", "scale", "unit", "inverse", "transpose", "norm2"))
tree = run_path(str(Path(__file__).with_name("check_overlap_row_spectrum_dec21.py")))
hits = Counter()


def check(key, assertion):
    if not assertion:
        raise AssertionError(key)
    hits[key] += 1


def mass():
    eye = unit(2)
    gamma = ((1, 0), (0, -1))
    for h, k in product(range(0, 16), range(1, 12)):
        u = F(h, k)
        x = (1-u*u)/(1+u*u)
        y = 2*u/(1+u*u)
        d = scale(F(1, 2), sub(eye, ((x, y), (-y, x))))
        a = mul(gamma, d)
        v = mul(tr(d), d)
        check("circle", mul(a, a) == v == scale(F(1, 2), add(d, tr(d))))
        for m in (F(1, 2), F(1, 3), F(1, 11), F(1, 257)):
            t2 = m*m/(1-m*m)
            dm = add(scale(m, eye), scale(1-m, d))
            inv = inverse(dm)
            resp = mul(scale(m, sub(eye, d)), inv)
            den = inverse(add(v, scale(t2, eye)))
            split = mul(add(scale(t2, eye), scale(m/(1+m), mul(a, gamma))), den)
            check("resolvent", split == scale(m, inv))
            check("response", resp == scale(m/(1-m), sub(inv, eye)))
            check("kernel", (resp == eye) == (h == 0))
            u2 = sub(scale(2, resp), eye)
            check("unitarity", mul(tr(u2), u2) == eye and
                  mul(tr(resp), resp) == scale(F(1, 2), add(resp, tr(resp))) ==
                  mul(scale(t2, sub(eye, v)), den))
            for width in (1, 3, 27):
                check("inverse", scale(F(1, width), inv) ==
                      add(scale(F(1, width), eye), scale((1-m)/(m*width), resp)))


def rectangular():
    rotations = (((0, -1), (1, 0)), unit(2),
                 ((F(3, 5), F(4, 5)), (F(-4, 5), F(3, 5))))
    frames = [tuple(r + s for r, s in zip(scale(x, o), scale(y, p)))
              for o, p, (x, y) in product(rotations, rotations,
                                         ((1, 0), (0, 1), (F(3, 5), F(4, 5))))]
    for f, g, o in product(frames, frames, rotations):
        check("coisometry", mul(f, tr(f)) == mul(g, tr(g)) == unit(2))
        left = sub(mul(tr(f), o), tr(g))
        right = sub(mul(tr(g), tr(o)), tr(f))
        check("two ends", n2(left) == n2(right) and right == scale(-1, mul(left, tr(o))))
    for a in (1, 3, 9, 27, 81):
        r = 12 * 32**4
        check("charge and spin", F(4, r*a**4) == F(1, 3*(32*a)**4))
        check("pair count", sum((a-abs(i)) for i in range(1-a, a))**4 == a**8)
        check("displacements", (2*a-1)**4 <= 16*a**4)
    for i in range(27):
        xs = [frames[(j*j+i*j+3*i) % len(frames)] for j in range(81)]
        costs = [sum(n2(sub(x, y)) for x in xs) for y in set(xs)]
        check("representative", min(costs)*len(costs) <= sum(costs))


def walk(start, seq, a):
    n = a*32
    val = tree["identity"]
    x = list(start)
    for axis, h in seq:
        for _ in range(abs(h)):
            if h < 0:
                x[axis] -= 1
            idx = (axis + sum((2+i)*(j % n)**2 for i, j in enumerate(x))) % 4
            o = tree["rotations"][idx]
            if h < 0:
                o = tuple((1 if j > 0 else -1)*(i+1)
                          for k in (1, 2, 3) for i, j in enumerate(o) if abs(j) == k)
            else:
                x[axis] += 1
            val = tree["mul"](val, o)
            check("signed run inside", all(0 <= z-y < a for z, y in zip(x, start)))
    sign = (-1)**(x[3]//n-start[3]//n)
    return tuple(x), tuple(sign*u for u in val)


def paths():
    for a in (3, 9, 27):
        start = (32*a-1, 1, 32*a-2, 32*a-a//2)
        for k in range(108):
            x = [(k*(i+3)+i*i+k//7) % a for i in range(4)]
            y = [(k*k+2*i+k*(1-i)+1) % a for i in range(4)]
            via = tree["path"](x, a) + [(i, y[i]-x[i]) for i in range(4)]
            direct = tree["path"](y, a)
            ref = walk(start, sorted(direct, key=lambda u: u[0]), a)
            check("negative cancellation", walk(start, sorted(via, key=lambda u: u[0]), a) == ref)
            check("same lifted endpoint", walk(start, via, a)[0] == walk(start, direct, a)[0])


if __name__ == "__main__":
    mass()
    rectangular()
    paths()
    print(dict(sorted(hits.items())))
    print("PASS", sum(hits.values()), "exact assertions")

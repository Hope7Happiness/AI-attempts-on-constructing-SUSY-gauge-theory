"""Finite exact checks of the centered angular comparison."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path
from sympy import I, Matrix, cancel, conjugate, diag, eye, zeros

flux = run_path(str(Path(__file__).with_name("check_wilson_ward_flux_dec20.py")))
mul, bar, rot, one, basis, link = (
    flux[k] for k in ("mul", "bar", "rot", "one", "basis", "link"))
checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


def rotation(q):
    return Matrix([rot(q, u)[1:] for u in basis]).T


def linear(q):
    _, x, y, z = q
    return 2*Matrix([[0, -z, y], [z, 0, -x], [-y, x, 0]])


def frames():
    # The common frame and two distinct outer frames are independent.
    units = [link((1, 2, k, 4), j) for k, j in product(range(3), range(4))]
    units.append(one)
    seen = False
    for k, q in enumerate(units):
        t = rotation(q)
        check(t.T*t == eye(3))
        check((t-eye(3)).trace()*2 == -((t-eye(3)).T*(t-eye(3))).trace())
        error = t-eye(3)-linear(q)
        check((error.T*error).trace() <= 32*(1-q[0])**2)
        for j, p in enumerate(units):
            s = rotation(p)
            check((linear(q).T*linear(p)).trace() == 8*sum(
                u*v for u, v in zip(q[1:], p[1:])))
            check(linear(rot(q, p)) == t*linear(p)*t.T)
            check(rotation(mul(q, p)) == t*s)
            for w in units[::3]:
                f, h = rotation(w), rotation(units[(k+j) % len(units)])
                a, b = t-eye(3), s-eye(3)
                tr = ((f*a).T*t*(h*b)).trace()
                check(tr == (a.T*(f.T*t*h)*b).trace())
                seen |= tr != (a.T*(h.T*t*f)*b).trace()
    check(seen)
    for j in range(len(units)):
        pre, approx, cost = one, zeros(3), F(0)
        for k in range(24):
            a = units[(k+j) % len(units)]
            b = units[(2*k+1) % len(units)]
            v = rot(a, b if k % 2 == 0 else bar(b))
            approx += linear(v)
            cost += (1-pre[0])*(1-v[0])+(1-v[0])**2
            pre = mul(pre, v)
            e = rotation(pre)-eye(3)-approx
            check((e.T*e).trace() <= 128*(k+1)*cost)


def resolvents():
    h = Matrix([[0, 1, I], [1, -I, 0], [0, -1, 0]])
    check(h*h.H != h.H*h)
    for a, b in product(range(-2, 3), repeat=2):
        z = (a+b*I)/7
        if z == 0:
            continue
        d = eye(3)-z*h/4
        g = d.inv()
        k = eye(3)+z*h/4
        t = eye(3)+conjugate(z)*h.H/4+diag(0, 1, 0)/13
        l, u = d*k-eye(3), d.H*t-eye(3)
        check((g-k+g*l).applyfunc(cancel) == zeros(3))
        err = g-k+t.H*l-u.H*k*l
        check((err+u.H*g*l*l).applyfunc(cancel) == zeros(3))
        check(cancel((g-eye(3)).trace()/z-(h*g).trace()/4) == 0)


def dyadic():
    for k in range(1, 32):
        r = 2**k
        check(sum(2**i for i in range(k+1)) < 2*r)
        check(F(r**4, r**6)*r == F(1, r))
        check(F(r**4, r**6)*r**2 == 1)
        check(F(r**4*r, r**6) == F(1, r))
    for x, y in product(product(range(-2, 3), repeat=2), repeat=2):
        z = [i-j for i, j in zip(x, y)]
        v = sorted(1+sum(map(abs, a)) for a in (x, y, z))
        check(2*v[1] >= v[2])
    for n in (15, 16):
        for x, u, v in product(range(n), range(-3, 4), range(-3, 4)):
            seam = (x+u)//n+((x+u) % n+v)//n+((x+u+v) % n-u-v)//n
            check(seam == 0)


def rates():
    eps, a = F(1, 100000), F(501, 2000)
    b, delta = F(1)+eps, F(51, 200)
    c, total = -b, 1-eps/4
    for k in range(2, 221):
        c *= (k-1-b)/k
        total += c/4
        check(c > 0 and total < 1)
        check(4*(1-total) == (k-b)*c/b)
    check(a < delta and 5*a < 1+delta)
    check(15*eps < 1/b and 1-1/b < eps)
    check(1+delta-a*15*eps > F(11, 10))
    check(F(3, 2)-a*(F(3, 2)+15*eps) > F(11, 10))
    check(F(3, 2)-a*(F(1, 2)+16*eps) > 1+delta)
    check(2*delta < 1 and delta < F(4, 5))
    check(4*a > 1 and 4*a < F(11, 10))


if __name__ == "__main__":
    frames()
    resolvents()
    dyadic()
    rates()
    print(f"PASS Wilson centered hopping: {checks} exact checks")

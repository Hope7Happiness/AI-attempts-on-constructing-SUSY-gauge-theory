"""Exact thermal Ward secant calculations, using both signed energy sheets."""
from fractions import Fraction as F
from itertools import product

count = 0


def check(condition):
    global count
    if not condition:
        raise AssertionError(count)
    count += 1


def sinh(r):
    # r = exp(E).
    return (r-1/r)/2


def f(r, t, n):
    return r**(n-t)/(1+r**n)


def measure(components):
    # Rows with the same energy must be grouped before taking a ratio.
    rows = {}
    for r, weight, electric, magnetic in components:
        u, v, w, z = rows.get(r, (0, 0, 0, 0))
        rows[r] = (u+weight*(electric+magnetic)**2, v+weight*electric**2,
                   w+weight*magnetic**2, z+weight*electric*(electric+magnetic))
    for u, v, w, z in rows.values():
        check(2*z == u+v-w)
        check((v-w)**2 <= 2*u*(v+w))
        if not u:
            check(v == w and not z)
    return rows


def solve(rows, n):
    t = n//3
    p = {}
    for r, (u, v, w, z) in rows.items():
        if u:
            p[r] = u, sinh(r)*F(v-w, u)
        check((f(r, t-1, n)-f(r, t+1, n))/2 == sinh(r)*f(r, t, n))

    def read(sign):
        def value(j, i):
            return sum(row[j]*f(r**sign, i, n) for r, row in rows.items())
        full = value(0, t)
        dr = (value(0, t-1)-value(0, t+1))/2
        dw = (value(3, t-1)-value(3, t+1))/2
        d = sum(u*a*f(r**sign, t, n) for r, (u, a) in p.items())
        check(2*dw == dr+sign*d)
        return full, dr, dw, sign*dr/full, d/full

    fp, rp, wp, xp, dp = read(1)
    fm, rm, wm, xm, dm = read(-1)
    c1, c2 = fp-fm, fp+fm
    dc1, dc2 = -rp+rm, -rp-rm
    tau1, tau2 = -wp-wm, -wp+wm
    # Use the two original current identities before cancellation.
    s1, s2 = dc2-2*tau1, dc1-2*tau2
    num = s2*tau1-s1*tau2
    det = c1*tau2-c2*tau1
    w = c1*dc1-c2*dc2
    check(num == 2*(rp*wm-rm*wp))
    check(det == 2*(fp*wm+fm*wp))
    check(w == 2*(fp*rm+fm*rp) == 2*fp*fm*(xp-xm) and w > 0)
    check((num == det == 0) == (dp == -xp and dm == -xm))
    total, slope, negint = F(0), F(0), F(0)
    for r, q in product(p, repeat=2):
        x, y = sinh(r), sinh(q)
        u, a = p[r]
        v, b = p[q]
        k = f(r, t, n)*f(1/q, t, n)-f(1/r, t, n)*f(q, t, n)
        pi = (x-y)*k*u*v/w
        check(pi >= 0 and (pi == 0) == (r == q))
        if x != y:
            total += pi
            slope += pi*(a-b)/(x-y)
            negint += pi*(y*a-x*b)/(x-y)
    check(total == 1)
    check(2*det == w*(1+slope))
    check(2*num == w*negint)
    for target, q in product((F(-1, 5), F(0), F(1, 73)), (F(-1), F(0), F(2, 5))):
        ep = dp-q*xp+(1+q)*target
        em = dm-q*xm+(1+q)*target
        margin = abs(1+q)*(xp-xm)-abs(ep)-abs(em)
        check(2*det/w == 1+q+(ep-em)/(xp-xm))
        check(2*(num-target*det)/w == ((xm-target)*ep-(xp-target)*em)/(xp-xm))
        if margin > 0:
            check(det and abs(num/det-target)*margin
                  <= abs(xm-target)*abs(ep)+abs(xp-target)*abs(em))
    return num, det, w


def test():
    grid = (F(1, 2), F(3, 4), F(1), F(12, 11), F(5, 3))
    for n in (36, 39, 48):
        for j, k in product(range(-4, 5), repeat=2):
            c = [(r, i+2, (j*i-k) % 7-3, (k*i+j) % 5-2) for i, r in enumerate(grid)]
            c.extend([(grid[1], 3, 1, 2), (grid[1], 1, -3, 2), (grid[3], 2, 1, 4),
                      (F(2), 7, -2, 2)])
            solve(measure(c), n)
        for target, q in product((F(-3, 8), F(0), F(1, 15)), (F(-1), F(0), F(1, 2), F(-2))):
            c = []
            for r in grid:
                if r == 1:
                    continue
                a = q-(1+q)*target/sinh(r)
                c.append((r, 1, (1+a)/2, (1-a)/2))
            num, det, w = solve(measure(c), n)
            check(2*det == (1+q)*w)
            check(num == target*det)
            check((num == det == 0) == (q == -1))


if __name__ == "__main__":
    test()
    print("Wilson Ward secants:", count, "exact assertions")

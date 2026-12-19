"""Exact checks for overlap_flat_cost_dec19.md. Python standard library."""
from fractions import Fraction as Q
from itertools import product


count = 0


def check(test):
    global count
    if not test:
        raise AssertionError(count)
    count += 1


def squares():
    for n in (8, 12, 16, 32, 96, 288):
        # Fix both transverse coordinates. Top spatial links are eliminated
        # before the lower slices and are still Haar variables at this step.
        selected = set()
        bottom = set()
        for t in range(n-4, -1, -2):
            for x in range(0, n, 2):
                top = {(t+2, x), (t+2, x+1)}
                base = {(t, x), (t, x+1)}
                check(not (top & selected))
                check(not (base & selected))
                check(t+2 < n and x+1 < n)
                check(not (base & bottom))
                selected.update(top)
                bottom.update(base)
        check(len(selected) // 2 == (n//2)*(n//2-1))
        check(len(selected) * 4 >= n*n)
        check(3*n**4+1 - 3*(n**4-n**3) == 3*n**3+1)
        for a in range(2*n+1):
            # N sqrt(s) = a/2, simplified to integer arithmetic.
            check((2*(a//2)+1)**4 * 16 >= a**4)


def values(s, v):
    a = s+(1-s)*v
    b = 4*s+(1-4*s)*v
    f = s*s*(1-v)**2/(a*b)
    d = -s*s*(1-v)*(a+b)/(a*a*b*b)
    check(d == s/3*(1/b**2-1/a**2))
    check(0 <= f <= Q(1, 4))
    check(0 <= -d <= 8*s*s/(s+v)**3)
    check(-v*d <= 8)
    if v <= 3*s:
        check(-s*d >= Q(1, 10000))
    return f, d


def tangent():
    for n in (3, 8, 32, 96, 288, 864, 2592):
        for factor in (1, 2, 3):
            s = Q(factor, 4*n*n)
            vlist = sorted({Q(i, 32) for i in range(33)} |
                           {s*i for i in range(8)})
            data = {v: values(s, v) for v in vlist}
            check(data[0] == (Q(1, 4), -Q(5, 16)/s))
            for v, u in product(vlist, repeat=2):
                f, d = data[v]
                g, h = data[u]
                check(g-f-d*(u-v) >= 0)
                check((h-d)*(u-v) >= 0)
                check(abs(d*(u-v)) <= s/3*abs(u-v) * (
                    1/(s+(1-s)*v)**2+1/(4*s+(1-4*s)*v)**2))
            # Isospectral exchange with a null slot, commutator first
            # variation zero. Reverse the eigenbasis by a rotation.
            u = Q(1, n)
            f, d = data[0]
            g, h = values(s, u)
            check((g-f-d*u)+(f-g+h*u) == -(d-h)*u)
            check(d*u == -Q(5*n, 4*factor))
            check((d-h)*u < -Q(n, factor))
            check((g-f)+(f-g) == 0)


if __name__ == "__main__":
    squares()
    tangent()
    print(f"Overlap Haar order, flat tangent and cancellation: {count} checks passed.")

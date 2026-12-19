"""Rational checks for rank deletion, cyclic products and the physical window."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import ceil, comb, prod

counts = Counter()


def check(name, result):
    if not result:
        raise AssertionError(name)
    counts[name] += 1


def clipping():
    # Paired skew coordinates. Include zeros and delete arbitrary whole pairs.
    clip = F(1, 4)
    threshold = clip/8
    for values in combinations_with_replacement((F(0), F(1, 64), threshold,
                                                 F(1, 8), clip, F(1)), 6):
        n = 2*sum(x <= threshold for x in values)
        floored = prod(max(clip, x) for x in values)
        for h in range(4):
            bound = clip**(-h)*floored*(threshold/clip)**max(0, n//2-h)
            for keep in combinations(values, len(values)-h):
                check("retained pairs", prod(keep) <= bound)
    for i in range(4, 24):
        b = 3**i
        n = b*32
        xb = F(2, b+1)
        check("terminal strength", xb*n <= 64)
        # Square the endpoint x_b*sqrt(N^(3/2)) <= 64*N^(-1/4).
        check("upper mass", xb**2*n**2 <= 4096)
        for j in range(1, i):
            h = 3**j
            if 9*h > b:
                continue
            p, parents = (h//9)**3, (b//(9*h))**4
            if j >= 2:
                check("maximal stack", p*parents*32**4*9**7*h == n**4)
            for radix in (9, 81):
                if radix*h > b:
                    continue
                parents = (b//(radix*h))**4
                m = (h//3)**3*parents*32**4
                check("word count", 27*radix**4*h*m == n**4)
                eta = F(1, 2*i+1)
                length = 2*h//3
                k0 = ceil(10*n**4*eta/length)
                rb = ceil(n**4*eta/b)
                check("ceiling", F(k0+4*rb, m)
                      <= 27*radix**4*(15*eta+4*eta*h/b+F(5*h, n**4)))


def cyclic(v, a, k):
    if v == 0:
        return a*a
    if v == 1:
        return F(1)
    # sinh(k u)^2 = (cosh(2 k u) - 1)/2, sinh(u)=y/k.
    y2 = v/((1-v)*a*a)
    c = 1+2*y2/k**2
    prev, cur = F(1), c
    for _ in range(1, k):
        prev, cur = cur, 2*c*cur-prev
    return v*(cur+1)/(cur-1)


def ordered():
    grid = [F(0), F(1, 999), F(1, 9), F(1, 2), F(9, 10), F(1)]
    for a, k in product((F(1, 256), F(1, 7), F(1)), (2, 3, 4, 7)):
        table = {v: cyclic(v, a, k) for v in grid}
        for v, value in table.items():
            check("single quartet", max(v, (1-v)*a*a) <= value <= v+(1-v)*a*a)
            if k == 2:
                check("mass quotient", value == (v+2*a*a*(1-v))**2/(v+4*a*a*(1-v)))
        for vs in combinations_with_replacement(grid, 5):
            z = vs.count(0)
            rk = prod(table[v] for v in vs)
            check("product", prod(vs) <= rk <= prod(v+a*a*(1-v) for v in vs))
            for j in range(1, 5):
                largest = prod(a*a*(1-v) for v in vs[:j])*prod(vs[j:])
                coef = sum(prod(a*a*(1-v) if i in sub else v
                                for i, v in enumerate(vs))
                           for sub in combinations(range(len(vs)), j))
                check("ordered", largest <= coef <= comb(5, j)*largest)
                check("forced", (z <= j or coef == 0) and largest <= rk)
                if z:
                    t = F(j, 5)
                    check("saturation", t**(2*z)*largest <= t*t*rk)
                else:
                    high = a*a*(1-vs[-1])/vs[-1]
                    check("later term", prod(vs)*high**j <= largest)
    for root in range(4, 120):
        k = root**2
        check("remaining factors", (1+F(4, root))**(k-root) > 3**root)


def powers():
    # Exponents of beta, ell, 1+log(1/eta), respectively.
    def add(*xs):
        return tuple(sum(vals) for vals in zip(*xs))

    def scale(q, xs):
        return tuple(q*x for x in xs)

    s = (F(-3, 2), 33, 0)
    eta = add(s, (1, 0, 0))
    density = add(s, (-1, 0, 0))
    check("translation", scale(F(4, 3), eta) == (F(-2, 3), 44, 0))
    check("contact", scale(F(2, 3), eta) == (F(-1, 3), 22, 0))
    check("fixed L", scale(F(1, 6), add(density, (2, 0, 0)))
          == (F(-1, 12), F(11, 2), 0))
    for power, log_cost, target in (
        (F(4, 3), 0, (F(-11, 36), F(-11, 6), 0)),
        (F(5, 4), 0, (F(-5, 16), F(-11, 8), 0)),
        (F(1), 1, (F(-1, 3), 0, F(1, 6))),
    ):
        budget = add(scale(-power, eta), (0, 0, log_cost))
        window = scale(F(1, 6), add(density, budget))
        check("window", window == target)
        check("inverse error", add(density, budget, scale(-6, window)) == (0, 0, 0))
        check("empty probability", 0 < budget[0] < 1)
    check("shell sum", 1/(1-F(1, 8))**2 == F(64, 49))
    for k in range(2, 123, 2):
        check("cell error", -F(1, 8)+F(4*k, 64*k) == -F(1, 16))
        check("cell rank", F(1, 8)+F(1, 16*k) < F(12, 7)-F(1, 2))
        check("slope threshold", 2*k*F(1, 3*k) == F(2, 3))
    for rho in (1-F(256, 9**4), F(33, 9**4), F(40, 81**3)):
        for j in (1, 2, 9, 37, 76):
            check("group mass", rho**j+(1-rho)*sum(rho**i for i in range(j)) == 1)


if __name__ == "__main__":
    clipping()
    ordered()
    powers()
    print(dict(counts))
    print(sum(counts.values()), "exact assertions passed")

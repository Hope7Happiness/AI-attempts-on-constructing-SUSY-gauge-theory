"""Exact finite tests for the response area and its two chiral contributions."""
from fractions import Fraction as F
from itertools import product

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def minus(x):
    return max(0, -x)


def field(s, t, i, j, pos, neg):
    # Independent tilted pairs. Same chirality gives s+k*t and
    # opposite chirality gives 1+k*s*t. Deterministic lines shift counts.
    law = {(i, j): s**i*t**j}
    wp = wm = 0
    for k, same in [(k, False) for k in pos]+[(k, True) for k in neg]:
        new = {}
        options = [(1, 0, s), (0, 1, k*t)] if same else [(0, 0, 1), (1, 1, k*s*t)]
        for (a, b), w in law.items():
            for da, db, u in options:
                key = (a+da, b+db)
                new[key] = new.get(key, 0)+u*w
        law = new
        if same:
            wp += s*k*t/(s+k*t)**2
        else:
            wm += k*s*t/(1+k*s*t)**2
    check(all((a+b) % 2 == 0 for a, b in law))
    h = sum(law.values())
    a = sum(i*w for (i, j), w in law.items())/h
    c = sum(j*w for (i, j), w in law.items())/h
    check(sum(i*j*w for (i, j), w in law.items())/h-a*c == wm-wp)
    return law, h, a, c, wp, wm


def test(s, t, k):
    cases = [(1, 0, 0, [k], []), (2, 0, 0, [], [1, k]),
             (k, 0, 0, [1, 2], [3, 1]), (k**2, 0, 2, [], []),
             (2*k, 4, 0, [], []), (1, 3, 3, [2], [])]
    weights = [row[0] for row in cases]
    fields = [field(s, t, *row[1:]) for row in cases]
    h = sum(w*f[1] for w, f in zip(weights, fields))

    def joint(fun):
        return sum(w*sum(v*fun(i, j) for (i, j), v in f[0].items())
                   for w, f in zip(weights, fields))/h

    def gauge(fun):
        return sum(w*f[1]*fun(*f[2:]) for w, f in zip(weights, fields))/h

    a, c = joint(lambda i, j: i), joint(lambda i, j: j)
    va = joint(lambda i, j: (i-a)**2)
    vb = joint(lambda i, j: (j-c)**2)
    cov = joint(lambda i, j: (i-a)*(j-c))
    check(a > 0 and c > 0 and va*vb > cov**2)
    g = gauge(lambda i, j, u, v: (i-a)*(j-c))
    wp, wm = gauge(lambda i, j, u, v: u), gauge(lambda i, j, u, v: v)
    check(cov == g+wm-wp)
    z = a/(a+c)
    # Differentiate the ratio of unnormalized first moments.
    zx = joint(lambda i, j: i*(i-z*(i+j)))/(a+c)
    zy = joint(lambda i, j: j*(i-z*(i+j)))/(a+c)
    area = c*zx-a*zy
    check(area == joint(lambda i, j: ((1-z)*i-z*j)**2) > 0)
    check(area == (c*c*va-2*a*c*cov+a*a*vb)/(a+c)**2)
    gv = gauge(lambda i, j, u, v: ((1-z)*i-z*j)**2)
    d = (1-2*z)**2
    check(area == wp+d*wm+gv)
    check(gv >= (1-d)*minus(g))
    check(wp+minus(g) <= area+d*minus(cov))
    lost = wp+minus(g)-minus(cov)
    check(0 <= lost == min(wp+minus(g), wm+minus(-g)) <= area)
    check(abs(g)+wp+wm-abs(cov) == 2*lost)
    return g, cov


if __name__ == "__main__":
    grid = [F(1, 71), F(1, 13), F(1, 3), F(7, 8), F(1)]
    vals = [test(s, t, k) for s, t in product(grid, repeat=2)
            for k in (1, 2, 9, 51, 123)]
    check(all(min(x) < 0 < max(x) for x in zip(*vals)))
    for L in (3, 9, 71, 10001):
        for k in range(1, 15):
            s = F(1, L)+(1-F(1, L))*k/15
            t = 1/(L*s)
            law, h, a, c, wp, wm = field(s, t, 0, 0, [L], [])
            check(h == 2 and a == c == F(1, 2) and wp == 0 and wm == F(1, 4))
            check(1-1/(1+L*s*t) == F(1, 2))
            eps = F(k, 15)
            check(2*(1/(2*eps)-F(1, 2)) == 1/eps-1)
    print("Overlap response area:", count, "exact assertions")

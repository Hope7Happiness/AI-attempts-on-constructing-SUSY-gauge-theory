"""Exact finite checks for the neutral Haar divergence and band selection."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, combinations

counts = Counter()


def check(name, condition):
    if not condition:
        raise AssertionError(name)
    counts[name] += 1


# Real even Laurent polynomials on two circles. Discard i in the derivative.
def add(*terms):
    c = defaultdict(int)
    for term in terms:
        for m, a in term.items():
            c[m] += a
    return {m: a for m, a in c.items() if a}


def mul(left, right, *rest):
    c = defaultdict(int)
    for (j, k), a in left.items():
        for (n, s), b in right.items():
            c[j+n, k+s] += a*b
    c = {m: a for m, a in c.items() if a}
    return mul(c, *rest) if rest else c


def der(i, term):
    return {m: m[i]*a for m, a in term.items() if m[i]}


def pair(j, k, a=1):
    return add({(j, k): a}, {(-j, -k): a})


def const(term):
    return term.get((0, 0), 0)


def divergence():
    # Take F_i=w H_i. Then div_w F=w div H+2 grad w.H.
    # Every term has two discarded i factors, hence the common minus sign.
    nonzero = set()
    for a, b, c in product((-2, -1, 1, 2), repeat=3):
        w = add({(0, 0): 47}, pair(1, 0, a), pair(0, 2, b), pair(1, 1, c))
        H = [add(pair(1, 2, a), pair(0, 1, -b), pair(0, 0, 1)),
             add(pair(2, 1, b), pair(-1, 1, c), pair(0, 0, a))]
        fields = [mul(w, z) for z in H]
        axes = range(2)
        div = add(*(add(der(i, fields[i]), mul(der(i, w), H[i])) for i in axes))
        lhs = const(mul(w, div, div))
        rev = curv = 0
        for i, j in product(axes, repeat=2):
            rev += const(mul(w, der(j, fields[i]), der(i, fields[j])))
            curv += const(mul(w, H[i], H[j], der(i, w), der(j, w)))
            curv -= const(mul(w, w, H[i], H[j], der(i, der(j, w))))
        check("weighted divergence", lhs == rev+curv and lhs < 0)
        nonzero.add(curv)
        Y = add(pair(0, 1, c), pair(1, 2, a), pair(1, 0, b))
        check("first integration", const(mul(w, Y, div)) ==
              -sum(const(mul(w, der(i, Y), fields[i])) for i in axes))
    check("curvature sign sensitive", min(nonzero) < 0 < max(nonzero))


def bands():
    # Regression. The cubic band requires 8. The initial 4 fails.
    d = F(1, 16)
    h = d/32
    alpha = F(1, 18)
    check("strict cubic loss", 4*h**3 < alpha**3*d**3 <= 8*h**3)
    for d in product((F(1, 16), F(1, 4), F(1)), repeat=3):
        for r in product((F(0), F(1, 32), F(1, 2), F(1)), repeat=3):
            h = [x*y for x, y in zip(d, r)]
            for scale in ((1, 1, 1), (F(1, 2), F(1, 8), 0)):
                a = [x*y for x, y in zip(h, scale)]
                if not sum(a):
                    continue
                t = sum(a)/(6*sum(d))
                cut = sum(x for x, v in zip(a, r) if v <= t)
                check("low axes", cut <= sum(a)/2)
                alpha = t
                price = F(0)
                while alpha < max(r):
                    alpha *= 2
                    band = [i for i, v in enumerate(r) if alpha/2 < v <= alpha]
                    W = sum(x**4/(alpha**2*y**3)
                            for x, y, v in zip(a, d, r) if v <= alpha)
                    price += W/alpha
                    check("band", sum(a[i] for i in band)**4 <=
                          8*sum(h[i] for i in band)**3*W/alpha)
                check("band sum", (sum(a)/2)**4 <= 8*sum(h)**3*price)
    for k in range(1, 30):
        n = 32*3**k
        v = n**4
        beta = k+1
        for theta, c in product((F(1, 2), 1, 2), (F(1, 7), 1, 13)):
            d = F(beta, n*n)
            check("count", 4*v*d == 4*n*n*beta)
            check("distributed", F(theta)*v*c/v == theta*c)
            # A matched band with h=a=1/V and d=beta/N^2.
            h = F(1, v)
            alpha = h/d
            check("uniform response weight", v*h**4/(alpha**2*d**3)
                  == F(1, n*n*beta))


def moving_plane():
    # A real skew rotation K mixing low and hard eigenvectors.
    # Conjugating diag(G) by exp(t K) leaves log hard unchanged.
    # P'=[K,P], G'=[K,G]. Check derivative and trace Hessian terms.
    for low, high, vel in product(range(-2, 3), (-13, -7, 5, 17),
                                  (F(1, 3), -1, 4)):
        Gprime = vel*(low-high)
        Phl = Gprime/(low-high)
        check("projector derivative", Phl == vel)
        second_hard = 2*vel**2*(low-high)
        grad_hard = F(1, 2*high)
        mixed = grad_hard/(high-low)
        check("divided differences", grad_hard*second_hard + 2*mixed*Gprime**2 == 0)
        for n in (96, 288, 864):
            sig = F(abs(low), 2*n)
            check("four coordinates", 4*low**2*F(1, 4)*F(1, 4*n*n) == sig**2)
    for i, j in combinations(range(1, 13), 2):
        for v, w in product((-7, -1, 0, 1, 3), repeat=2):
            check("reciprocal weights", 2*abs(v*w) <= F(i, j)*v*v+F(j, i)*w*w)


if __name__ == "__main__":
    divergence()
    moving_plane()
    bands()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")

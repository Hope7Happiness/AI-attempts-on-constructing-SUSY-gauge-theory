"""Exact level, Jacobian, slope and endpoint tests for terminal fractions."""
from fractions import Fraction as F
from itertools import product
from random import Random

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def test(R, xi, s, seed):
    z = 1-xi/R
    rng = Random(seed)
    coeff = {(i, j): rng.randrange(1, 50) for i in range(R+1)
             for j in range(6) if (i+j) % 2 == 0}
    t = s/100
    top = sum(w*s**i*(1-z)*i for (i, j), w in coeff.items() if j == 0)
    low = sum(w*s**i*t**j*(z*j-(1-z)*i) for (i, j), w in coeff.items() if j)
    check(top > 0 and low > 0)
    # Rescale all B-positive coefficients together to hit a rational point.
    h = {(i, j): w*(top/low if j else F(1)) for (i, j), w in coeff.items()}
    weights = {(i, j): w*s**i*t**j for (i, j), w in h.items()}
    H = sum(weights.values())

    def e(fun):
        return sum(w*fun(i, j) for (i, j), w in weights.items())/H

    def score(i, j):
        return (1-z)*i-z*j

    def balance(u):
        return sum(w*score(i, j)*s**i*u**j for (i, j), w in h.items())

    check(balance(t/2) > balance(t) == 0 > balance(s))
    check(all((1-xi)*j <= -score(i, j) <= z*j if j else 0 <= score(i, j) <= xi
              for i, j in h))
    a = e(lambda i, j: i)
    c = e(lambda i, j: j)
    p = e(lambda i, j: int(j == 0))
    check(a/(a+c) == z and c > 0)
    check(p >= 1-xi and p == sum(w*s**i for (i, j), w in h.items() if not j)/H)
    check(a+c <= R/z)
    num = e(lambda i, j: score(i, j)**2)
    den = e(lambda i, j: -score(i, j)*j)
    check(0 < (1-xi)*den <= num <= (z+xi)*den)
    # Independent derivative by the quotient and variance formulas.
    va = e(lambda i, j: (i-a)**2)
    vb = e(lambda i, j: (j-c)**2)
    cov = e(lambda i, j: (i-a)*(j-c))
    zx = (c*va-a*cov)/(a+c)**2
    zy = (c*cov-a*vb)/(a+c)**2
    check(zy == -den/(a+c) < 0)
    check(c*zx-a*zy == num)
    check(a-c*zx/zy == (a+c)*num/den)
    slope = e(lambda i, j: i*score(i, j))/den
    check(2-R <= slope == -zx/zy <= R)
    check(e(lambda i, j: score(i, j)*(i+j*slope)) == 0)
    check(e(lambda i, j: int(j == 0)*score(i, j)) ==
          e(lambda i, j: -int(j > 0)*score(i, j)))


if __name__ == "__main__":
    for args in product((2, 4, 8), (F(1, 101), F(1, 4), F(1, 2), F(97, 101)),
                        (F(1), F(1, 3), F(2, 21)), range(7)):
        test(*args)
    for i in range(1, 100):
        # Exact upper/lower log bounds xi <= -log(1-xi) <= xi/(1-xi).
        x = F(i, 100)
        check(1-(1-x)/x*(x/(1-x)) == 0)
        check(1-(1-x)/x*x == x)
        check((1-x)*x+x*x == x)
    print("Overlap terminal fraction:", count, "exact assertions")

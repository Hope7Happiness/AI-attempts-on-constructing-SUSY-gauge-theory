"""Exact tests of the two response tails and simultaneous restrictions."""
from fractions import Fraction as F
from itertools import product
from random import Random

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def laws():
    rng = Random(1306)
    R = 8
    signs = set()
    for _ in range(320):
        # Specify fields in the tilted gauge marginal, with independent
        # paired-line occupations plus deterministic complementary counts.
        rows = []
        for j in range(5):
            p, q, r, v = (F(rng.randrange(13), 12) for _ in range(4))
            # Two opposite and two same chirality pairs
            wp = r*(1-r)+v*(1-v)
            wm = p*(1-p)+q*(1-q)
            i, k = rng.randrange(3), rng.randrange(25)
            rows.append((rng.randrange(1, 20), 2*i+p+q+r+v,
                         2*k+p+q+2-r-v, wp, wm))
        total = sum(w for w, *_ in rows)

        def e(func):
            return sum(w*func(*row) for w, *row in rows)/total

        a = e(lambda a, c, u, v: a)
        c = e(lambda a, c, u, v: c)
        check(0 < a <= R and c > 0)
        g = e(lambda i, j, u, v: (i-a)*(j-c))
        signs.add(g < 0)
        z = a/(a+c)
        d = (1-2*z)**2
        J = e(lambda i, j, u, v: ((1-z)*i-z*j)**2+u+d*v)
        vb = e(lambda i, j, u, v: (j-c)**2+u+v)
        W = e(lambda i, j, u, v: u+v)
        check(W <= c and abs(g) <= R*c)
        check(abs(g)+W <= (R+1)*c)
        check(max(0, (1-z)*(abs(g)+W)-z*vb)**2 <= J*vb)
        check(abs(1-2*z)+z >= 1-z)
        for eps in (F(1, 99), F(1, 5), F(1, 2), F(7, 8)):
            check(c < R*(1-eps)/eps or z <= eps)
            check(z <= eps or (c < R*(1-eps)/eps and a > c*eps/(1-eps)))
    check(signs == {True, False})


def cutoffs():
    for R, n in product((2, 8, 6291456), range(1, 81)):
        alpha = F(n, 80)
        lam = alpha/(32*(R+1))
        r = alpha/64
        eps = r**2
        check(0 < lam < F(1, 2))
        # -log(1-lam) <= lam/(1-lam)
        check((R+1)*lam/(1-lam)/2 <= alpha/32)
        check((r+eps)/(1-eps) <= alpha/16)
        check(R*alpha**2/(256*R) == R/(256*R/alpha**2) == (alpha/16)**2)
        check(alpha-alpha/8-4*alpha/16 == 5*alpha/8 > alpha/2)
    for q, s in product(range(1, 19), (F(1, 19), F(1, 3), F(1))):
        h = {(i, j): F(q+i+3*j, 7) for i, j in product(range(5), repeat=2)
             if not (i+j) % 2}
        top = sum(h.values())
        for t in (s/5, s):
            val = sum(w*s**i*t**j for (i, j), w in h.items())
            pure = sum(w*s**i for (i, j), w in h.items() if not j)
            mean = sum(j*w*s**i*t**j for (i, j), w in h.items())/val
            check(1-pure/val <= mean)
            check(val/pure-1 <= s**2*(top/h[0, 0]-1))


if __name__ == "__main__":
    laws()
    cutoffs()
    print("Overlap mean tails:", count, "exact assertions")

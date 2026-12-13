"""Exact finite diagnostics for the positive-mass terminal reflection."""
from fractions import Fraction as F
from itertools import product
from math import prod

count = 0


def check(value):
    global count
    if not value:
        raise AssertionError(count)
    count += 1


def retention():
    # Doubled circles represent links and vertices on the same grid.
    for n in range(9, 35):
        for span in (0, 2):
            footprints = [tuple(range(2*x, 2*x+span+1)) for x in range(n)]
            for stride in (1, 2, 3):
                selected = footprints[::stride]
                total = touches = 0
                for mirror in range(1, 2*n, 2):
                    parents = [tuple((v-mirror) % (2*n) for v in face)
                               for face in selected]
                    live = [p for p in parents if not ({0, n} & set(p))]
                    touches += len(parents)-len(live)
                    children = []
                    for side in (1, -1):
                        keep = [p for p in live if 0 < side*(p[0]-n)]
                        check(all(all(0 < side*(v-n) for v in p) for p in keep))
                        reflected = [tuple(sorted(2*n-v for v in p)) for p in keep]
                        check(len(set(keep+reflected)) == 2*len(keep))
                        children.append(len(keep)+len(reflected))
                    check(sum(children) == 2*len(live))
                    total += sum(children)
                check(touches <= 6*len(selected))
                check(total >= 2*(n-6)*len(selected))
    # A fixed number of steps per unit length gives an explicit retention.
    for n in range(128, 1024):
        steps = (n+127)//128
        check((1-F(6, n))**(4*steps) >= F(1, 2))
        check(4*steps*F(6, n) <= F(1, 2))


def terminal():
    for weights in product(range(1, 4), repeat=3):
        for a in product((1, 2, 5), repeat=3):
            z = sum(x*y for x, y in zip(weights, a))
            probability = [F(x*y, z) for x, y in zip(weights, a)]

            def mean(xs):
                return sum(p*x for p, x in zip(probability, xs))

            d = (F(1, 2), -F(1, 8), F(3, 4))
            integral = sum(x*y for x, y in zip(weights, d))
            clipped = [max(F(1, 4), abs(y)) for y in d]
            density = [F(z, x)*y/integral for x, y in zip(a, clipped)]
            check(mean(density) == sum(x*y for x, y in zip(weights, clipped))/integral)
            for s, t in product(range(1, 4), repeat=2):
                b = [F(s), F(1), F(1, 2)]
                c = [F(1, 2), F(t), F(1, 3)]
                q = mean([x*y*z0 for x, y, z0 in zip(density, b, c)])
                check(q**4 <= mean([x*x for x in density])**2
                      *mean([x**4 for x in b])*mean([x**4 for x in c]))
                check(abs(sum(x*y*b0*c0 for x, y, b0, c0
                              in zip(weights, d, b, c))) <= integral*q)
    for j in range(1, 10):
        for small, rare in product((F(1, 16), F(1, 20)), (F(1, 17), F(1, 13))):
            check(sum(prod(rare if bit else small for bit in bits)
                      for bits in product((0, 1), repeat=j)) == (small+rare)**j)


def exponents():
    for i in range(2, 83):
        alpha = F(1, 3)-F(1, 2**i)
        theta = (1-3*alpha)/8
        eps = theta/(2*alpha)
        for j in range(33):
            r = alpha*j/32   # u=beta^(-r)
            ell = r+theta
            check(0 < ell < F(1, 3))
            check(-1-r+4*ell <= -4*theta < 0)
            check(r*(1+eps)-ell <= -theta/2 < 0)
            check(4*r < 2)
            check(F(1, 2)-alpha > F(1, 6))
            check((r+theta)-r == theta)
        for j in range(2, 32):
            xi = F(1, 2**j)
            sigma = xi/16
            A = max(10**8, 1000/sigma)
            tau = 1-8*sigma
            check(tau == 1-xi/2)
            check(3+A*(tau-(1-3*sigma)) < -100)
            check(3-A*F(3, 200000) < -100)
            check(3+alpha+A < 2*A)
            check(4*alpha-100 < 0)


def sliding():
    # Enumerate possible child placements, including a point exactly
    # on a deterministic subdivision boundary.
    for M in (2, 4, 8, 16):
        for W in (M*M, M**3):
            length = W//M
            draws = W-length+1
            for j in (1, W//M**2):
                for left in range(-3, W+3):
                    right = left+2*j+3
                    hits = max(0, min(draws-1, right)-max(0, left-length+1)+1)
                    if W <= 64:
                        check(hits == sum(1 for start in range(draws)
                                          if start <= right and left < start+length))
                    check(hits <= length+2*j+3)
                    check(F(M*hits, draws) <= 1+F(12, M))
            for d in range(1, 1+W//M):
                check((d+M-1)//M <= W//M**2)
    # The continuous exponents of ell at the logarithmic endpoint.
    check(1+4*6-3*F(25, 3) == 0)
    check(6-F(25, 3) == -F(7, 3))
    check(F(25, 3)/4 == F(25, 12))
    check(4*(-F(1, 2)) == -2)
    check(-1+F(1, 2) < 0)
    # Marginal uniformity with dependent nested starts.
    for n in (39, 40, 73, 74):
        for M in (2, 4):
            probabilities = [F(1, n)]*n
            W = M*M
            while W > 1:
                draws = W-W//M+1
                probabilities = [sum(probabilities[(x-i) % n] for i in range(draws))/draws
                                 for x in range(n)]
                check(all(v == F(1, n) for v in probabilities))
                W //= M


def passage():
    for S in range(1, 14):
        for levels, n, b in product(range(11), range(1, 11), range(1, 8)):
            # n residuals, b inverse sequences. At most b levels use
            # final steps, then add up to two more residuals.
            selected = min(n, max(0, levels-b)+2)
            if selected < n:
                check((selected+b-1)*(S+1) >= (levels+1)*(S+1)-1)
            else:
                for last in (0, S//2, S):
                    check((selected+b-1)*(S+1)+last >= n*(S+1)+(b-1)*S+last)


if __name__ == "__main__":
    retention()
    terminal()
    exponents()
    sliding()
    passage()
    print("Wilson deeper propagation:", count, "exact assertions passed")

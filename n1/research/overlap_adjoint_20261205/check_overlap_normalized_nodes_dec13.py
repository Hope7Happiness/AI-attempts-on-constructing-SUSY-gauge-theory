"""Exact rational tests for normalized positive-mass interpolation."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod

count = 0


def check(condition):
    global count
    if not condition:
        raise AssertionError(count)
    count += 1


def disk_and_pairs():
    for m in (F(1, 50), F(1, 3), F(1, 2)):
        for a, b in product(range(-4, 5), repeat=2):
            if a*a+b*b > 16:
                continue
            x, y = m*a/4, m*b/4
            # Two fields with vacuum polynomials 1 and z^2/m^2.
            re, im = (x*x-y*y)/(m*m), 2*x*y/(m*m)
            check((1+re)**2+im**2 >= (1-(a*a+b*b)*F(1, 16))**2)
            for t, u in product(range(4), repeat=2):
                if not (t or u):
                    continue
                v, s = F(t*t, t*t+u*u), F(t*u, t*t+u*u)
                d2 = v+m*m*(1-v)
                l, r = [((v+x*(1-v)+y*w)**2+(w+y*(1-v)-x*w)**2)
                        for w in (s, -s)]
                check(l*r <= d2*d2)
                check(max(l, r)*m*m <= 2*d2*d2)
                check(m*m <= d2)
                # Every choice of selected inverse pairs even when l or r is zero.
                for i, j in product(range(2), repeat=2):
                    check(l**(1-i)*r**(1-j)*m**(2*(i+j)) <= 2**(i+j)*d2**2)


def pf(matrix, ids):
    if not ids:
        return F(1)
    return sum((-1)**(j-1)*matrix[ids[0]][ids[j]]
               *pf(matrix, ids[1:j]+ids[j+1:]) for j in range(1, len(ids)))


def contacts():
    # Coherent rows on three nested widths. One spin pair per width.
    widths = (1, 9, 81)
    p = [F(1), F(1, 3), F(1, 9)]
    s = [[p[i]*p[j] for j in range(3)] for i in range(3)]
    k = [[F(min(a, b)-1, 2*min(a, b)*3**abs(i-j))
          for j, b in enumerate(widths)] for i, a in enumerate(widths)]

    def form(f):
        return [[(j % 2-i % 2)*f(i//2, j//2) for j in range(6)] for i in range(6)]

    for m, v in product((F(1, 4), F(1, 64), F(1, 4096)), (0, 1)):
        pos = form(lambda i, j: k[i][j]+s[i][j]/(v+m*(1-v)))
        neg = form(lambda i, j: k[i][j]+s[i][j]/(v-m*(1-v)))
        contact = form(lambda i, j: 2*(k[i][j]+s[i][j])/(1-m))
        for i, j in product(range(6), repeat=2):
            check(neg[i][j] == contact[i][j]-(1+m)/(1-m)*pos[i][j])
        for h in range(4):
            for rows in combinations(range(6), 2*h):
                total = F(0)
                for a in range(h+1):
                    for sub in combinations(rows, 2*a):
                        rest = tuple(i for i in rows if i not in sub)
                        sign = (-1)**sum(i > j for i in sub for j in rest)
                        total += (sign*pf(contact, sub)*pf(pos, rest)
                                  *(-(1+m)/(1-m))**(h-a))
                check(total == pf(neg, rows))


def nodes():
    # Rational extrema through k=3. Tests a saturated field with zero vacuum.
    for k, ts in enumerate(((1, -1), (1, 0, -1),
                            (1, F(1, 2), F(-1, 2), -1)), start=1):
        for m in (F(1, 3), F(1, 10), F(1, 100)):
            hi = m*m/16
            lo = hi/(k+1)**2
            xs = [(hi+lo+(hi-lo)*t)/2 for t in ts]
            weights = [prod(y/(y-x) for y in xs if y != x) for x in xs]
            z = F(k+2, k)**k
            norm = sum(map(abs, weights))
            check(norm == (z+1/z)/2)
            check(min(xs) == lo and max(xs) == hi)
            for a in range(k+1):
                check(sum(w*x**a for x, w in zip(xs, weights)) == int(a == 0))
            # D=1 or D=0 on a quartet. Unnormalized weights 1 and m^{-2}.
            # In the second field the full top stays nonzero at mass zero.
            for h in range(3):
                for v in (0, 1):
                    def reading(x):
                        num = 1 if v else (0 if h == 1 else x**((2-h)//2)/m**2)
                        return num/(1+x/m**2)
                    err = abs(sum(w*reading(x) for x, w in zip(xs, weights))-reading(F(0)))
                    # Pointwise bound with p_m times gauge weight equal to one.
                    check(err**2 <= (4*norm/(9*4**k))**2*(2/m**2)**h)
    for k in range(1, 43):
        x = -F((k+1)**2+1, (k+1)**2-1)
        a, b = F(1), x
        for _ in range(1, k):
            a, b = b, 2*x*b-a
        z = F(k+2, k)**k
        check(abs(b) == (z+1/z)/2)
    for h, a, b in product(range(16), range(1, 6), range(1, 6)):
        check(sum(comb(2*h, 2*i)*a**(2*i)*b**(2*h-2*i)
                  for i in range(h+1)) <= (a+b)**(2*h))


if __name__ == "__main__":
    disk_and_pairs()
    contacts()
    nodes()
    print("Overlap normalized nodes:", count, "exact assertions")

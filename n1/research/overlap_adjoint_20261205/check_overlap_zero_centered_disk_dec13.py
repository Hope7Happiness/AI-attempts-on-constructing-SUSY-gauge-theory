"""Complex rational tests for zero-centered terminal mass disks."""
from fractions import Fraction as F
from itertools import product
from math import factorial

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


# Gaussian rationals. A charge pair in each eigenspace of the overlap.
def real(x):
    return (F(x), F())


def plus(a, b):
    return (a[0]+b[0], a[1]+b[1])


def mul(a, b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])


def scale(a, x):
    return (a[0]*x, a[1]*x)


def sub(a, b):
    return plus(a, scale(b, -1))


def norm(a):
    return a[0]**2+a[1]**2


def conj(a):
    return (a[0], -a[1])


def ratio(a, b):
    return scale(mul(a, conj(b)), 1/norm(b))


def eig(u):
    # alpha/(1-alpha) = i*u
    return (u**2/(1+u**2), u/(1+u**2))


def line(a, b, z, w):
    # One projected line on two coordinates, squared components w,1-w.
    left = sub(real(1), a)
    right = sub(real(1), b)
    p = plus(a, mul(z, left))
    q = plus(b, mul(z, right))
    det = mul(p, q)
    adj = plus(scale(mul(q, left), w), scale(mul(p, right), 1-w))
    return det, adj


def test_words():
    singular = 0
    negative = 0
    for b, s, w in product((3, 9, 27), (F(1, 5), F(1)), (F(9, 25), F(1))):
        x = F(2, b+1)
        t = s/2
        y = x*(s-t)
        sb = F(b+1, 2*b)
        cb = F(b-1, 2*b)
        check(sb*x == F(1, b))
        check(sb == cb+F(1, b))
        check(sb**2*(1+(1+x*t)**2/(s-t)**2) <= (2/s)**2)
        for u, v in product((F(0), x*t, F(3, 7)), (F(1, 3), F(-2), F(0))):
            a, other = eig(u), eig(v)
            check(norm(a) == a[0] and norm(other) == other[0])
            d, e = line(a, other, real(x*t), w)
            H = norm(plus(d, scale(e, y)))
            check(H > 0)
            for i, j in product(range(-2, 3), repeat=2):
                if i*i+j*j > 4:
                    continue
                z = (x*t*i/2, x*t*j/2)
                sign = 1 if z[0] >= 0 else -1
                if sign < 0:
                    negative += 1
                check(norm(plus(z, real(sign*y))) <= (x*s)**2)
                shifted = real(1)
                rows = []
                for f in (lambda p: p, conj):
                    det, adj = line(f(a), f(other), z, w)
                    star = plus(det, scale(adj, sign*y))
                    shifted = mul(shifted, star)
                    check(norm(star) >= norm(det)+y*y*norm(adj))
                    if norm(det):
                        inv = ratio(adj, det)
                        check(sign*inv[0] >= 0)
                        check(star == mul(det, plus(real(1), scale(inv, sign*y))))
                    else:
                        singular += 1
                    # Polynomial extension applies even at a zero of det.
                    pair = plus(scale(det, sb), scale(mul(sub(real(1), z), adj), F(1, b)))
                    row_contact = plus(scale(det, cb), scale(plus(det, mul(sub(real(1), z), adj)),
                                                             F(1, b)))
                    check(pair == row_contact)
                    check(norm(pair) <= (2/s)**2*(norm(det)+y*y*norm(adj)))
                    rows.append((det, pair))
                check(norm(shifted) <= H*H)
                for l, r in product(range(2), repeat=2):
                    word = mul(rows[0][l], rows[1][r])
                    check(norm(word) <= (2/s)**(2*(l+r))*H*H)
                    if not norm(z) and u == 0 and v and l == r == 1:
                        check(norm(word) > 0)
    check(singular > 0 and negative > 0)


def budgets():
    for h in range(21):
        for r in range(max(h, 1), 23):
            check(2**(r+h) <= 4**r)
    for m in (F(0), F(1, 11), F(1, 2), F(7, 9), F(1)):
        if m <= F(1, 2):
            check(m/(1-m) <= 2*m)
            check(1-m**2 >= F(3, 4))
        else:
            check(2 <= 4*m)
        for j in range(16):
            check(factorial(j)/(1-m/2)**j <= 2**j*factorial(j))
            if j:
                check((m/2)**(2*j) <= (m/2)**2)
                check((m/2)**j <= m/2)


if __name__ == "__main__":
    test_words()
    budgets()
    print("Overlap zero-centered disk:", count, "exact assertions")

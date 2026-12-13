"""Rational calibration, terminal contact reconstruction and max-degree response."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations
from math import comb

count = 0


def check(v):
    global count
    if not v:
        raise AssertionError(count)
    count += 1


def calibrated_polynomials():
    # Positive homogeneous degree k with vacuum one. The calibrated arguments
    # and both means are exact rationals. No gauge-law realization is asserted.
    for R, j in product((2, 4, 6, 8, 10, 12), range(2, 6)):
        for k in range(2, R+1, 2):
            u = F(1, 2**(j+2))
            sigma = F(1, 4)
            t = u/8
            lam = (k-1)*(1-(u/sigma)**k)/(1+(k-1)*8**k)
            p = 1/((k-1-lam)*sigma**k)
            q = lam/((k-1-lam)*t**k)

            def H(x, y):
                return 1+p*x**k+q*y**k
            check(0 < lam <= F(1, 4*R))
            check(k*(p+q)*u**k == H(u, u) <= 2)
            share = k*p*u**k/H(u, u)
            check(share < F(1, 4))
            check(k*p*sigma**k == H(sigma, t))
            check(k*q*t**k == lam*H(sigma, t))
            check(H(sigma, t) <= 2/(1-lam))
            check(2*share*(sigma/u)**R >= 1)
            check(t < u < sigma)
            check(H(sigma, 0)-1 >= F(3, 4*R)*H(sigma, t))
            for i in range(11):
                w = u*i/10
                check(H(w+sigma, w)-H(w, w) >= H(sigma, 0)-1)
                check(H(w+sigma, w)/H(w, w)-1 >= F(3, 8*R))
    for R, i in product(range(2, 32, 2), range(11)):
        x = F(i, 10)
        check(sum(comb(2*R, 2*h)*x**h for h in range(1, R+1)) <= 2**(2*R)*x)


def pfaffian(a):
    @lru_cache(None)
    def pf(ids):
        if not ids:
            return F(1)
        return sum((-1)**(j+1)*a[ids[0]][ids[j]]*pf(ids[1:j]+ids[j+1:])
                   for j in range(1, len(ids)))
    return pf


def contacts():
    for R in (2, 3, 4):
        ids = tuple(range(2*R))
        c = [[(j-i) if i//2 == j//2 else 0 for j in ids] for i in ids]
        K = [[(j-i)*(1+(i*j+i+j) % 5) for j in ids] for i in ids]
        pc = pfaffian(c)
        check(pc(ids) == 1)
        for b, m, sigma in product((3, 9), (F(0), F(1, 8), F(1, 2)),
                                   (F(1, 100), F(2, 3), F(1))):
            x, sb = F(2, b+1), F(b+1, 2*b)
            W = [[-sb*(c[i][j]+(1-m)*x*K[i][j]) for j in ids] for i in ids]
            full = [[c[i][j]+sigma*x*K[i][j] for j in ids] for i in ids]
            A = 1-sigma/(1-m)
            B = -sigma/(sb*(1-m))
            check(abs(A) <= 1 and abs(B) <= 4*sigma)
            check(all(full[i][j] == A*c[i][j]+B*W[i][j] for i in ids for j in ids))
            p = pfaffian(W)
            total = F(0)
            bound = F(0)
            for h in range(R+1):
                peak = F(0)
                for chosen in combinations(ids, 2*h):
                    rem = tuple(i for i in ids if i not in chosen)
                    sign = (-1)**sum(i>j for i in chosen for j in rem)
                    term = sign*A**(R-h)*B**h*p(chosen)*pc(rem)
                    check(abs(term) <= (4*sigma)**h*abs(p(chosen)))
                    peak = max(peak, abs(p(chosen)))
                    total += term
                bound += comb(2*R, 2*h)*(4*sigma)**h*peak
            check(total == pfaffian(full)(ids))
            check(abs(total) <= bound)
            p.cache_clear()
        pc.cache_clear()


if __name__ == "__main__":
    calibrated_polynomials()
    contacts()
    print("Overlap optimal pair cost:", count, "exact assertions")

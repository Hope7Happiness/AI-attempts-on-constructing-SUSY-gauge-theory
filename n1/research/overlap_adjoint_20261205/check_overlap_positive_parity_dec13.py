"""Exact tests for parity selection and the physical positive overlap interval."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import comb, prod

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def multiply(p, q):
    vals = [F()]*(len(p)+len(q)-1)
    for j, a in enumerate(p):
        for k, b in enumerate(q):
            vals[j+k] += a*b
    return vals


def real_factor(t):
    # t=m*xi in [0,1]. Substitute y=s so x*s/m=c below.
    return ([1-t, t], [t*t])


def conjugate(a, b):
    # m*xi=a+i b. Keep the conjugate in the same quadratic.
    r = a*a+b*b
    check(r <= a)
    return ([1-2*a+r, 2*(a-r), r], [r, r])


def selection():
    factors = [real_factor(t) for t in (F(), F(1, 9), F(1, 3), F(2, 3), F(1))]
    factors += [conjugate(a, b) for a, b in
                ((F(1, 2), F(1, 2)), (F(1, 2), F(1, 4)), (F(1, 4), F(1, 4)))]
    negative = tie = zero = forced = 0
    for n in range(1, 6):
        for items in combinations_with_replacement(factors, n):
            R = sum(len(v) for _, v in items)
            if R % 2:
                continue
            for c in (F(2), F(8), F(25, 2)):
                full = kept = [F(1)]
                p = []
                norms = []
                k = 0
                for f, roots in items:
                    check(sum(f) == 1 and min(f) >= 0)
                    vals = [t*c**i for i, t in enumerate(f)]
                    norms += [c*c*r for r in roots]
                    prob = vals[1]/sum(vals)
                    if len(f) == 3:
                        check(prob <= F(1, 2))
                    p.append(prob)
                    if prob > F(1, 2):
                        k += 1
                    full = multiply(full, vals)
                    kept = multiply(kept, [v if (i == 1) == (prob > F(1, 2)) else F()
                                           for i, v in enumerate(vals)])
                odd = sum(full[1::2])
                even = sum(full[::2])
                zero += int(full[0] == 0)
                parity = prod(1-2*v for v in p)
                check(even-odd == parity*sum(full))
                check(sum(kept) == prod(max(v, 1-v) for v in p)*sum(full))
                if parity <= 0:
                    tie += int(parity == 0)
                    negative += int(parity < 0)
                    kept = [F()]*(R+1)
                else:
                    check(k % 2 == 0)
                    forced += int(k > 0)
                    check(sum(kept) >= even-odd)
                check(sum(kept[1::2]) == 0)
                check(0 <= even-sum(kept) <= odd)
                check(sum(h*(full[h]-kept[h]) for h in range(0, R+1, 2)) <= R*odd)
                norms.sort(reverse=True)
                for h in range(0, R+1, 2):
                    check(kept[h]**2 <= comb(R//2, h//2)**2*prod(norms[:h]))
    check(min(negative, tie, zero, forced) > 0)


def spectral():
    # Real triangular compression T = m B. Duplicating T as T and T^T
    # gives the transposed charge relation and doubled singular values.
    # A 2-by-2 Hermitian form is PSD iff both diagonals and det are >=0.
    nonnormal = 0
    for a, b, g in product((F(1, 4), F(1, 2), F(3, 4)),
                           (F(1, 4), F(1, 2), F(3, 4)),
                           (F(-1, 8), F(), F(1, 8))):
        # T=[[a,g],[0,b]].
        lo = a-a*a
        hi = b-b*b-g*g
        off = g*(F(1, 2)-a)
        check(min(lo, hi, lo*hi-off**2) >= 0)
        nonnormal += int(g != 0)
        # The two squared singular values solve u^2-trace*u+det=0.
        tr = a*a+b*b+g*g
        det = (a*b)**2
        u = max(a*a, b*b)
        check(u*u-tr*u+det <= 0)
        check(det == prod(sorted((a*a, b*b), reverse=True)))
        for c in (F(2), F(5), F(9, 4)):
            # determinant comparison and PSD remainder of (1+cT)^*(1+cT).
            check((1+c*a)*(1+c*b) >= c*c*a*b)
            check((1+2*c*a)*(1+2*c*b) >= c*c*g*g)
            # Linear factors in dimensionless variable x*y/m.
            f = multiply(real_factor(a)[0], real_factor(b)[0])
            check(sum(t*c**i for i, t in enumerate(f)) == (1+(c-1)*a)*(1+(c-1)*b))
    check(nonnormal > 0)


def budget():
    for R in range(2, 100, 2):
        lam = F(1, 4*R)
        check(1-R*lam >= F(3, 4))
        check(2/(1-lam) <= F(16, 7))
        check(F(3, 4)-R*lam >= F(1, 2))
        a2 = F(1, 4*R)
        moment = sum(h*comb(R//2, h//2)*a2**(h//2) for h in range(2, R+1, 2))
        check(moment == R*a2*(1+a2)**(R//2-1))
        check(moment <= F(2, 7) < F(1, 2))
        for h in range(0, R+1, 2):
            for k in range(0, h+1, 2):
                check(comb((R-k)//2, (h-k)//2) <= comb(R//2, h//2))
        for c in (F(1, 2), F(1, 5), F(1, 17)):
            check(1-c*c*(F(16, 7)-1)-lam*F(16, 7) >= F(11, 28))
            check(7*F(16, 7)/F(11, 28) < 41)


if __name__ == "__main__":
    selection()
    spectral()
    budget()
    print("Overlap positive parity:", count, "exact assertions")

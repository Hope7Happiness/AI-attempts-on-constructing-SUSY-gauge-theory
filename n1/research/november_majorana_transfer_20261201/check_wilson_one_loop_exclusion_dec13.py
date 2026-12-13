"""Exact tests of the necessary Wilson mass coefficient inequalities."""
from fractions import Fraction as F
from itertools import product

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def transfer():
    for n in range(4, 36):
        for k in range(1, n//2+1):
            for j in range(1, 9):
                p = F(j, 9)
                # Both parity weights are at most p**(k/n), by nth powers.
                check((1-p)**(n-k)*p**k <= p**k)
                check(p**(n-k)*(1-p)**k <= p**k)
                check(1-(1-2*p) == 2*p)


def slopes():
    for g2, j, k in product((F(1, 4), F(1, 17), F(1, 403)),
                            range(1, 16), range(1, 17)):
        c = F(j, 16)
        alpha = F(k-4, 16)
        if alpha >= c:
            continue
        # 1/(1+x) <= log(1+x)/x <= 1 for x>0.
        x = (c-alpha)*g2
        check((c-alpha)/2 <= x/((1+x)*g2) <= (c-alpha))
        check(0 <= (c-alpha)-x/((1+x)*g2) <= (c-alpha)**2*g2)
        check((1+x)**3 >= 1+3*x)
    check(F(1, 1280) < F(1, 640) < F(1, 320) < F(9, 20))


def determinants():
    for fp, fm, rp, rm, wp, wm in product(range(-2, 3), repeat=6):
        P = 2*(rp*wm-rm*wp)
        delta = 2*(fp*wm+fm*wp)
        W = 2*(fm*rp+fp*rm)
        maximum = max(map(abs, (fp, fm, rp, rm, wp, wm)))
        check(abs(P)+abs(delta)+abs(W) <= 12*maximum**2)
        check(P+2*rm*wp == 2*rp*wm)
        check(2*(fp*wm+fm*wp)-W == 2*(fp*(wm-rm)+fm*(wp-rp)))


if __name__ == "__main__":
    transfer()
    slopes()
    determinants()
    print("Wilson one-loop exclusion:", count, "exact checks")

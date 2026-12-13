"""Exact endpoint spectral assignment, tails and cumulative reversal tests."""
from fractions import Fraction as F
from itertools import product

checks = 0


def check(condition):
    global checks
    if not condition:
        raise AssertionError(checks)
    checks += 1


def dispersion():
    d = F(2591, 2592)
    s0 = (1/d-d)/2
    check(d-(1/d+d)/2 == -s0)
    # Leading density divided by 2 for the radial measure, with pi^2 removed.
    check(3*2*2*s0/(2*d*s0)/2/4 == 3/(4*d))
    check(3*2/(2*d*s0*2*s0)/2/6 == 1/(8*d*s0**2))
    for hs in product((F(0), F(1, 10**9), F(1, 8), F(1), F(4)), repeat=3):
        # hs are squared h_i, so all trigonometric identities are rational.
        h = sum(hs)
        r = [1-u/4 for u in hs]
        b = d+h/2
        ss = sum(u*y for u, y in zip(hs, r))
        ch = (b*b+1+ss)/(2*b)
        af = b-ch
        check(ch >= (d+1/d)/2)
        check(ch**2-1-af**2 == ss)
        electric = (1+h/4)*sum(y*(h-u) for u, y in zip(hs, r))
        magnetic = sum(r[i]*r[j]*(hs[i]+hs[j])
                       for i in range(3) for j in range(i+1, 3))
        check(0 <= electric-magnetic <= h*h)
        if h <= F(1, 10**7):
            check(af < 0)
            check(0 <= 2*h-magnetic <= h*h)
            check(abs(electric-2*h) <= h*h)
    # Scalar direct difference must be reversed in the adjoint measure.
    for j, k, sf in product(range(1, 7), range(1, 7), range(2, 7)):
        af = -sf+1
        direct_e, direct_b = [j*(sf+s*af) for s in (1, -1)], [k*(sf-s*af) for s in (1, -1)]
        ep, em = direct_e[::-1]
        bp, bm = direct_b[::-1]
        check(ep > em and bm > bp)
        check((ep+bp)-(em+bm) == 2*af*(k-j))
    # Leading coefficient minus interval error, in units 1/pi^2.
    leading, loss = F(3, 4)/d, F(3, 128)
    check((leading/2-loss)/4 > 2*loss)


def kernel():
    for t in range(12, 97):
        T = 3*t//2
        for h, error in product((1, 2, 7), range(9)):
            l = 12*(h+error)
            check(T-t >= F(t, 3))
            check(-(T-t)*l+T*error <= -4*t*h)
        for z in (F(1, 5), F(2, 3), F(3, 2), F(2), F(7)):
            w = lambda j: z**(-j)/(1+z**(-3*t))
            check(w(t)/w(T) == z**(T-t))
            check((w(t-1)-w(t+1))/2 == (z-1/z)*w(t)/2)
    for seq in product(range(-2, 3), repeat=5):
        prefix = [sum(seq[:i+1]) for i in range(5)]
        for base in (2, 3):
            weights = [base**(4-i) for i in range(5)]+[0]
            total = sum(a*b for a, b in zip(seq, weights))
            check(total == sum((weights[i]-weights[i+1])*v for i, v in enumerate(prefix)))
            check(total <= weights[0]*max([0]+prefix))


def physical():
    values = []
    for lead, small, k in product(range(1, 6), range(6), range(-4, 5)):
        u, v, cross = lead**2, small**2, lead*small*F(k, 5)
        r = u+v+2*cross
        check(0 < r <= 2*(u+v))
        values.append((u, v, cross, r))
    for a, b, c, rp in values[::3]:
        wp = a+c
        for u, v, f, rm in values[::5]:
            wm = v+f
            p = 2*(rp*wm-rm*wp)
            check(-p == rm*(a-b)+rp*(u-v))
            if p >= 0:
                check(b >= a or v >= u)
            for gamma in (F(1, 8), F(2, 5)):
                if b <= (1-gamma/2)*a and v <= (1-gamma/2)*u:
                    check(p <= -gamma*rp*rm/4)


if __name__ == "__main__":
    dispersion()
    kernel()
    physical()
    print("Wilson endpoint reversal:", checks, "exact assertions")

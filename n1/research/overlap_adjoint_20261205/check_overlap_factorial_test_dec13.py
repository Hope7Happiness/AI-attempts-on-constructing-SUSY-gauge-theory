"""Exact overlap factorial tests. Li Botao and OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from math import comb
from itertools import product

checks = 0


def check(value):
    global checks
    if not value:
        raise AssertionError(checks)
    checks += 1


# Arbitrary nonnegative full polynomial, including odd-odd terms.
for R in [2, 4, 6, 8, 10]:
    for seed in range(7):
        H = {(a, b): F(1+(a*b+a+seed*b+seed) % 7, 1+a+3*b)
             for a, b in product(range(R+1), range(12)) if (a+b) % 2 == 0}
        for u in [F(1, 7), F(2, 5), F(3, 4), F(1, 1)]:
            Z = sum(v*u**(a+b) for (a, b), v in H.items())
            p = {(a, b): v*u**(a+b)/Z for (a, b), v in H.items()}
            check(sum(p.values()) == 1)
            q = u**(R//2)
            t = u*q
            value = H[0, 0]
            for i in range(2, R+1, 2):
                joint = sum(v*comb(a, i) for (a, b), v in p.items() if a+b == i)
                check(Z*joint == u**i*H[i, 0])
                value += Z*joint/u**i
                for y in [u**(i//2), q, F(1, 3)]:
                    lifted = sum(v*y**b for (a, b), v in p.items() if a == i)
                    check(lifted == sum(v*u**a*(u*y)**b
                                        for (a, b), v in H.items() if a == i)/Z)
                    err = lifted/u**i-H[i, 0]/Z
                    tail = sum(v for (a, b), v in p.items() if a == i and b)
                    check(0 <= err <= y*y/u**i*tail)
            check(value == sum(v for (a, b), v in H.items() if not b))
            total = sum(v*t**b for (a, b), v in H.items() if not a % 2)
            check(0 <= total-value <= Z*(q*q+sum(a*v for (a, b), v in p.items())))

for k in range(2, 13):
    for delta in [F(1, 3), F(1, 17), F(2, 5)]:
        pi = {}
        for sign in [1, -1]:
            pi[sign] = [(1-delta)*(j == 0)+delta*F(comb(k, j), 2**(k-1))
                        *((-1)**(k-j) == sign) for j in range(k+1)]
            check(sum(pi[sign]) == 1)
            check(sum(j*v for j, v in enumerate(pi[sign])) == delta*k/2)
        for h in range(k):
            check(sum((u-v)*j**h for j, (u, v) in enumerate(zip(pi[1], pi[-1]))) == 0)
        for x in [F(1, 2), F(1, 5), F(2, 11)]:
            w0 = x**(2*k)*delta**2/(1+x**(2*k)*delta**2)
            for sign in [1, -1]:
                M = k+4
                for s, t in product([F(1), F(1, 3), F(2, 3)], [F(0), F(1, 3), F(1)]):
                    # Direct multiplication, bulk factors at mass x t.
                    val = w0+(1-w0)*sum(v*(x*s)**(2*j)*(x*t)**(2*(k-j))
                                       for j, v in enumerate(pi[sign]))
                    val *= ((1+x*x*t*t)/2)**M
                    ratio = val*2**M/w0
                    if t == s:
                        check(ratio == (1+x*x*t*t)**M*(1+t**(2*k)/delta**2))
                    if s == 1 and not t:
                        check(ratio == 1+F(int(sign == 1), 2**(k-1))/delta)
                    check(ratio >= 1)
print("Overlap factorial test:", checks, "exact checks")

"""Wilson measured current orders. Li Botao and OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from itertools import product

checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


# Exponents of w_i,w_k,w_j, in that order, before contracting k.
# The sheet entry contains a factor F(E_kj), not split across the powers.
for N in range(36, 109, 4):
    a, b = F(1, 4)-F(2, N), F(2, N)
    check(a >= b)
    check(2*(a+b) == F(1, 2))
    check(2*b*N == 4)
    check(F(1, 2)-a == a+2*b)
    for i, k, j in product([F(1, 2), F(1), F(4, 3)], repeat=3):
        # lambda = the fourth power to keep all powers rational
        h = int(4*a*N)
        t = int(4*b*N)
        Y = k**t*j**h*(j/k)**16
        check(Y == k**(-t)*j**(2*N-h))
        check(i**h*k**t*Y == (i/j)**h*j**(2*N))
        check(i**h*i**t*i**N == i**(2*N))
    for v in range(6, N//2):
        alpha = F(v, 2*N)
        for e in [F(0), F(1, 2592), F(3, 2)]:
            for c, d in [(e, alpha), (-e, F(1, 2)-alpha)]:
                check(-d*c+alpha*e == (e-c)/4)
                check(max(-c, 0)/2 == (e-c)/4)
                for eps in [F(1, 1000), F(1, 2)]:
                    check(a*N*(c-e-eps)+N*(e-c)/4 == -N*eps/4+2*(e+eps-c))
            check(F(1, 2)*e-F(1, 4)*e == e/4)

for m in [F(-1, 2592), F(0), F(1, 2592)]:
    D = 1+m
    check(2+D-1/D > 0)
    for w in product([F(0), F(1, 23), F(1, 2), F(1), F(2)], repeat=3):
        H = D+sum(w)
        s2 = sum(2*x-x*x for x in w)
        lhs = H*H+1+s2-H*(D+1/D)
        rhs = (2+D-1/D)*sum(w)+2*sum(w[i]*w[j] for i in range(3) for j in range(i))
        check(lhs == rhs)
        check((lhs > 0) == (sum(w) > 0))

# Remove the closed threshold interval before assigning the two branches.
for e in range(8):
    for z in range(-17, 18):
        for d, h in product(range(4), repeat=2):
            if abs(z) <= e and d+h:
                continue
            if (z < -e and d) or (z > e and h):
                continue
            check(d == (d+h)*int(z > 0))
            check(h == (d+h)*int(z < 0))
print("Wilson charged orders:", checks, "exact checks")

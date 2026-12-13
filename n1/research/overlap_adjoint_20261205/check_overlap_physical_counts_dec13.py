"""Contact and physical counts. Li Botao and OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from itertools import product

checks = 0


def check(value):
    global checks
    if not value:
        raise AssertionError(checks)
    checks += 1


# Terminal insertion and ordered covariance identities.
for b in [3, 9, 27, 81]:
    c = F(b-1, 2*b)
    s = F(b+1, 2*b)
    x = F(2, b+1)
    h = 1/(b*c)
    check(c*(1+h) == s and x*s == F(1, b))
    for t in [F(1, 8), F(1, 2), F(1), F(3, 2)]:
        m = t*x
        y = 1+(1-m)/t
        check((m+h)/(1+h) == m*y == x*(1+(1-x)*t))
        for R in [2, 4, 12]:
            for i in range(R+1):
                check((y-1)*i <= y**i-1 <= (y**R-1)*i/R)
        for q in [F(-1, 4), F(0), F(1, 3), F(4)]:
            # A Gaussian charge pair with scalar L_m=q.
            check(c+(1+(1-m)*q)/b == s*(1+x*(1-m)*q))
            for j in range(1, 8):
                a = s*(1+x*(1-m)*q)
                check(abs(a**j-s**j) <= j*max(abs(a), s)**(j-1)*abs(a-s))

for m, mp, H in product([F(1, 100), F(1, 60), F(1, 10)], [F(1, 5), F(3, 4)], [1, 2, 5]):
    for v in [F(0), m*m, H**2*m*m, F(1, 10), F(1, 3), F(1)]:
        d = v+m*m*(1-v)
        a = m*m*(1-v)/d
        ratio = (v+mp*mp*(1-v))/d
        check(0 <= a <= 1)
        check(ratio == 1-a+a*(mp/m)**2 >= 1)
        if v <= H**2*m*m:
            check(ratio >= mp*mp/(2*(1+H*H)*m*m))
        else:
            check(a <= F(1, H*H))

# Trace bounds after deleting some directions, including exact kernels.
for m, H in product([F(1, 12), F(1, 9)], [1, 3]):
    for v in product([F(0), m*m, F(1, 9), F(1)], repeat=4):
        low = [z <= H*H*m*m for z in v]
        vis = [F(1, 3), F(1, 6), F(0), F(1, 2)]
        value = sum(x*m*m*(1-z)/(z+m*m*(1-z)) for x, z in zip(vis, v))
        for K in [1, 2, 3]:
            J = [z and i < K for i, z in enumerate(low)]
            removed = sum(x for x, j in zip(vis, J) if j)
            total = sum(x for x, j in zip(vis, low) if j)
            W = total-removed
            check(value <= removed+W+F(1, H*H))
            for gamma in [F(1, 6), F(1, 2)]:
                if sum(low) <= K or W <= gamma:
                    check(value <= total*(sum(low) <= K)+removed+gamma+F(1, H*H))

# Joint expansion: keep each integer count with its gauge-field weight.
for K, D, gam in product([1, 2, 4], [3, 5, 8], [1, 2, 3]):
    rows = [(a, s, d, w) for s in range(0, 10, 2) for a in range(min(4, s)+1)
            for d in range(10) for w in range(min(d, 4)+1)]
    lost = sum(a for a, s, d, w in rows if not (K < s <= D and K < d <= D and w > gam))
    cap = sum(a*(s <= K)+4*(s > D or d > D)+a*(d <= K or w <= gam)
              for a, s, d, w in rows)
    check(lost <= cap)
for K in range(1, 10):
    for n in range(20):
        check((n > K)*3**K <= 3**n)
check(F(221, 220)+1 == F(441, 220))
print("Overlap physical counts:", checks, "exact checks")

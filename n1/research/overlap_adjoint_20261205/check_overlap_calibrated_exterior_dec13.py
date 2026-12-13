"""Calibrated occupation, forced low strata and inverse coefficients."""
from collections import Counter
from fractions import Fraction as F
from math import factorial

counts = Counter()


def check(label, b):
    if not b:
        raise ArithmeticError(label)
    counts[label] += 1


def mul(a, b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def mean(a):
    return sum(i*t for i, t in enumerate(a))


def excess(a):
    return sum((i-1)*t for i, t in enumerate(a) if i >= 2)


def evaluate(a, x, y):
    u, v = F(0), F(0)
    for t in reversed(a):
        u, v = x*u-y*v+t, x*v+y*u
    return u, v


def bernoulli(a):
    return [1-a, a]


for m in (8, 17, 32, 113):
    t = F(1, m)  # squared mass
    w4 = t/(1-t)
    for v in (F(0), t*t, t, 2*t, 1-t, F(1)):
        mark = t*(1-v)/(v+t*(1-v))
        occ = w4/(v+w4)
        check("occupancy", occ == t+(1-t)*mark)
        check("two pairs", mean(mul(bernoulli(occ), bernoulli(occ))) == 2*occ)
        check("undivided", (v+w4)**2*(1-t)**2 == (v+t*(1-v))**2)
        if v:
            a = t*(1-v)/v
            check("conditional", a-mark == a*mark and
                  0 <= a-mark <= a*a and mark**2 <= a*a)
    # Bracket exp(-t) by two exact alternating partial sums.
    a = sum((-t)**j/factorial(j) for j in range(10))
    b = a+t**10/factorial(10)
    check("poisson", 1-t <= a < b <= 1 and t*(1-a) <= t*t)
    for h in (1, 2, 3):
        high = [F(1)]
        for _ in range(h):
            high = mul(high, bernoulli(t))
        lam = h*t
        check("high mean", mean(high) == lam)
        for s in (1, 2, 4, 7):
            # A calibrated sea mixture. There are h ordinary marks
            # and either 0 or s forced marks. Other quartets have v=1.
            p = (F(1, 2)-lam)/s
            low = [1-p]+[F(0)]*(s-1)+[p]
            law = mul(low, high)
            check("calibration", sum(law) == 1 and mean(law) == F(1, 2))
            check("identity", law[0] == F(1, 2)+excess(law))
            check("low", low[0] == F(1, 2)+lam+excess(low))
            # Independently construct the distribution of occupied pairs.
            volume = (s+h+2)//3
            degree = []
            for zeros in (0, s):
                a = [F(1)]
                for _ in range(2*h):
                    a = mul(a, bernoulli(t+(1-t)*t))
                for _ in range(12*volume-2*h-2*zeros):
                    a = mul(a, bernoulli(t))
                degree.append(2*mean([0]*(2*zeros)+a))
            check("degree", (1-p)*degree[0]+p*degree[1]
                  == 24*volume*t+2*(1-t))
            # The boundary witness and a reciprocal series from the
            # vacuum term. No numerical root or tolerance is used.
            f = [v/law[0] for v in law]
            cost = lam+excess(low)
            check("vacancy", cost/6 <= excess(law) <= cost)
            sign = sum((-1)**i*v for i, v in enumerate(law))
            check("boundary", 2*excess(law) <= sign <= 4*excess(law))
            check("inverse", 1/(8*cost) <= law[0]/sign
                  <= law[0]/(2*excess(law)) <= 3/cost)
            g = [F(1)]
            for j in range(1, 19):
                g.append(-sum(f[i]*g[j-i] for i in range(1, min(j+1, len(f)))))
                check("recursion", sum(f[i]*g[j-i] for i in range(
                    min(j+1, len(f)))) == 0)
                check("Taylor", sum(abs(v) for v in g)
                      <= law[0]/(2*excess(law)))
            for j in range(len(f)):
                check("mass tail", (j+1)*sum(f[j+1:]) <= 1)
            for radius in (F(0), F(1, 3), F(9, 10), F(1)):
                for x, y in ((1, 0), (-1, 0), (0, -1), (F(3, 5), F(4, 5)),
                             (-F(5, 13), -F(12, 13))):
                    a, b = evaluate(f, x*radius, y*radius)
                    check("closed disk", a*a+b*b >= (1-radius*sum(f[1:]))**2)
                    check("gap", 6*(1-radius*sum(f[1:])) >= 1-radius+cost)
print("Overlap calibrated exterior:", sum(counts.values()), "exact checks passed")

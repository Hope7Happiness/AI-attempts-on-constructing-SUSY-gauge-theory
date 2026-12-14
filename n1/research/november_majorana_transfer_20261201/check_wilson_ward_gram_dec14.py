"""Rational checks of Ward products, spectral signs and parity weights."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

checks = Counter()


def test(name, ok):
    if not ok:
        raise ArithmeticError(name)
    checks[name] += 1


def dot(a, b):
    return sum(x*y for x, y in zip(a,b))


def spectral(n, ratios, seed):
    t = n//3
    x = [(r-1/r)/2 for r in ratios]
    f = [r**(n-t)/(1+r**n) for r in ratios]
    b = [r**t/(1+r**n) for r in ratios]
    electric = [(j-seed, 2*j+seed-6, (seed+j)%3) for j in range(len(x))]
    full = [(2*j-seed, 4-j, seed%4-2) for j in range(len(x))]
    if seed%2 == 0:
        full[seed%len(x)] = (0,0,0)
    mu = [dot(v,v) for v in full]
    e = [dot(v,v) for v in electric]
    cross = [dot(v,w) for v,w in zip(electric,full)]
    for i in range(len(mu)):
        test("mixed atom", cross[i]**2<=mu[i]*e[i])
    fp, fm = dot(mu,f), dot(mu,b)
    rp, rm = dot(x,[m*a for m,a in zip(mu,f)]), -dot(x,[m*a for m,a in zip(mu,b)])
    wp, wm = dot(x,[m*a for m,a in zip(cross,f)]), -dot(x,[m*a for m,a in zip(cross,b)])
    c1, c2 = fp-fm, fp+fm
    dc1, dc2 = rm-rp, -rp-rm
    tau1, tau2 = -wp-wm, wm-wp
    s1, s2 = dc2-2*tau1, dc1-2*tau2
    numerator = n*n*(s2*tau1-s1*tau2)
    delta = n*(c1*tau2-c2*tau1)
    w = n*(c1*dc1-c2*dc2)
    test("mixing", n*(s1*c2-s2*c1)==2*delta-w)
    if delta:
        test("fit1", n*s1*delta+(2*delta-w)*n*tau1+numerator*c1==0)
        test("fit2", n*s2*delta+(2*delta-w)*n*tau2+numerator*c2==0)
    a1=a2=wr=gram=majorant=0
    for i,j in product(range(len(mu)),repeat=2):
        z,y = n*x[i], n*x[j]
        d = f[i]*b[j]-b[i]*f[j]
        total = f[i]*b[j]+b[i]*f[j]
        if z==y:
            test("equal energy", d==0)
            continue
        test("kernel", 0 < 6*d/(z-y) <= total)
        a1 += 2*z*d*cross[i]*mu[j]
        a2 += 2*z*y*d*cross[i]*mu[j]
        wr += (z-y)*d*mu[i]*mu[j]
        gram += z*z*(1+y*y)*d/(z-y)*e[i]*mu[j]
        majorant += z*z*(1+y*y)*total*e[i]*mu[j]/6
    test("full", w==wr>=0)
    test("electric", delta==a1)
    test("order", numerator==a2)
    test("vector", delta**2+numerator**2<=4*w*gram<=4*w*majorant)


def parity():
    for n in (36,39,42,48):
        ratios = [F(i,4) for i in (1,2,3,4,4,5,6,8)]
        for seed in range(10):
            alpha = [r**n for r in ratios]
            amp = [[(seed*i+3*j+i*j+1)%5-2 if (i+j)%2 else 0
                    for j in range(8)] for i in range(8)]
            for L in (F(1),F(5,4),F(2),F(4)):
                def member(i,j):
                    return 1/L<=ratios[i]/ratios[j]<=L
                mass = sum((alpha[i]+alpha[j])*amp[i][j]**2
                           for i,j in product(range(8),repeat=2) if member(i,j))
                for sign in range(2):
                    p=sum(alpha[sign::2])
                    endpoint = sum(alpha[j]*(amp[i][j]**2+amp[j][i]**2)
                                   for i,j in product(range(8),range(sign,8,2))
                                   if member(i,j))
                    test("opposite endpoints", endpoint<=mass<=(1+L**n)*endpoint)
                    test("conditional", endpoint/p<=64)


if __name__ == "__main__":
    for n in range(36,100,3):
        t=n//3
        test("slack", F(t-n//6-2)-F(n,12)>=F(n,36))
        test("displacement", F(t-n//6)-F(n,24)>=F(n,8))
        for i in range(1,28):
            r=F(i,12)
            for h in [t-1,t,t+1]:
                f=lambda u: r**(n-u)/(1+r**n)
                test("central",(f(h+1)-f(h-1))/2==-(r-1/r)/2*f(h))
                test("reflection",f(h)==(1/r)**h/(1+(1/r)**n))
    for n in (36,39,42,60,96):
        for ratios in ([F(1),F(1)], [F(1,2), F(3,4),F(4,3),F(3,2)],
                       [F(3,4),F(1),F(1),F(5,4),F(2)], [F(5,4),F(4,3),F(2)]):
            for seed in range(35):
                spectral(n,ratios,seed)
    parity()
    print(dict(checks))
    print(sum(checks.values()),"exact checks passed")

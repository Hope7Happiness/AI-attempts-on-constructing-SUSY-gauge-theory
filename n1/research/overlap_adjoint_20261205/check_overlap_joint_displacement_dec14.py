"""Exact scalar and projection tests for the joint displacement, #305.

OpenAI Codex GPT-6 /root under Li Botao.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import prod

counts = Counter()


def check(tag, ok):
    if not ok:
        raise AssertionError(tag)
    counts[tag] += 1


# Rational complex arithmetic with value a+ib.
def mul(z, w):
    a,b = z
    c,d = w
    return (a*c-b*d, a*d+b*c)


def plus(z, w):
    return z[0]+w[0], z[1]+w[1]


def scale(t,z):
    return (t*z[0],t*z[1])


def sq(z):
    return z[0]**2+z[1]**2


def conj(z):
    return z[0],-z[1]


def div(z,w):
    return scale(F(1,sq(w)), mul(z,conj(w)))


def word(zs):
    y = (F(1), F(0))
    for z in zs:
        y = mul(y,z)
    return y


@cache
def calc(x,s,t):
    d = 1-x
    f = div((1,d*t), (1,t))
    c = div((x,s*d), mul((0,-x),(-s*d,1)))
    e = div((s+x*t,s*d*t), (1-s*d*t,s+t))
    e0 = div((x*t,0), (1,t))
    D = 1+t*t+2*s*x*t+s*s*(1+d*d*t*t)
    check("mass", sq(e) == 1-F(1+(1-x*x)*t*t,D))
    check("phase", sq(c)>=1 and sq(c)<=1+2*(s/x)**2)
    check("dominance", sq(e0) <= sq(e) <= x*x+2*s*s)
    check("quadrant", e[0]>=0 and e[1]<=0 and f[1]<=0)
    check("shift", e == plus(e0,div(scale(s,mul(f,f)),plus((1,0),mul((0,s),f)))))
    check("error", sq(plus(e,scale(-1,mul(c,e0))))*(1+t*t)<=16*s*s)
    check("contact", 1+t*t<=D<=(1+t*t)*(1+s*s+s*x))
    return e,e0,c


def telescoping():
    for x in (F(1),F(1,2),F(1,5),F(1,41)):
        for s in (F(0), x, x/3, x/17):
            values = (F(0),F(1,8),F(2),F(7,4),F(15),F(9999))
            for k in range(1,13):
                for seed in range(10):
                    ts = [values[(i*i+seed*i+seed) % len(values)] for i in range(k)]
                    elements = [calc(x,s,t) for t in ts]
                    row = [conj if (i+seed)%3==0 else lambda z:z for i in range(k)]
                    w = word(op(a) for op,(a,_,_) in zip(row,elements))
                    u = word(op(mul(c,b)) for op,(_,b,c) in zip(row,elements))
                    B = x*x+2*s*s
                    check("whole word", sq(plus(w, scale(-1,u))) <= 16*s*s*k*B**(k-1))
                    rem, charged = F(1), F(0)
                    for t in ts:
                        charged += rem/(1+t*t)
                        rem *= t*t/(1+t*t)
                    check("telescoping", charged+rem==1)
                    check("squares", rem*x**(2*k)==sq(word(b for _,b,_ in elements)))


def projections():
    # Direct complex values of products of two-line rotation models.
    # The two positive/negative-chirality variables occur in pairs.
    for x in (F(1,2),F(1,5),F(1,41)):
        for s in (F(0),x/81,x/2,x):
            for t in (F(1,3),F(7),F(92)):
                terminal = calc(x,s,t)[0]
                outer = calc(x,s,F(0))[0]
                for y in (F(0),F(1,5),F(3,4),F(1)):
                    for a,b in product((0,1),repeat=2):
                        block = mul((terminal if a else outer),
                                    conj(terminal if b else outer))
                        p = plus((y,0),scale(1-y,block))
                        vacuum = y+(1-y)*a*b*x*x
                        check("mixed lower", sq(p) >= vacuum**2*(t*t/(1+t*t))**(a+b))
                        check("upper", sq(p) <=
                              (y+(1-y)*(x+2*s)**(a+b)*s**(2-a-b))**2)
    for R in range(2,200,2):
        for x in (F(1,2), F(1,4), F(1,17)):
            derivative = (1-x*x*R/(1+R))
            check("sharp scale", F(3,4) < derivative <= 1)
            # The derivative of the squared modulus at zero is
            # 2*x*t*(1+(1-x*x)*t*t)/(1+t*t)**2 with t*t=R.
            ell_sq = x*x*R/(1+R)
            slope = R*x*x*(1+(1-x*x)*R)/(ell_sq*(1+R)**2)
            check("rank", slope==derivative)
        for lam in (F(1,2), F(1,R), F(1,10000)):
            check("finite test", (1+lam/R)**R <= 1/(1-lam))


def calibrations():
    for k in range(1,11):
        for n in range(192*k, 224*k, k):
            check("bulk", (F(n,128)-F(3*k,4))/2>=F(n,512))
    for seed in range(15):
        for j in range(1,34):
            p = [F(1)]+[F(((i+seed)*i)%17,j**i) for i in range(1,12)]
            z = sum(p)
            first = sum(i*y for i,y in enumerate(p))
            second = sum(i*i*y for i,y in enumerate(p))
            check("variance", second*z > first**2)
            check("no marks", z-first <= p[0])
            if 2*first<=z:
                check("ratio", z <= F(p[0],1-first/z) <= 2*p[0])


if __name__ == "__main__":
    telescoping()
    projections()
    calibrations()
    print(dict(counts))
    print("total",sum(counts.values()))

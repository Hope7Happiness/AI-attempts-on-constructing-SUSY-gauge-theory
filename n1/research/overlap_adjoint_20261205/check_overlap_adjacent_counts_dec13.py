"""Rational diagnostics for the physical overlap coefficient comparison, #305.

OpenAI Codex GPT-6 /root under Li Botao. These finite distributions
test algebra and estimates, with no input about continuum uniformity.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import comb

counts = {}


def verify(label, test):
    assert test, label
    counts[label] = counts.get(label, 0) + 1


def coefficients(values):
    row = [F(1)]
    for v in values:
        after = [F(0)] * (len(row)+1)
        for j, p in enumerate(row):
            after[j] += v*p
            after[j+1] += (1-v)*p
        row = after
    return row


def mixture_test():
    # The common good states have very close density ratios. Each exceptional
    # state can contribute to only one side, including a forced mark.
    for n in (8,16,64,256):
        for a in range(1,9):
            left = [F(a), F(9-a), F(1,n), F(0)]
            for factor in (F(1,32), F(1), F(31)):
                right = [left[0]*(1+F(1,n)), left[1]/(1+F(1,n)), 0, F(1,n)]
                right = [x/factor for x in right]
                h = sum(right)*factor/sum(left)
                p = [v/sum(left) for v in left]
                q = [v/sum(right) for v in right]
                e = max(sum(p[2:]),sum(q[2:]))
                k = 1+F(1,n)
                verify("exceptional", (1-e)/k <= h <= k/(1-e))
                for i in (0,1):
                    verify("exceptional", (1-e)/k**2 <= q[i]/p[i] <= k**2/(1-e))
                tv = sum(abs(x-y) for x,y in zip(p,q))/2
                verify("exceptional", tv <= (k**2/(1-e)-1)/2+e)


def tilted_test():
    # Check the actual integer translations in the probability argument.
    j = 2500
    for size in (5000, 6000):
        for wins in (1200, 4400):
            mu = F(wins)
            width = 4*50
            first, last = wins-width,wins+width
            shift = last-first+1
            direction = 1 if wins < j else -1
            new_first, new_last = first+direction*shift, last+direction*shift
            verify("tilts", (new_last < j and new_first > last) if wins < j
                   else (new_first > j and new_last < first))
            verify("tilts", mu <= 2*j and mu*(1-mu/size) <= F(width**2,8))
            verify("tilts", ((size-j)*wins > (j+1)*(size-wins)) == (wins > j))
    for n in range(2,41):
        for j in range(1,n):
            # Tilt equal marks to integer mean, check the probability lower
            # bound, adjacent ratios and the full tilt normalization.
            odds = F(j,n-j)
            mass = comb(n,j)*odds**j/(1+odds)**n
            verify("tilts", mass >= F(1,4*n*n))
            for multiplier in (F(1,4), F(1,2), F(2), F(3)):
                base = odds/multiplier
                prob = comb(n,j)*base**j/(1+base)**n
                prob_next = comb(n,j+1)*base**(j+1)/(1+base)**n
                verify("tilts", prob == mass*((1+odds)/(1+base))**n/multiplier**j)
                verify("tilts", prob_next/prob*multiplier == F(j,j+1))


def quartet_test():
    grid = (F(0), F(1,17), F(1,2), F(9,10), F(1))
    for vs in combinations_with_replacement(grid, 6):
        row = coefficients(vs)
        verify("polynomial", sum(row) == 1)
        verify("polynomial", next(i for i,a in enumerate(row) if a) == vs.count(0))
        for j in range(1,len(vs)):
            verify("polynomial", row[j]**2 >= row[j-1]*row[j+1])
        for h in (F(1,2), F(1,7), F(1,100)):
            x = h*h
            den = [v+x*(1-v) for v in vs]
            z = sum(a*x**j for j,a in enumerate(row))
            mu = sum(j*a*x**j for j,a in enumerate(row))/z
            verify("trace", sum(4/d for d in den) == 4*len(vs)+4*(1-x)*mu/x)
            verify("trace", sum(4*(v+h*(1-v))/d for v,d in zip(vs,den))
                   == 4*len(vs)+4*(1-h)*mu/h)
            total = F(0)
            for v,d in zip(vs,den):
                w = 2*(1-v)/d - (1-v)/(v+2*x*(1-v))
                verify("regularized", 0 <= w <= 2/x and v*w <= 1-v)
                if v:
                    a = (1-v)/v
                    verify("regularized", a-w == 2*x*x*a**3/((1+x*a)*(1+2*x*a)))
                    verify("regularized", 0 <= a-w <= min(a,2*x*x*a**3))
                else:
                    verify("regularized", w == 3/(2*x))
                total += w
            for j in range(len(vs)):
                verify("lower", (j+1)*row[j+1] >= row[j]*(total-2*j/x))


def scales():
    for p in range(2,81):
        alpha = F(p,2*p+1)
        verify("powers", 4*alpha == 2-F(2,2*p+1))
        verify("powers", 4*alpha-F(2,3) >= F(2,3))
        verify("powers", F(221,220)>2*alpha)
        for n in range(2,15):
            h = F(1,2**n)
            upper = sum(h**4/(2**i*h)**2 for i in range(n+1))
            lower = sum((h/2**i)**2 for i in range(1,n+1))
            verify("shells", upper+lower <= F(5,3)*h*h)


if __name__ == "__main__":
    mixture_test()
    tilted_test()
    quartet_test()
    scales()
    print(counts)
    print(sum(counts.values()), "exact adjacent-count checks passed")

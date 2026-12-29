from fractions import Fraction as F
from functools import lru_cache
# All finite degrees are in the original held-source regime. This script checks
# only the arithmetic of the stated scale and restoration exponent envelopes.
def parts(n):
    if n == 0:
        yield ()
        return
    for j in range(1,n+1):
        for t in parts(n-j):
            yield (j,)+t
def D(j): return F(6*j,5)
def T(j): return F(6*j-20,5)
def S(j): return F(6*j-14,5)
def pure_rest(j):
    if j == 1: return F(14,5)
    return 4*(j-1)-max(0,T(j))
def mixed_rest(j): return 4*j-max(0,S(j))
def subsets(k,j):
    if k+j==0:
        yield ()
        return
    for a in range(k+1):
        for b in range(j+1):
            if a+b:
                for r in subsets(k-a,j-b):
                    yield ((a,b),)+r
pure=source=restore=0
for j in range(1,10):
    assert D(j)>=F(6,5)
    assert T(j)>=F(-14,5)
    assert pure_rest(j)>=2*j
    for p in parts(j):
        if len(p)<2: continue
        assert sum(D(v) for v in p)==D(j)
        for i in range(len(p)):
            assert T(p[i])+sum(D(v) for z,v in enumerate(p) if z!=i)==T(j)
            pure+=1
for k in range(1,4):
    for j in range(0,9):
        assert S(j)>=F(-14,5)
        assert mixed_rest(j)>=2*j
        for p in subsets(k,j):
            assert sum(mixed_rest(b) if a else pure_rest(b) for a,b in p)>=2*j
            restore+=1
            if len(p)<2:continue
            for i,(a,b) in enumerate(p):
                if not a: continue
                e=S(b)+sum((S(y) if x else D(y)) for z,(x,y) in enumerate(p) if z!=i)
                assert e<=S(j)
                assert sum(x+y for x,y in p)==k+j
                # Q reserve: 2d−q leaves q−1 relative to target 2d−1.
                assert (2*(k+j)-1)-sum(2*(x+y)-1 for x,y in p)==len(p)-1
                source+=1
for r in range(1,13):
    m=(11*r)//8+1
    assert F(4*m)-F(11*r,2)>0
assert F(12)-F(11*2,2)==1
print(f"PASS pure distinguished joins {pure}; mixed distinguished joins {source}; restoration partitions {restore}; sharp dimension exponent positive for chosen m")

"""PR 600 audit, exact bounds and finite torus arithmetic using only stdlib."""
from fractions import Fraction as F
from math import comb, isqrt
from itertools import product


def green():
    # a_n = (n!)^2 [t^n] (sum_m t^m/(m!)^2)^3
    last, current, central, denom = 0, 1, 1, 1
    scale, lower, upper, M = 10**12, 0, 0, 8100
    for n in range(M + 1):
        if n:
            q, rem = divmod((10*n*n-10*n+3)*current - 9*(n-1)**2*last, n*n)
            assert not rem
            last, current = current, q
            central, rem = divmod(2*(2*n-1)*central, n)
            assert not rem
            denom *= 36
        if n <= 48:
            assert current == sum(comb(n,k)**2*comb(2*k,k) for k in range(n+1))
            assert central == comb(2*n,n)
        t, rem = divmod(current*central*scale, 6*denom)
        lower += t
        upper += t + bool(rem)
    assert 4*(3*F(22,7)/32)**3 < F(1,9)
    end = F(upper, scale) + F(1,9*isqrt(M))
    assert F(1,4) < F(lower,scale) <= end < F(61,240)
    print("Green bounds", F(lower,scale), end, "through n", M)


# Exact Q(sqrt(2)) torus values from the current in the two spatial axes.
def add(x,y):
    return (x[0]+y[0], x[1]+y[1])


def times(x,y):
    return (x[0]*y[0]+2*x[1]*y[1], x[0]*y[1]+x[1]*y[0])


def scale(q,x):
    return (q*x[0], q*x[1])


def inv(x):
    u,v=x
    return scale(F(1,u*u-2*v*v), (u,-v))


def torus():
    # g[k] = 2-2*cos(2*pi*k/8)
    g = [(0,0),(2,-1),(2,0),(2,1),(4,0),(2,1),(2,0),(2,-1)]
    for d,ref in enumerate((499878,1367113,2292041,3210234),1):
        line = [(d*d,0) if k==0 else times(g[d*k%8],inv(g[k])) for k in range(8)]
        val=(0,0)
        for i,j,k,l in product(range(8),repeat=4):
            if not i+j+k+l:
                continue
            den=add(add(g[i],g[j]),add(g[k],g[l]))
            num=add(times(line[i],g[d*j%8]),times(line[j],g[d*i%8]))
            val=add(val,times(num,inv(den)))
        a,b=scale(F(1,8**4),val)
        assert b==0 and abs(a-F(ref,10**6)) < F(1,2*10**6)
        if d==1:
            assert a==F(4095,8192)
        print("8^4",d,a)


def constants():
    # 3.14159 < pi < 22/7. Compare after removing the positive 2/3.
    assert 3 < ((F(8045,10000)-F(2,3))*4*F(314159,100000))**2
    assert F(27,16*120**2)==F(3,25600)<F(1,8533)
    r = F(1,120)
    assert 1-(3*r/8)**2 > F(75,76)**2
    assert F(19,50) + F(1,16) < F(9,20)
    assert 2-2/(1-F(9,10)**2) == F(-162,19)
    assert F(1,2)*(F(1,8)-F(1,64)) * (F(1,2)*F(1,8)**3)**6 == F(7,2**67)
    assert F(34,3)-F(1,2)*(F(20,3)+4)==6
    assert F(24,2*6*6)==F(1,3)
    assert F(1,4)*(1+F(221,220))==F(1,2)+F(1,880)
    assert F(1,4)*(1+F(441,440))==F(1,2)+F(1,1760)
    print("Haar, collar, two-loop and exponent tests pass")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    green()
    torus()
    constants()

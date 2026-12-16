"""Deterministic spin-matrix and exact normalization checks for critical_power.md."""
from fractions import Fraction as F
from itertools import product
from math import cos, sin, sqrt, pi, log


def kron(a, b):
    return [[a[i//2][j//2]*b[i%2][j%2] for j in range(4)] for i in range(4)]


def mul(a, b):
    return [[sum(x*y for x,y in zip(r, c)) for c in zip(*b)] for r in a]


def lin(a, x, b, y):
    return [[a*i+b*j for i,j in zip(u, v)] for u,v in zip(x, y)]


def hs(a):
    return 3*sum(abs(x)**2 for r in a for x in r)


one = [[1,0], [0,1]]
x = [[0,1], [1,0]]
y = [[0,-1j], [1j,0]]
z = [[1,0], [0,-1]]
eye = kron(one, one)
gamma = [kron(x, one), kron(y, one), kron(z, x), kron(z, y)]


def cliff(v):
    a = lin(v[0], eye, 0, eye)
    for q, g in zip(v[1:], gamma):
        a = lin(1, a, 1j*q, g)
    return a


def symbol(p, m):
    s = [sin(t) for t in p]
    c = [cos(t) for t in p]
    b = 3-sum(c)
    omega = sqrt(b*b+sum(t*t for t in s))
    u = [b/omega]+[t/omega for t in s]
    v = (1+u[0])/2
    d = lin(.5, eye, .5, cliff(u))
    dm = lin(m, eye, 1-m, d)
    sq = v+m*m*(1-v)
    inv = [[q.conjugate()/sq for q in r] for r in zip(*dm)]
    assert hs(lin(1, mul(inv, dm), -1, eye)) < 1e-20
    return u, v, d, inv, sq, omega


def skew(a):
    return [[a[i][j]-a[j][i].conjugate() for j in range(4)]
            for i in range(4)]


def check():
    for a,b in product(range(4), repeat=2):
        g = lin(1, mul(gamma[a], gamma[b]), 1, mul(gamma[b], gamma[a]))
        assert hs(lin(1, g, -2*(a==b), eye)) == 0
    count, worst = 0, 0.
    for n,m in ((4,.125),(6,.0625),(10,.025)):
        # All thermal points for the first two grids and a fixed sparse
        # grid for the third. The last axis has the half-integer offset.
        r = range(n) if n < 10 else (0,1,4,8,9)
        for label in product(r, repeat=4):
            p = [2*pi*(t+.5*(j==3))/n for j,t in enumerate(label)]
            u,v,d,inv,sq,omega = symbol(p,m)
            km = lin(1/(2*(1-m)), skew(inv), 0, eye)
            exact_km = cliff([0]+[-a/(2*sq) for a in u[1:]])
            assert hs(lin(1, km, -1, exact_km)) < 1e-20
            for j in range(4):
                dw = [sin(p[j])]+[cos(p[j])*(j==a) for a in range(4)]
                proj = sum(q*t for q,t in zip(dw,u))
                du = [(q-proj*t)/omega for q,t in zip(dw,u)]
                deriv = mul(mul(inv,cliff(du)),inv)
                # Spin-color HS square of the massive inverse derivative.
                actual = hs(deriv)*((1-m)/2)**2
                expected = 3*(1-m)**2*(1-proj*proj)/(omega*omega*sq*sq)
                worst = max(worst, abs(actual-expected)/(1+expected))
                count += 1
                # Differentiate -i gamma.sin(p) / (2 omega sq) independently.
                dsq = (1-m*m)*du[0]/2
                dk = cliff([0]+[-(sq*t-a*dsq)/(2*sq*sq)
                                for t,a in zip(du[1:],u[1:])])
                assert hs(lin(1, dk, .25, skew(deriv))) < 1e-20
                count += 1
                for h in (1,4):
                    p2 = p[:]
                    p2[j] += 2*pi*h/n
                    up,vp,dp,ip,sqp,_ = symbol(p2,m)
                    actual = hs(lin(1, ip, -1, inv))
                    expected = (1-m)**2*hs(lin(1, dp, -1, d))/(sq*sqp)
                    worst = max(worst, abs(actual-expected)/(1+expected))
                    massless = hs(lin(1, dp, -1, d))/(v*vp)
                    assert actual <= massless*(1+1e-12) + 1e-21
                    # K_m as a function of K, finite step in either harmonic.
                    shifted_km = lin(1/(2*(1-m)), skew(ip), 0, eye)
                    screened = hs(lin(1, km, -1, shifted_km))
                    assert screened <= massless*(1+1e-12) + 1e-21
                    count += 2
    assert worst < 1e-11
    return count, worst


def constants():
    # d^4p/(2 pi)^4 radial shell times pi^2 has coefficient 1/8.
    # Screened derivative leading term at m=0. Four directions and
    # the squared differential of -2p/|p|^2 give 4*4 on the unit sphere.
    log_coefficient = F(1,8)*4*12*F(1,4)/F(1,4)**2
    assert log_coefficient == F(1,8)*48*(4-4+4) == 24
    # pi^2 cancels the squared shift. 1/2 for paired lines and
    # 1/2 from log(1/m) / log(beta). Both orders of the pair are included.
    physical = log_coefficient*8**2*F(1,16)*64**2*F(1,2)*F(1,2)
    assert physical == 98304
    # Independent radial check at small positive mass. Integrate
    # r^3/(r^2+4m^2)^2 from 0 to 1 and compare successive scales.
    def radial(m):
        a = 4*m*m
        return .5*(log((1+a)/a) + a/(1+a)-1)
    assert abs((radial(1e-7)-radial(1e-6))/log(10)-1) < 1e-10
    return log_coefficient, physical


if __name__ == "__main__":
    print("Spin and harmonic checks, maximum scaled error:", *check())
    print("Radial coefficient times pi^2 and physical coefficient:", *constants())

"""Integer random walks, all spin configurations and exact six-site energy gaps."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from sympy import SparseMatrix, eye, zeros, Rational

checks = Counter()


def check(tag, ok):
    if not ok:
        raise AssertionError(tag)
    checks[tag] += 1


def green():
    # r is the exact numerator on the successive common denominators 36^j.
    r = 0
    for j in range(1025):
        t = s = 1
        for i in range(j):
            t, rem = divmod(2*(2*i+1)*(j-i)**2*t, (i+1)**3)
            if rem:
                raise AssertionError((j,i))
            checks["integer recurrence"] += 1
            s += t
        check("last term", t == comb(2*j,j))
        if j <= 80:
            check("direct binomial", s == sum(comb(j,i)**2*comb(2*i,i)
                                               for i in range(j+1)))
        r = 36*r + comb(2*j,j)*s
    floor = 10**7*r//(6*36**1024)
    print("Green sum floor", floor)
    check("floor", floor == 2503017)
    check("lower", Q(floor,10**7)>Q(2503,10000))
    check("Gaussian", Q(36,11)**3 < Q(3,10)**2*16*3**3)
    x = Q(61,72)
    check("upper", Q(floor+1,10**7)+x**2050/(3*(1-x*x))+Q(1,320) < Q(127,500))


def return_paths():
    start = (0,0,0)
    distribution = {start:1}
    for t in range(17):
        if not t%2:
            n = t//2
            check("walks", distribution[start]==comb(2*n,n)*sum(
                comb(n,j)**2*comb(2*j,j) for j in range(n+1)))
            if t:
                check("reflection", distribution[1,1,0] > distribution[2,0,0])
        out = Counter()
        for vertex, weight in distribution.items():
            for i, sign in product(range(3),(-1,1)):
                v = list(vertex)
                v[i] += sign
                out[tuple(v)] += weight
        distribution = out


def swap(i,j):
    d = {}
    for x in range(64):
        if ((x>>i)^(x>>j))&1:
            k=x^(1<<i)^(1<<j)
        else:
            k=x
        d[k,x]=1
    return SparseMatrix(64,64,d)


def spectra():
    # J_i dot J_j = swap/2 - 1/4 on two fundamental factors.
    one = eye(64)
    pairs = {ij:swap(*ij)/2-one/4 for ij in combinations(range(6),2)}
    off = sum((m for (i,j),m in pairs.items() if i//2!=j//2),zeros(64))
    along = sum(pairs.values(),zeros(64))-off
    total = Rational(9,2)*one+2*(off+along)
    adjacent = Rational(9,2)*one+2*along
    check("commute", total*adjacent == adjacent*total)
    check("complete", sum(total.eigenvals().values())==64)
    check("multiplicities", total.eigenvals() == {0:5,2:27,6:25,12:7})
    P = one
    for i in (0,2,4):
        P = P*(one+swap(i,i+1))/2
    check("three triplets", P*P==P and P.trace()==27 and P*adjacent==6*P)
    check("all minima", (P*total).eigenvals()=={0:38,2:9,6:10,12:7})
    for x,y,z in [(13,2,3),(17,4,7),(31,1,2)]:
        H = 9*x*one+4*y*along+4*z*off
        check("all entries", H==(9*x-9*y)*one+2*z*total+2*(y-z)*adjacent)
        check("minimum restriction", H*P==((9*x+3*y-12*z)*one+2*z*total)*P)


def lower():
    u,v = Q(2503,10000), Q(127,500)
    for bound in (2-3*v, Q(4,3)-3*v, u, 3*(4*u-1)):
        check("six-site threshold", bound >= Q(9,2500) > Q(1,300))
    check("four-site obstruction", 9*v/2-Q(7,6)<0)
    for part in range(5):
        check("bipartite", part*(4-part)<=4)
    for j in range(51):
        g0 = u+j*(v-u)/50
        g1 = g0-Q(1,6)
        for i in range(1,20):
            g2 = Q(i,100)*(5*g0-1)
            gd = (5*g0-1-g2)/4
            check("harmonic", 6*g1==g0+g2+4*gd)
            check("ordering", 0<g2<gd<g1)
            for k in (0,2,4,6):
                c = Q(k*(k+2),4)
                gap = 9*g0+3*g2-12*gd+2*gd*c-2*g0*k
                check("linear envelope",gap>=Q(9,2500))
                if k==6:
                    check("saturation", gap == 3*(4*g0-1))


if __name__ == "__main__":
    green()
    return_paths()
    spectra()
    lower()
    print(dict(checks))
    print("PASS",sum(checks.values()))

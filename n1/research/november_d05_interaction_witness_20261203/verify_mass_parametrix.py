"""Rational nonnormal inverse and local geometric filter checks."""
from fractions import Fraction as Q


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def add(a, b, c=Q(1)):
    return [[x+c*y for x,y in zip(r,s)] for r,s in zip(a,b)]


def mul(a, b):
    return [[sum(x*y for x,y in zip(r,s)) for s in zip(*b)] for r in a]


def scale(a, k):
    return [[k*x for x in r] for r in a]


def transpose(a):
    return list(map(list, zip(*a)))


def inv(a):
    b=[r[:]+s for r,s in zip(a,eye(len(a)))]
    for i in range(len(a)):
        p = next(j for j in range(i,len(a)) if b[j][i])
        b[i],b[p]=b[p],b[i]
        b[i]=[t/b[i][i] for t in b[i]]
        for j in range(len(a)):
            if i != j:
                v=b[j][i]
                b[j]=[x-v*y for x,y in zip(b[j],b[i])]
    return [r[len(a):] for r in b]


def check(n, mass):
    # Banded real nonsymmetric local finite operator, no Wilson measure.
    d=[[Q((3+mass) if i==j else (2 if j==i+1 else (-1 if i==j+1 else 0)))
        for j in range(n)] for i in range(n)]
    a=transpose(d); ident=eye(n); g=inv(d)
    r=add(ident,scale(mul(a,d),Q(1,64)),-1)
    power=ident
    approx=scale(ident,0)
    for ell in range(1,7):
        approx=add(approx,scale(mul(power,a),Q(1,64)))
        power=mul(power,r)
        assert add(g,approx,-1)==mul(power,g)
        for i in range(n):
            for j in range(n):
                if abs(i-j) > 2*ell-1:
                    assert approx[i][j]==0
    return 6


if __name__=="__main__":
    tests=sum(check(n,m) for n in (2,5,7,8) for m in (Q(0),Q(1,20),Q(-1,22)))
    print(f'{tests} exact nonnormal geometric-filter identities and associated range checks passed')
